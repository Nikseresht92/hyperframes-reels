import json
import subprocess
from pathlib import Path

BASE = Path("/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate")
AUD = BASE / "audio_p16v4"
SFX_DIR = BASE / "audio_p15"
BGM_SRC = SFX_DIR / "bgm_loop.wav"
TIMING = json.loads((AUD / "timing.json").read_text(encoding="utf-8"))
TOTAL = float(TIMING["total_dur"])

# 1. Build voice track (exact timestamps from timing.json)
voice_keys = ["01_hook", "02_recall", "03_machine", "04_you_trap", "05_names", "06_quiz_q", "07_quiz_a_outro"]
cmd = ["ffmpeg", "-y"]
filters = []
v_labels = []
for i, k in enumerate(voice_keys):
    info = TIMING[k]
    cmd += ["-i", info["file"]]
    ms = int(round(info["start"] * 1000))
    lbl = f"v{i}"
    filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms}[{lbl}]")
    v_labels.append(f"[{lbl}]")

voice_wav = AUD / "voice_bus.wav"
filters.append(f"{''.join(v_labels)}amix=inputs={len(v_labels)}:normalize=0:dropout_transition=0,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[vout]")
cmd += ["-filter_complex", ";".join(filters), "-map", "[vout]", "-c:a", "pcm_s16le", str(voice_wav)]
subprocess.run(cmd, check=True)

# 2. Build SFX bus
sfx_events = [
    (4.40,  "sfx_buzz.wav",   0.38),
    (6.70,  "sfx_chime.wav",  0.42),
    (11.91, "sfx_whoosh.wav", 0.30),
    (26.95, "sfx_whoosh.wav", 0.34),
    (27.49, "sfx_pop.wav",    0.42),
    (36.25, "sfx_whoosh.wav", 0.30),
    (39.40, "sfx_buzz.wav",   0.34),
    (45.38, "sfx_pop.wav",    0.40),
    (49.40, "sfx_whoosh.wav", 0.34),
    (49.74, "sfx_chime.wav",  0.40),
    (55.60, "sfx_buzz.wav",   0.36),
    (60.14, "sfx_pop.wav",    0.40),
    (67.19, "sfx_whoosh.wav", 0.30),
    (69.80, "sfx_buzz.wav",   0.32),
    (72.58, "sfx_pop.wav",    0.38),
    (75.80, "sfx_whoosh.wav", 0.32),
    (80.64, "sfx_pop.wav",    0.38),
    (83.80, "sfx_thud.wav",   0.45),
    (85.80, "sfx_buzz.wav",   0.40),
    (87.80, "sfx_chime.wav",  0.42),
    (90.65, "sfx_whoosh.wav", 0.30),
    (92.80, "sfx_buzz.wav",   0.32),
    (95.18, "sfx_pop.wav",    0.38),
    (97.40, "sfx_whoosh.wav", 0.32),
    (101.34,"sfx_pop.wav",    0.38),
    (103.84,"sfx_whoosh.wav", 0.30),
    (106.40,"sfx_buzz.wav",   0.32),
    (109.38,"sfx_pop.wav",    0.38),
    (112.00,"sfx_whoosh.wav", 0.32),
    (119.10,"sfx_whoosh.wav", 0.30),
    (120.50,"sfx_buzz.wav",   0.32),
    (121.98,"sfx_pop.wav",    0.38),
    (123.00,"sfx_whoosh.wav", 0.32),
    (127.15,"sfx_whoosh.wav", 0.30),
    (129.40,"sfx_buzz.wav",   0.32),
    (131.18,"sfx_pop.wav",    0.38),
    (132.40,"sfx_whoosh.wav", 0.32),
    (138.93,"sfx_whoosh.wav", 0.32),
    (141.50,"sfx_opop.wav",   0.34),
    (141.85,"sfx_opop.wav",   0.34),
    (142.20,"sfx_opop.wav",   0.34),
    (151.63,"sfx_tick.wav",   0.52),
    (152.63,"sfx_tick.wav",   0.52),
    (153.63,"sfx_chime.wav",  0.50),
    (162.55,"sfx_whoosh.wav", 0.30),
    (168.50,"sfx_pop.wav",    0.42),
]

cmd_s = ["ffmpeg", "-y"]
s_filters = []
s_labels = []
for i, (t, fn, vol) in enumerate(sfx_events):
    cmd_s += ["-i", str(SFX_DIR / fn)]
    ms = int(round(t * 1000))
    lbl = f"s{i}"
    s_filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[{lbl}]")
    s_labels.append(f"[{lbl}]")

sfx_wav = AUD / "sfx_bus.wav"
s_filters.append(f"{''.join(s_labels)}amix=inputs={len(s_labels)}:normalize=0:dropout_transition=0,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[sout]")
cmd_s += ["-filter_complex", ";".join(s_filters), "-map", "[sout]", "-c:a", "pcm_s16le", str(sfx_wav)]
subprocess.run(cmd_s, check=True)

# 3. Master mix: Voice + SFX + Looped Instrumental BGM (with -stream_loop -1 so zero truncation!)
master_mp3 = AUD / "master-mix.mp3"
fade_out_st = max(0.0, TOTAL - 1.8)
cmd_m = [
    "ffmpeg", "-y",
    "-i", str(voice_wav),
    "-i", str(sfx_wav),
    "-stream_loop", "-1", "-i", str(BGM_SRC),
    "-filter_complex",
    f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{TOTAL:.3f},asetpts=PTS-STARTPTS,"
    f"volume=0.14,afade=t=in:st=0:d=0.5,afade=t=out:st={fade_out_st:.3f}:d=1.8[bgm];"
    f"[0:a][1:a][bgm]amix=inputs=3:normalize=0:dropout_transition=0,"
    f"alimiter=limit=0.95:attack=5:release=50,atrim=0:{TOTAL:.3f}[out]",
    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000",
    str(master_mp3)
]
subprocess.run(cmd_m, check=True)

# Verify exact duration
dur = subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", str(master_mp3)
]).decode().strip()
print(f"Master mix ready: {master_mp3} | duration={dur}s (target {TOTAL:.2f}s)")
