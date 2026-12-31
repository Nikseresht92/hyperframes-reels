#!/usr/bin/env python3
"""Render a 3x3 timeline contact sheet for a GSAP reel composition.

Loads compositions/<composition>/index.html in headless Chromium (Playwright),
seeks the paused GSAP timeline to 9 timestamps (auto = evenly spaced across
`#stage[data-duration]`), captures 1080x1920 screenshots and stitches them
into a labeled `contact-sheet.jpg` with Pillow.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import math
import socketserver
import sys
import threading
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

FRAME_W, FRAME_H = 1080, 1920
GRID_COLS, GRID_ROWS = 3, 3
AUTO_FRAMES = GRID_COLS * GRID_ROWS


# --------------------------------------------------------------------------- #
# Local static server (serves the repository root on 127.0.0.1)
# --------------------------------------------------------------------------- #
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # silence per-request logs
        pass


def start_static_server(root: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(root))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


# --------------------------------------------------------------------------- #
# Timestamp helpers
# --------------------------------------------------------------------------- #
def parse_timestamps(raw: str, duration: float) -> tuple[list[float], str]:
    raw = (raw or "").strip()
    if not raw:
        times = [duration * (i + 0.5) / AUTO_FRAMES for i in range(AUTO_FRAMES)]
        return times, "auto (evenly spaced)"

    parts = [p for p in raw.replace("\n", ",").replace(" ", ",").split(",") if p.strip()]
    times: list[float] = []
    for p in parts:
        try:
            t = float(p.strip())
        except ValueError:
            raise SystemExit(f"Invalid timestamp {p!r}: expected comma-separated seconds")
        if not math.isfinite(t) or t < 0:
            raise SystemExit(f"Invalid timestamp {p!r}: must be a non-negative number")
        times.append(t)

    if len(times) > AUTO_FRAMES:
        raise SystemExit(
            f"Got {len(times)} timestamps but the contact sheet grid is {GRID_COLS}x{GRID_ROWS} "
            f"(max {AUTO_FRAMES})"
        )
    times = [min(t, max(duration - 0.001, 0.0)) for t in times]
    return times, "manual"


# --------------------------------------------------------------------------- #
# JavaScript snippets evaluated in the page
# --------------------------------------------------------------------------- #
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

JS_SEEK = """
(t) => {
  if (window.__hf && typeof window.__hf.seek === 'function') {
    window.__hf.seek(t);
    return 'window.__hf.seek';
  }
  const list = window.__timelines ? Object.values(window.__timelines) : [];
  let tl = list.length ? list[0] : null;
  if (tl && typeof tl.pause === 'function') {
    tl.pause();
    if (typeof tl.time === 'function') tl.time(t, false);
    return 'window.__timelines[..].time';
  }
  if (typeof gsap !== 'undefined' && gsap.globalTimeline) {
    gsap.globalTimeline.pause();
    gsap.globalTimeline.time(t, false);
    return 'gsap.globalTimeline.time';
  }
  throw new Error('No seekable GSAP timeline found (__hf.seek / __timelines / gsap.globalTimeline)');
}
"""

JS_SETTLE = """
async () => {
  await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(resolve, 90))));
  return true;
}
"""


def mean_rgb(img: Image.Image) -> tuple[float, float, float]:
    small = img.resize((32, 57)).convert("RGB")
    pixels = list(small.getdata())
    n = len(pixels)
    return (
        sum(p[0] for p in pixels) / n,
        sum(p[1] for p in pixels) / n,
        sum(p[2] for p in pixels) / n,
    )


# --------------------------------------------------------------------------- #
# Contact sheet
# --------------------------------------------------------------------------- #
def load_font(size: int, bold: bool = False):
    names = (
        ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "NotoSans-Bold.ttf"]
        if bold
        else ["DejaVuSans.ttf", "LiberationSans-Regular.ttf", "NotoSans-Regular.ttf"]
    )
    dirs = [
        "/usr/share/fonts/truetype/dejavu",
        "/usr/share/fonts/truetype/liberation",
        "/usr/share/fonts/truetype/liberation2",
        "/usr/share/fonts/truetype/noto",
    ]
    for d in dirs:
        for name in names:
            candidate = Path(d) / name
            if candidate.is_file():
                try:
                    return ImageFont.truetype(str(candidate), size)
                except OSError:
                    pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def build_contact_sheet(
    frame_paths: list[Path],
    times: list[float],
    composition: str,
    duration: float,
    mode_label: str,
    out_path: Path,
) -> None:
    cell_w, cell_h = 360, 640
    gap = 14
    margin = 20
    label_h = 36
    header_h = 86
    border = (54, 66, 98)
    bg = (11, 15, 26)
    panel = (17, 23, 40)
    text_main = (238, 242, 255)
    text_dim = (148, 163, 184)
    accent = (250, 204, 21)

    sheet_w = margin * 2 + GRID_COLS * cell_w + (GRID_COLS - 1) * gap
    sheet_h = margin * 2 + header_h + GRID_ROWS * (cell_h + label_h) + (GRID_ROWS - 1) * gap
    sheet = Image.new("RGB", (sheet_w, sheet_h), bg)
    draw = ImageDraw.Draw(sheet)

    font_title = load_font(30, bold=True)
    font_sub = load_font(17)
    font_label = load_font(18, bold=True)
    font_small = load_font(13)

    # Header
    draw.text((margin, margin + 4), composition, font=font_title, fill=text_main)
    sub = (
        f"duration {duration:.2f}s  |  {len(frame_paths)} frame(s)  |  timestamps: {mode_label}  "
        f"|  3x3 contact sheet"
    )
    draw.text((margin, margin + 46), sub, font=font_sub, fill=text_dim)
    draw.line(
        [(margin, margin + header_h - 10), (sheet_w - margin, margin + header_h - 10)],
        fill=border,
        width=2,
    )

    top0 = margin + header_h
    for cell in range(GRID_COLS * GRID_ROWS):
        row, col = divmod(cell, GRID_COLS)
        x = margin + col * (cell_w + gap)
        y = top0 + row * (cell_h + label_h + gap)
        draw.rectangle([x - 1, y - 1, x + cell_w, y + cell_h], fill=panel, outline=border, width=2)

        if cell >= len(frame_paths):
            draw.text((x + cell_w // 2 - 8, y + cell_h // 2 - 10), "--", font=font_label, fill=text_dim)
            continue

        with Image.open(frame_paths[cell]) as im:
            thumb = im.convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x, y))
        draw.rectangle([x - 1, y - 1, x + cell_w, y + cell_h], outline=border, width=2)

        t = times[cell]
        frame_no = int(round(t * 30))
        label = f"{cell + 1}.  t = {t:05.2f}s"
        frame_txt = f"frame {frame_no} @30fps"
        draw.text((x + 2, y + cell_h + 6), label, font=font_label, fill=accent)
        bbox = draw.textbbox((0, 0), frame_txt, font=font_small)
        tw = bbox[2] - bbox[0]
        draw.text((x + cell_w - tw - 2, y + cell_h + 11), frame_txt, font=font_small, fill=text_dim)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, "JPEG", quality=90, optimize=True, subsampling=0)
    size_kb = out_path.stat().st_size / 1024
    print(f"Contact sheet written: {out_path} ({sheet_w}x{sheet_h}, {size_kb:.1f} KB)")


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--composition", required=True, help="Folder name under compositions/")
    parser.add_argument("--timestamps", default="", help="Optional comma-separated seconds (blank = auto 9)")
    parser.add_argument("--out", default="out/contact-sheet.jpg", help="Output JPEG path")
    parser.add_argument("--frames-dir", default="out/frames", help="Directory for individual PNG frames")
    parser.add_argument("--root", default=None, help="Repository root (default: parent of scripts/)")
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    composition = args.composition.strip().strip("/")
    if not composition or "/" in composition or "\\" in composition or composition in {".", ".."}:
        raise SystemExit(f"Invalid composition name: {args.composition!r}")

    comp_dir = root / "compositions" / composition
    if not (comp_dir / "index.html").is_file():
        comps_root = root / "compositions"
        available = (
            sorted(p.name for p in comps_root.iterdir() if p.is_dir()) if comps_root.is_dir() else []
        )
        raise SystemExit(
            f"Composition not found: {comp_dir / 'index.html'}\n"
            f"Available: {', '.join(available) or '(none checked out)'}"
        )

    frames_dir = Path(args.frames_dir)
    out_path = Path(args.out)

    httpd, port = start_static_server(root)
    url = f"http://127.0.0.1:{port}/compositions/{composition}/index.html"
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
            context = browser.new_context(
                viewport={"width": FRAME_W, "height": FRAME_H},
                device_scale_factor=1,
            )
            page = context.new_page()
            page.set_default_timeout(60_000)
            console_errors: list[str] = []
            page.on("pageerror", lambda err: console_errors.append(str(err)))
            page.goto(url, wait_until="load", timeout=60_000)
            page.evaluate(JS_WAIT_READY)

            duration = page.evaluate(JS_GET_DURATION)
            if duration is None or not math.isfinite(float(duration)) or float(duration) <= 0:
                raise SystemExit("Could not read a positive data-duration from #stage")
            duration = float(duration)
            times, mode_label = parse_timestamps(args.timestamps, duration)
            print(f"Loaded {url}")
            print(
                f"Composition duration: {duration:.3f}s | timestamps: {mode_label} -> "
                + ", ".join(f"{t:.2f}" for t in times)
            )

            frames_dir.mkdir(parents=True, exist_ok=True)
            frame_paths: list[Path] = []
            for idx, t in enumerate(times, start=1):
                t = max(0.0, min(float(t), duration))
                method = page.evaluate(JS_SEEK, t)
                page.evaluate(JS_SETTLE)
                page.evaluate("() => window.scrollTo(0, 0)")
                frame_path = frames_dir / f"frame-{idx:02d}-t{t:06.2f}.png"
                page.screenshot(path=str(frame_path), type="png")
                frame_paths.append(frame_path)
                with Image.open(frame_path) as im:
                    stat = mean_rgb(im)
                print(
                    f"  frame {idx}/{len(times)}: t={t:6.2f}s  mean_rgb="
                    f"({stat[0]:.0f},{stat[1]:.0f},{stat[2]:.0f})  via {method}"
                )

            if console_errors:
                print(f"Page errors ({len(console_errors)}):", file=sys.stderr)
                for msg in console_errors[:10]:
                    print(f"  - {msg}", file=sys.stderr)

            context.close()
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    build_contact_sheet(frame_paths, times, composition, duration, mode_label, out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
