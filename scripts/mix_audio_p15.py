import os, json, subprocess

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
AUDIO = os.path.join(BASE, "intermediate/audio_p15")
BGM_SRC = os.path.join(BASE, "intermediate/audio_p14/bgm_edu.wav")

with open(os.path.join(AUDIO, "timing.json")) as f:
    meta = json.load(f)

total_dur = meta["total_dur"]

# Voice placements (exact ms)
voice_keys = ["01_hook", "02_rule", "03_groups", "04_traps", "05_examples", "06_quiz_q", "07_quiz_a_outro"]

# SFX placements: (sfx_name, time_sec, gain)
sfx_events = [
    # Scene 1
    ("pop", 0.40, 0.36),
    ("opop", 3.45, 0.34),
    ("chime", 10.03, 0.30),
    # Scene 2
    ("whoosh", 14.90, 0.32),
    ("pop", 17.18, 0.32),
    ("whoosh", 25.75, 0.28),
    ("pop", 28.04, 0.36),
    ("whoosh", 33.28, 0.30),
    ("thud", 35.25, 0.44),
    ("chime", 35.42, 0.30),
    ("opop", 39.22, 0.32),
    # Scene 3
    ("whoosh", 41.68, 0.32),
    ("pop", 51.48, 0.34),
    ("pop", 60.01, 0.34),
    ("pop", 64.40, 0.34),
    # Scene 4 (Exam Traps with soft error buzz!)
    ("whoosh", 65.38, 0.32),
    ("buzz", 69.26, 0.40),
    ("pop", 75.42, 0.34),
    ("buzz", 77.78, 0.40),
    ("pop", 83.58, 0.34),
    ("buzz", 85.42, 0.40),
    ("chime", 89.60, 0.30),
    # Scene 5 (3 Textbook Examples)
    ("whoosh", 91.86, 0.32),
    ("pop", 100.25, 0.34),
    ("whoosh", 102.20, 0.30),
    ("opop", 102.57, 0.30),
    ("pop", 109.57, 0.34),
    ("whoosh", 111.25, 0.30),
    ("opop", 111.51, 0.30),
    ("chime", 117.75, 0.32),
    # Scene 6 (Quiz)
    ("whoosh", 119.48, 0.32),
    ("opop", 120.32, 0.30),
    ("pop", 126.50, 0.34),
    ("pop", 129.25, 0.34),
    ("tick", 132.49, 0.42),
    ("tick", 133.49, 0.42),
    ("thud", 134.49, 0.40),
    ("chime", 134.56, 0.42),
    # Scene 7 (Cheat-sheet + Teaser + Challenge)
    ("whoosh", 144.45, 0.32),
    ("pop", 144.85, 0.32),
    ("opop", 147.61, 0.32),
    ("chime", 151.75, 0.36),
]

inputs = []
filter_parts = []

# Input 0: BGM looped & trimmed cleanly to total_dur
bgm_loop_path = os.path.join(AUDIO, "bgm_loop.wav")
# bgm_edu.wav is 151.20s, total_dur is 156.27s; crossfade 3s tail into start so loop is seamless
subprocess.run([
    "ffmpeg", "-y", "-i", BGM_SRC, "-i", BGM_SRC,
    "-filter_complex",
    f"[0:a][1:a]acrossfade=d=3.0:c1=tri:c2=tri,atrim=0:{total_dur:.2f},"
    f"afade=t=in:st=0:d=0.8,afade=t=out:st={total_dur-1.8:.2f}:d=1.8,volume=-22dB[bgm]",
    "-map", "[bgm]", "-ac", "2", "-ar", "44100", bgm_loop_path
], check=True, capture_output=True)

inputs.extend(["-i", bgm_loop_path])
mix_labels = ["[0:a]"]
idx = 1

# Voice inputs
for key in voice_keys:
    m = meta[key]
    inputs.extend(["-i", m["file"]])
    ms = int(round(m["start"] * 1000))
    lbl = f"[v{idx}]"
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo{lbl}")
    mix_labels.append(lbl)
    idx += 1

# SFX inputs
for s_name, s_time, s_gain in sfx_events:
    s_path = os.path.join(AUDIO, f"sfx_{s_name}.wav")
    inputs.extend(["-i", s_path])
    ms = int(round(s_time * 1000))
    lbl = f"[s{idx}]"
    filter_parts.append(f"[{idx}:a]volume={s_gain:.2f},adelay={ms}|{ms},aformat=channel_layouts=stereo{lbl}")
    mix_labels.append(lbl)
    idx += 1

n_mix = len(mix_labels)
filter_parts.append(
    f"{''.join(mix_labels)}amix=inputs={n_mix}:duration=first:dropout_transition=0:normalize=0,"
    f"alimiter=limit=0.95:attack=3:release=50[out]"
)

out_mp3 = os.path.join(AUDIO, "master-mix.mp3")
cmd = [
    "ffmpeg", "-y", *inputs,
    "-filter_complex", ";".join(filter_parts),
    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", out_mp3
]
subprocess.run(cmd, check=True, capture_output=True)
print(f"Created {out_mp3} ({os.path.getsize(out_mp3)/1024:.1f} KB)")
