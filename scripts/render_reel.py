#!/usr/bin/env python3
"""Render a GSAP reel composition to MP4 (with optional audio) and cover PNG.

The composition folder is served from a local threaded HTTP server (so local
fonts, stickers and audio load cleanly without file:// CORS issues), opened in
headless Chromium through Playwright, and stepped frame by frame with
deterministic paused-timeline seeking. Every frame is captured as a high
quality JPEG and piped straight into ffmpeg's stdin, so thousands of PNGs
never touch the disk.

When the composition ships `assets/audio/master-mix.mp3` (or an explicit
`--audio` is given) the audio is muxed in a second fast stream-copy pass with
AAC 192k / 48 kHz and `+faststart` for mobile-friendly playback.

Examples:
    python scripts/render_reel.py \
        --composition part19-l3-simple-present-positive-explore \
        --cover part19-cover-explore

    # fast smoke-test slice (first 5 seconds, video only)
    python scripts/render_reel.py \
        --composition part19-l3-simple-present-positive-explore \
        --start 0 --end 5 --out out/smoke.mp4
"""

from __future__ import annotations

import argparse
import functools
import http.server
import math
import os
import shutil
import struct
import subprocess
import sys
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

FRAME_W, FRAME_H = 1080, 1920
DEFAULT_FPS = 30.0
DEFAULT_CRF = 20
DEFAULT_PRESET = "fast"
JPEG_QUALITY = 95
SETTLE_MS = 10
AUDIO_BITRATE = "192k"
AUDIO_RATE = 48000

X264_PRESETS = (
    "ultrafast",
    "superfast",
    "veryfast",
    "faster",
    "fast",
    "medium",
    "slow",
    "slower",
    "veryslow",
    "placebo",
)

# Chromium screenshots JPEG frames as full-range BT.601 (JPEG YCbCr). Convert
# explicitly to limited-range BT.709 so H.264 players show the same colours and
# contrast as the browser, with no washed-out blacks or shifted hues.
VIDEO_SCALE_FILTER = (
    "scale=in_range=full:out_range=limited:in_color_matrix=bt601:out_color_matrix=bt709"
)


# --------------------------------------------------------------------------- #
# Local static server (serves the repository root on 127.0.0.1)
# --------------------------------------------------------------------------- #
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # silence per-request logs
        pass


def start_static_server(root: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(root))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


# --------------------------------------------------------------------------- #
# JavaScript snippets evaluated in the page
# --------------------------------------------------------------------------- #
# Audio is muxed separately by ffmpeg; never let the page itself play (or
# autoplay) any <audio>/<video> element while we step frames.
JS_BLOCK_MEDIA = """
(() => {
  try {
    HTMLMediaElement.prototype.play = function () { return Promise.resolve(); };
  } catch (e) {}
})();
"""

JS_WAIT_READY = """
async () => {
  if (document.fonts && document.fonts.ready) { await document.fonts.ready; }
  const imgs = Array.from(document.images || []);
  await Promise.all(imgs.map(img => img.complete ? Promise.resolve() : new Promise(res => {
    img.addEventListener('load', res, { once: true });
    img.addEventListener('error', res, { once: true });
  })));
  return true;
}
"""

JS_PAUSE_MEDIA = """
() => {
  document.querySelectorAll('audio, video').forEach(el => {
    try { el.pause(); el.muted = true; } catch (e) {}
  });
  return true;
}
"""

JS_GET_DURATION = """
() => {
  const stage = document.querySelector('#stage');
  let duration = NaN;
  if (stage && stage.dataset && stage.dataset.duration) {
    duration = parseFloat(stage.dataset.duration);
  }
  if (!isFinite(duration) && window.__hf && isFinite(window.__hf.duration)) {
    duration = Number(window.__hf.duration);
  }
  if (!isFinite(duration)) {
    try { if (typeof TOTAL !== 'undefined' && isFinite(TOTAL)) duration = Number(TOTAL); } catch (e) {}
  }
  if (!isFinite(duration)) {
    const list = window.__timelines ? Object.values(window.__timelines) : [];
    const tl = list.length ? list[0] : (typeof gsap !== 'undefined' ? gsap.globalTimeline : null);
    if (tl && typeof tl.duration === 'function') duration = Number(tl.duration());
  }
  return isFinite(duration) ? duration : null;
}
"""

# Seek the paused timeline to time t, then wait two animation frames (plus a
# tiny timeout) so GSAP's lazy render and the browser paint have settled
# before the screenshot is taken. Returns which seek hook was used.
JS_RENDER_FRAME = """
async ([t, settleMs]) => {
  const list = window.__timelines ? Object.values(window.__timelines) : [];
  for (const item of list) {
    if (item && typeof item.pause === 'function') item.pause();
  }
  let method;
  if (window.__hf && typeof window.__hf.seek === 'function') {
    window.__hf.seek(t);
    method = 'window.__hf.seek';
  } else if (list.length && list[0] && typeof list[0].time === 'function') {
    const tl = list[0];
    if (typeof tl.pause === 'function') tl.pause();
    tl.time(t, false);
    method = 'window.__timelines[..].time';
  } else if (typeof gsap !== 'undefined' && gsap.globalTimeline) {
    gsap.globalTimeline.pause();
    gsap.globalTimeline.time(t, false);
    method = 'gsap.globalTimeline.time';
  } else {
    throw new Error('No seekable GSAP timeline found (__hf.seek / __timelines / gsap.globalTimeline)');
  }
  await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(resolve, settleMs))));
  return method;
}
"""

JS_SETTLE = """
(ms) => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(resolve, ms))))
"""


# --------------------------------------------------------------------------- #
# CLI value validation
# --------------------------------------------------------------------------- #
def positive_float(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected a number, got {raw!r}")
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError(f"expected a positive number, got {raw!r}")
    return value


def non_negative_float(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected a number, got {raw!r}")
    if not math.isfinite(value) or value < 0:
        raise argparse.ArgumentTypeError(f"expected a non-negative number, got {raw!r}")
    return value


def crf_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected an integer, got {raw!r}")
    if not 0 <= value <= 51:
        raise argparse.ArgumentTypeError(f"CRF must be between 0 and 51, got {value}")
    return value


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a GSAP reel composition to MP4 (+ optional cover PNG).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--composition", required=True, help="Folder name under compositions/")
    parser.add_argument(
        "--cover",
        default=None,
        help="Optional folder name under covers/html/ to render as a crisp 1080x1920 PNG",
    )
    parser.add_argument("--fps", type=positive_float, default=DEFAULT_FPS, help="Frames per second")
    parser.add_argument("--crf", type=crf_int, default=DEFAULT_CRF, help="H.264 CRF quality (lower = bigger/cleaner)")
    parser.add_argument("--preset", choices=X264_PRESETS, default=DEFAULT_PRESET, help="x264 encoding preset")
    parser.add_argument("--out", default="out/reel.mp4", help="Output MP4 path")
    parser.add_argument("--cover-out", default="out/cover.png", help="Output cover PNG path (used with --cover)")
    parser.add_argument(
        "--audio",
        default=None,
        help="Optional audio file to mux (default: auto-detect assets/audio/master-mix.mp3)",
    )
    parser.add_argument("--start", type=non_negative_float, default=None, help="Optional start time in seconds")
    parser.add_argument("--end", type=non_negative_float, default=None, help="Optional end time in seconds")
    parser.add_argument("--root", default=None, help="Repository root (default: parent of scripts/)")
    return parser.parse_args(argv)


# --------------------------------------------------------------------------- #
# ffmpeg command builders
# --------------------------------------------------------------------------- #
def fmt_num(value: float) -> str:
    """Compact decimal string for ffmpeg arguments (30.0 -> '30', 29.97 -> '29.97')."""
    rounded = round(float(value), 6)
    if rounded.is_integer():
        return str(int(rounded))
    return f"{rounded:.6f}".rstrip("0").rstrip(".")


def build_video_cmd(out_video: Path, fps: float, crf: int, preset: str) -> list[str]:
    """ffmpeg command reading JPEG frames from stdin and encoding H.264 MP4."""
    return [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-nostats",
        "-f",
        "image2pipe",
        "-vcodec",
        "mjpeg",
        "-framerate",
        fmt_num(fps),
        "-i",
        "-",
        "-an",
        "-vf",
        VIDEO_SCALE_FILTER,
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        str(crf),
        "-preset",
        preset,
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_range",
        "tv",
        "-movflags",
        "+faststart",
        str(out_video),
    ]


def build_mux_cmd(video: Path, audio: Path, out: Path, start: float, duration: float) -> list[str]:
    """ffmpeg stream-copy mux: video copy + AAC audio, faststart, exact length."""
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-nostats",
        "-i",
        str(video),
    ]
    if start > 0:
        cmd += ["-ss", fmt_num(start)]
    cmd += ["-t", fmt_num(duration), "-i", str(audio)]
    cmd += [
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        # Pad audio with silence if the track is a hair shorter than the video
        # so -shortest always ends on the video's last frame, never early.
        "-af",
        "apad",
        "-c:a",
        "aac",
        "-b:a",
        AUDIO_BITRATE,
        "-ar",
        str(AUDIO_RATE),
        "-movflags",
        "+faststart",
        "-shortest",
        str(out),
    ]
    return cmd


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def validate_folder_name(raw: str, kind: str) -> str:
    name = (raw or "").strip().strip("/")
    if not name or name in {".", ".."} or "/" in name or "\\" in name:
        raise SystemExit(f"Invalid {kind} name: {raw!r}")
    return name


def png_size(path: Path) -> tuple[int, int] | None:
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
    except OSError:
        return None
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return int(width), int(height)


def human_size(num_bytes: int) -> str:
    return f"{num_bytes / (1024 * 1024):.2f} MB"


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    composition = validate_folder_name(args.composition, "composition")
    comp_dir = root / "compositions" / composition
    comp_index = comp_dir / "index.html"
    if not comp_index.is_file():
        comps_root = root / "compositions"
        available = sorted(p.name for p in comps_root.iterdir() if p.is_dir()) if comps_root.is_dir() else []
        raise SystemExit(
            f"Composition not found: {comp_index}\nAvailable: {', '.join(available) or '(none checked out)'}"
        )

    cover: str | None = None
    cover_index: Path | None = None
    if args.cover is not None and args.cover.strip():
        cover = validate_folder_name(args.cover, "cover")
        cover_index = root / "covers" / "html" / cover / "index.html"
        if not cover_index.is_file():
            covers_root = root / "covers" / "html"
            available = (
                sorted(p.name for p in covers_root.iterdir() if p.is_dir()) if covers_root.is_dir() else []
            )
            raise SystemExit(
                f"Cover not found: {cover_index}\nAvailable: {', '.join(available) or '(none checked out)'}"
            )

    audio_path: Path | None = None
    if args.audio:
        candidate = Path(args.audio)
        if not candidate.is_absolute():
            candidate = root / candidate
        if not candidate.is_file():
            raise SystemExit(f"Audio file not found: {candidate}")
        audio_path = candidate
    else:
        auto_audio = comp_dir / "assets" / "audio" / "master-mix.mp3"
        if auto_audio.is_file():
            audio_path = auto_audio

    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg was not found on PATH; install ffmpeg before rendering")

    out_path = Path(args.out)
    cover_out = Path(args.cover_out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if cover_index is not None:
        cover_out.parent.mkdir(parents=True, exist_ok=True)

    temp_video = out_path.parent / f".{out_path.stem}.video-only.{os.getpid()}.mp4"
    ffmpeg_log = out_path.parent / f".{out_path.stem}.ffmpeg.{os.getpid()}.log"

    httpd, port = start_static_server(root)
    comp_url = f"http://127.0.0.1:{port}/compositions/{composition}/index.html"
    fps = float(args.fps)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                args=[
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--force-color-profile=srgb",
                    "--font-render-hinting=none",
                ]
            )
            try:
                context = browser.new_context(
                    viewport={"width": FRAME_W, "height": FRAME_H},
                    device_scale_factor=1,
                )
                context.add_init_script(JS_BLOCK_MEDIA)
                page = context.new_page()
                page.set_default_timeout(60_000)
                page_errors: list[str] = []
                page.on("pageerror", lambda err: page_errors.append(str(err)))
                page.goto(comp_url, wait_until="load", timeout=60_000)
                page.evaluate(JS_WAIT_READY)
                page.evaluate(JS_PAUSE_MEDIA)

                raw_duration = page.evaluate(JS_GET_DURATION)
                if raw_duration is None or not math.isfinite(float(raw_duration)) or float(raw_duration) <= 0:
                    raise SystemExit("Could not read a positive data-duration from #stage")
                duration = float(raw_duration)

                start = 0.0 if args.start is None else float(args.start)
                end = duration if args.end is None else float(args.end)
                if start >= duration:
                    raise SystemExit(
                        f"--start {fmt_num(start)}s is at or past the composition duration ({duration:.3f}s)"
                    )
                if end > duration:
                    print(
                        f"[render] note: --end {fmt_num(end)}s exceeds duration {duration:.3f}s; clamping to duration",
                        flush=True,
                    )
                    end = duration
                if end <= start:
                    raise SystemExit(f"--end ({fmt_num(end)}s) must be greater than --start ({fmt_num(start)}s)")

                n_frames = max(1, int(round((end - start) * fps)))
                video_duration = n_frames / fps

                print(f"[render] composition: {composition}", flush=True)
                print(
                    f"[render] duration {duration:.3f}s | range {start:.3f}s -> {end:.3f}s | "
                    f"{n_frames} frames @ {fmt_num(fps)} fps ({video_duration:.3f}s)",
                    flush=True,
                )
                print(
                    f"[render] video: libx264 crf={args.crf} preset={args.preset} yuv420p 1080x1920 "
                    f"jpeg q{JPEG_QUALITY} -> {out_path}",
                    flush=True,
                )
                print(
                    f"[render] audio: {audio_path} (AAC {AUDIO_BITRATE}, {AUDIO_RATE} Hz)"
                    if audio_path
                    else "[render] audio: none (video only)",
                    flush=True,
                )

                # ---------------------------------------------------------- #
                # Frame-by-frame capture piped straight into ffmpeg
                # ---------------------------------------------------------- #
                video_cmd = build_video_cmd(temp_video, fps, args.crf, args.preset)
                report_step = max(1, n_frames // 10)
                next_report = report_step
                seek_method = "?"

                with open(ffmpeg_log, "wb") as log_handle:
                    proc = subprocess.Popen(
                        video_cmd,
                        stdin=subprocess.PIPE,
                        stdout=subprocess.DEVNULL,
                        stderr=log_handle,
                    )
                    started = time.time()
                    broken_pipe = False
                    try:
                        for i in range(n_frames):
                            t = start + i / fps
                            seek_method = page.evaluate(JS_RENDER_FRAME, [t, SETTLE_MS])
                            jpeg = page.screenshot(type="jpeg", quality=JPEG_QUALITY)
                            try:
                                proc.stdin.write(jpeg)
                            except BrokenPipeError:
                                broken_pipe = True
                                break
                            done = i + 1
                            if done >= next_report or done == n_frames:
                                elapsed = max(time.time() - started, 1e-6)
                                pct = 100.0 * done / n_frames
                                print(
                                    f"[render] frame {done}/{n_frames} ({pct:5.1f}%) t={t:7.2f}s "
                                    f"elapsed={elapsed:6.1f}s rate={done / elapsed:5.1f} fps",
                                    flush=True,
                                )
                                while next_report <= done:
                                    next_report += report_step
                        try:
                            proc.stdin.close()
                        except BrokenPipeError:
                            broken_pipe = True
                        returncode = proc.wait()
                    finally:
                        if proc.poll() is None:
                            proc.kill()
                            proc.wait()

                if broken_pipe and returncode == 0:
                    returncode = 1
                if returncode != 0:
                    err_text = ffmpeg_log.read_text(errors="replace") if ffmpeg_log.exists() else ""
                    raise SystemExit(
                        f"ffmpeg video encode failed (exit {returncode}).\n"
                        f"Command: {' '.join(video_cmd)}\n{err_text[-4000:]}"
                    )
                print(f"[render] frames captured via {seek_method}", flush=True)

                if page_errors:
                    print(f"[render] page errors ({len(page_errors)}):", file=sys.stderr)
                    for msg in page_errors[:10]:
                        print(f"  - {msg}", file=sys.stderr)

                page.close()

                # ---------------------------------------------------------- #
                # Cover PNG (optional)
                # ---------------------------------------------------------- #
                if cover is not None and cover_index is not None:
                    cover_url = f"http://127.0.0.1:{port}/covers/html/{cover}/index.html"
                    cover_page = context.new_page()
                    cover_page.set_default_timeout(60_000)
                    cover_page.goto(cover_url, wait_until="load", timeout=60_000)
                    cover_page.evaluate(JS_WAIT_READY)
                    cover_page.evaluate(JS_PAUSE_MEDIA)
                    cover_page.evaluate(JS_SETTLE, 300)
                    cover_page.screenshot(path=str(cover_out), type="png")
                    cover_page.close()
                    dims = png_size(cover_out)
                    if dims is None:
                        raise SystemExit(f"Cover screenshot is not a valid PNG: {cover_out}")
                    if dims != (FRAME_W, FRAME_H):
                        print(
                            f"[render] warning: cover PNG is {dims[0]}x{dims[1]}, "
                            f"expected {FRAME_W}x{FRAME_H}",
                            file=sys.stderr,
                        )
                    print(
                        f"[render] cover: {cover_out} ({dims[0]}x{dims[1]}, {human_size(cover_out.stat().st_size)})",
                        flush=True,
                    )
                context.close()
            finally:
                browser.close()

        # -------------------------------------------------------------- #
        # Finalize: mux audio (second fast stream-copy pass) or move video
        # -------------------------------------------------------------- #
        if audio_path is None:
            os.replace(temp_video, out_path)
            print(f"[done] video: {out_path} ({human_size(out_path.stat().st_size)}, video only)", flush=True)
        else:
            mux_cmd = build_mux_cmd(temp_video, audio_path, out_path, start, video_duration)
            result = subprocess.run(mux_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if result.returncode != 0:
                err_text = result.stderr.decode("utf-8", errors="replace")
                raise SystemExit(
                    f"ffmpeg audio mux failed (exit {result.returncode}).\n"
                    f"Command: {' '.join(mux_cmd)}\n{err_text[-4000:]}"
                )
            print(
                f"[done] video: {out_path} ({human_size(out_path.stat().st_size)}, "
                f"{n_frames} frames @ {fmt_num(fps)} fps, {video_duration:.3f}s, AAC {AUDIO_BITRATE})",
                flush=True,
            )
        if not out_path.is_file() or out_path.stat().st_size == 0:
            raise SystemExit(f"Render finished but output is missing or empty: {out_path}")
    finally:
        httpd.shutdown()
        httpd.server_close()
        for leftover in (temp_video, ffmpeg_log):
            try:
                leftover.unlink(missing_ok=True)
            except OSError:
                pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
