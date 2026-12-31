#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path

BASE = Path("/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate")
AUD = BASE / "audio_p18"
SFX_DIR = BASE / "audio_p15"
BGM_SRC = SFX_DIR / "bgm_loop.wav"
TIMING = json.loads((AUD / "timing.json").read_text(encoding="utf-8"))
TOTAL = float(TIMING["TOTAL_DUR"])

voice_keys = [
    "p18_01_hook",
    "p18_02_rule1",
    "p18_03_rule2",
    "p18_04_rule3",
    "p18_05_traps",
    "p18_06_cta",
]

# 1. Build voice bus
cmd = ["ffmpeg", "-y"]
filters = []
v_labels = []
for i, k in enumerate(voice_keys):
    info = TIMING[k]
    wav = str(AUD / f"{k}_proc.wav")
    cmd += ["-i", wav]
    ms = int(round(info["start"] * 1000))
    lbl = f"v{i}"
    filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms}[{lbl}]")
    v_labels.append(f"[{lbl}]")

voice_wav = AUD / "voice_bus.wav"
filters.append(
    f"{''.join(v_labels)}amix=inputs={len(v_labels)}:normalize=0:dropout_transition=0,"
    f"apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[vout]"
)
cmd += ["-filter_complex", ";".join(filters), "-map", "[vout]", "-c:a", "pcm_s16le", str(voice_wav)]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 2. Build SFX bus synced to exact visual beats
s1 = TIMING["p18_01_hook"]["start"]
s2 = TIMING["p18_02_rule1"]["start"]
s3 = TIMING["p18_03_rule2"]["start"]
s4 = TIMING["p18_04_rule3"]["start"]
s5 = TIMING["p18_05_traps"]["start"]
s6 = TIMING["p18_06_cta"]["start"]

sfx_events = [
    # Scene 1: Hook (Whisper word-synced)
    (3.75,  "sfx_pop.wav",    0.32),
    (5.65,  "sfx_pop.wav",    0.32),
    (7.65,  "sfx_buzz.wav",   0.40),
    (7.95,  "sfx_thud.wav",   0.38),
    (9.50,  "sfx_chime.wav",  0.32),

    # Scene 2: Vowels + Rule 1 (Whisper word-synced)
    (13.17, "sfx_whoosh.wav", 0.28),
    (17.35, "sfx_pop.wav",    0.26),  # a
    (18.28, "sfx_pop.wav",    0.26),  # e
    (18.82, "sfx_pop.wav",    0.26),  # i
    (19.25, "sfx_pop.wav",    0.26),  # o
    (19.72, "sfx_pop.wav",    0.26),  # u
    (25.65, "sfx_opop.wav",   0.32),  # speak
    (28.90, "sfx_chime.wav",  0.32),  # speaking
    (30.25, "sfx_opop.wav",   0.32),  # work
    (32.20, "sfx_chime.wav",  0.32),  # working

    # Scene 3: Rule 2 Drop silent -e (Whisper word-synced)
    (33.18, "sfx_whoosh.wav", 0.30),
    (41.55, "sfx_opop.wav",   0.32),  # write
    (43.65, "sfx_whoosh.wav", 0.36),  # e ejects
    (44.85, "sfx_chime.wav",  0.36),  # writing
    (46.50, "sfx_pop.wav",    0.32),  # single t
    (47.90, "sfx_opop.wav",   0.30),  # live
    (49.85, "sfx_chime.wav",  0.30),  # living
    (50.90, "sfx_opop.wav",   0.30),  # make
    (52.80, "sfx_chime.wav",  0.30),  # making
    (54.40, "sfx_chime.wav",  0.32),  # see -> seeing

    # Scene 4: Rule 3 CVC double (Whisper word-synced)
    (59.89, "sfx_whoosh.wav", 0.30),
    (68.20, "sfx_pop.wav",    0.26),  # C
    (68.92, "sfx_pop.wav",    0.26),  # V
    (69.55, "sfx_pop.wav",    0.26),  # C
    (75.25, "sfx_opop.wav",   0.32),  # sit
    (79.05, "sfx_thud.wav",   0.36),  # t -> tt clone
    (79.95, "sfx_chime.wav",  0.34),  # sitting
    (81.18, "sfx_opop.wav",   0.30),  # run
    (82.85, "sfx_thud.wav",   0.30),  # n -> nn
    (83.65, "sfx_chime.wav",  0.30),  # running
    (84.95, "sfx_opop.wav",   0.30),  # swim
    (86.80, "sfx_thud.wav",   0.30),  # m -> mm
    (87.85, "sfx_chime.wav",  0.32),  # swimming

    # Scene 5: 3 Exam Traps (Whisper word-synced)
    (88.77, "sfx_whoosh.wav", 0.30),
    (90.69, "sfx_opop.wav",   0.32),  # Trap 1
    (96.35, "sfx_buzz.wav",   0.32),  # readding X
    (97.55, "sfx_chime.wav",  0.30),  # reading
    (99.39, "sfx_opop.wav",   0.32),  # Trap 2
    (100.65,"sfx_thud.wav",   0.32),  # padlock slam
    (103.25,"sfx_buzz.wav",   0.32),  # playying X
    (104.45,"sfx_chime.wav",  0.30),  # playing
    (107.90,"sfx_opop.wav",   0.32),  # Trap 3
    (110.95,"sfx_buzz.wav",   0.32),  # studiing X
    (113.85,"sfx_chime.wav",  0.32),  # studying

    # Scene 6: Cheat sheet + Challenge (Whisper word-synced)
    (115.20,"sfx_whoosh.wav", 0.30),
    (118.24,"sfx_pop.wav",    0.28),  # row 1
    (121.32,"sfx_pop.wav",    0.28),  # row 2
    (123.34,"sfx_pop.wav",    0.28),  # row 3
    (129.60,"sfx_thud.wav",   0.34),  # challenge card
    (132.25,"sfx_pop.wav",    0.28),  # A
    (132.55,"sfx_pop.wav",    0.28),  # B
    (132.85,"sfx_pop.wav",    0.28),  # C
    (133.90,"sfx_chime.wav",  0.32),  # CTA
]
cmd = ["ffmpeg", "-y"]
filters = []
s_labels = []
for i, (t, fn, vol) in enumerate(sfx_events):
    cmd += ["-i", str(SFX_DIR / fn)]
    ms = max(0, int(round(t * 1000)))
    lbl = f"s{i}"
    filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[{lbl}]")
    s_labels.append(f"[{lbl}]")

sfx_wav = AUD / "sfx_bus.wav"
filters.append(
    f"{''.join(s_labels)}amix=inputs={len(s_labels)}:normalize=0:dropout_transition=0,"
    f"apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[sout]"
)
cmd += ["-filter_complex", ";".join(filters), "-map", "[sout]", "-c:a", "pcm_s16le", str(sfx_wav)]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 3. Mix Voice + SFX + Pure Instrumental BGM (ducked to 0.14 with fade-in/out)
master_mp3 = AUD / "master-mix.mp3"
fade_out_start = max(0.0, TOTAL - 1.8)
cmd = [
    "ffmpeg", "-y",
    "-i", str(voice_wav),
    "-i", str(sfx_wav),
    "-stream_loop", "-1", "-i", str(BGM_SRC),
    "-filter_complex",
    f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{TOTAL:.3f},"
    f"volume=0.14,afade=t=in:st=0:d=0.6,afade=t=out:st={fade_out_start:.3f}:d=1.8[bgm];"
    f"[0:a][1:a][bgm]amix=inputs=3:normalize=0:dropout_transition=0,"
    f"alimiter=limit=0.95:attack=5:release=50[out]",
    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", str(master_mp3)
]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

dur = subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", str(master_mp3)
]).decode().strip()
print(f"OK master-mix.mp3: {dur}s ({master_mp3.stat().st_size // 1024} KB), {len(sfx_events)} SFX events")
