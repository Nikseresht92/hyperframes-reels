#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path

BASE = Path("/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate")
AUD = BASE / "audio_p18_exp"
SFX_DIR = BASE / "audio_p15"
BGM_SRC = SFX_DIR / "bgm_loop.wav"
TIMING_RAW = json.loads((AUD / "timing.json").read_text(encoding="utf-8"))
TIMING = {c["name"]: c for c in TIMING_RAW["clips"]}
TOTAL = float(TIMING_RAW["total_dur"])

voice_keys = [
    "exp18_01_hook",
    "exp18_02_rule1",
    "exp18_03_rule2",
    "exp18_04_rule3",
    "exp18_05_traps",
    "exp18_06_cta",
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

# 2. Build SFX bus locked to Whisper word-level timestamps
sfx_events = [
    # Scene 1: Hook (0.00 -> 10.352)
    (3.02, "sfx_pop.wav",    0.32),  # writeing
    (4.30, "sfx_pop.wav",    0.32),  # writting
    (5.98, "sfx_buzz.wav",   0.40),  # both wrong
    (6.28, "sfx_thud.wav",   0.38),  # stamp
    (7.16, "sfx_chime.wav",  0.32),  # 90-sec promise

    # Scene 2: Vowels + Rule 1 (10.552 -> 25.649)
    (10.55,"sfx_whoosh.wav", 0.28),
    (12.61,"sfx_pop.wav",    0.26),  # a
    (13.09,"sfx_pop.wav",    0.26),  # e
    (13.57,"sfx_pop.wav",    0.26),  # i
    (14.03,"sfx_pop.wav",    0.26),  # o
    (14.30,"sfx_pop.wav",    0.26),  # u
    (19.25,"sfx_opop.wav",   0.32),  # speak
    (19.98,"sfx_chime.wav",  0.32),  # speaking
    (20.86,"sfx_opop.wav",   0.32),  # work
    (21.54,"sfx_chime.wav",  0.32),  # working

    # Scene 3: Rule 2 Drop silent -e (25.849 -> 42.575)
    (25.85,"sfx_whoosh.wav", 0.30),
    (32.79,"sfx_opop.wav",   0.32),  # write
    (33.40,"sfx_whoosh.wav", 0.36),  # e ejects
    (33.83,"sfx_chime.wav",  0.36),  # writing
    (34.31,"sfx_pop.wav",    0.32),  # 1 t
    (35.65,"sfx_opop.wav",   0.30),  # live
    (36.59,"sfx_chime.wav",  0.30),  # living
    (37.03,"sfx_opop.wav",   0.30),  # make
    (37.87,"sfx_chime.wav",  0.30),  # making
    (40.21,"sfx_chime.wav",  0.32),  # see -> seeing

    # Scene 4: Rule 3 CVC double (42.775 -> 65.309)
    (42.77,"sfx_whoosh.wav", 0.30),
    (48.31,"sfx_pop.wav",    0.26),  # C1
    (48.80,"sfx_pop.wav",    0.26),  # V
    (49.30,"sfx_pop.wav",    0.26),  # C2
    (52.10,"sfx_opop.wav",   0.32),  # sit
    (54.50,"sfx_thud.wav",   0.36),  # t -> tt
    (55.42,"sfx_chime.wav",  0.34),  # sitting
    (56.00,"sfx_opop.wav",   0.30),  # run
    (56.74,"sfx_thud.wav",   0.30),  # n -> nn
    (57.16,"sfx_chime.wav",  0.30),  # running
    (57.59,"sfx_opop.wav",   0.30),  # swim
    (58.15,"sfx_thud.wav",   0.30),  # m -> mm
    (58.47,"sfx_chime.wav",  0.32),  # swimming
    (61.43,"sfx_buzz.wav",   0.32),  # myth-buster "نه!"

    # Scene 5: 3 Exam Traps (65.509 -> 80.107)
    (65.51,"sfx_whoosh.wav", 0.30),
    (65.85,"sfx_opop.wav",   0.32),  # Trap 1
    (68.25,"sfx_buzz.wav",   0.32),  # readding X
    (69.37,"sfx_chime.wav",  0.30),  # reading
    (70.19,"sfx_opop.wav",   0.32),  # Trap 2
    (71.19,"sfx_thud.wav",   0.32),  # w,x,y lock
    (72.49,"sfx_buzz.wav",   0.32),  # playying X
    (73.89,"sfx_chime.wav",  0.30),  # playing
    (75.09,"sfx_chime.wav",  0.28),  # fixing
    (75.93,"sfx_opop.wav",   0.32),  # Trap 3
    (78.25,"sfx_buzz.wav",   0.32),  # studing X
    (79.61,"sfx_chime.wav",  0.32),  # studying

    # Scene 6: Saveable Cheat Sheet + Comment Challenge (80.307 -> 96.07)
    (80.31,"sfx_whoosh.wav", 0.30),
    (82.53,"sfx_pop.wav",    0.28),  # row 1
    (83.85,"sfx_pop.wav",    0.28),  # row 2
    (85.41,"sfx_pop.wav",    0.28),  # row 3
    (86.93,"sfx_thud.wav",   0.34),  # challenge card
    (89.79,"sfx_pop.wav",    0.28),  # A
    (90.13,"sfx_pop.wav",    0.28),  # B
    (90.49,"sfx_pop.wav",    0.28),  # C
    (91.03,"sfx_chime.wav",  0.32),  # CTA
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
    f"[0:a][1:a][bgm]amix=inputs=3:normalize=0:dropout_transition=0,alimiter=limit=0.95[out]",
    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
    str(master_mp3)
]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(f"Built {master_mp3} ({master_mp3.stat().st_size // 1024} KB, {len(sfx_events)} SFX events, TOTAL={TOTAL}s)")
