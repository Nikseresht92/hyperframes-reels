import os, json, subprocess

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
AUDIO_V2 = os.path.join(BASE, "intermediate/audio_p15_v2")
SFX_DIR = os.path.join(BASE, "intermediate/audio_p15")
BGM_SRC = os.path.join(BASE, "intermediate/audio_p14/bgm_edu.wav")

with open(os.path.join(AUDIO_V2, "timing.json")) as f:
    meta = json.load(f)

total_dur = meta["total_dur"]
voice_keys = ["01_hook", "02_rule_groups", "03_traps_examples", "04_quiz_q", "05_quiz_a_cta"]

sfx_events = [
    # Scene 1: Instant mistake-shock hook!
    ("buzz", 0.12, 0.42),
    ("chime", 4.86, 0.30),
    # Scene 2: Rule & Hero Swap
    ("whoosh", 8.74, 0.32),
    ("pop", 11.85, 0.32),
    ("whoosh", 15.20, 0.30),
    ("thud", 18.95, 0.44),
    ("chime", 19.05, 0.32),
    ("opop", 20.39, 0.32),
    # Scene 3: Subject Groups
    ("whoosh", 22.34, 0.32),
    ("pop", 29.60, 0.34),
    ("pop", 35.15, 0.34),
    ("pop", 37.82, 0.34),
    # Scene 4: 2 Rapid Traps
    ("whoosh", 39.10, 0.32),
    ("buzz", 41.67, 0.40),
    ("pop", 46.20, 0.34),
    ("buzz", 47.69, 0.40),
    ("chime", 50.75, 0.30),
    # Scene 5: 2 Textbook Examples
    ("whoosh", 52.30, 0.32),
    ("pop", 56.40, 0.34),
    ("whoosh", 58.50, 0.30),
    ("opop", 58.65, 0.30),
    ("chime", 62.50, 0.32),
    # Scene 6: Quiz
    ("whoosh", 64.04, 0.32),
    ("opop", 65.28, 0.30),
    ("pop", 71.70, 0.34),
    ("pop", 74.45, 0.34),
    ("tick", 77.82, 0.42),
    ("tick", 78.82, 0.42),
    ("thud", 79.82, 0.42),
    ("chime", 79.90, 0.42),
    # Scene 7: Cheat-sheet + Challenge
    ("whoosh", 87.80, 0.32),
    ("pop", 88.20, 0.32),
    ("chime", 91.35, 0.36),
]

bgm_trim = os.path.join(AUDIO_V2, "bgm_trim.wav")
subprocess.run([
    "ffmpeg", "-y", "-i", BGM_SRC,
    "-af", f"atrim=0:{total_dur:.2f},afade=t=in:st=0:d=0.6,afade=t=out:st={total_dur-1.6:.2f}:d=1.6,volume=-22dB",
    "-ac", "2", "-ar", "44100", bgm_trim
], check=True, capture_output=True)

inputs = ["-i", bgm_trim]
filter_parts = []
mix_labels = ["[0:a]"]
idx = 1

for key in voice_keys:
    m = meta[key]
    inputs.extend(["-i", m["file"]])
    ms = int(round(m["start"] * 1000))
    lbl = f"[v{idx}]"
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo{lbl}")
    mix_labels.append(lbl)
    idx += 1

for s_name, s_time, s_gain in sfx_events:
    s_path = os.path.join(SFX_DIR, f"sfx_{s_name}.wav")
    inputs.extend(["-i", s_path])
    ms = int(round(s_time * 1000))
    lbl = f"[s{idx}]"
    filter_parts.append(f"[{idx}:a]volume={s_gain:.2f},adelay={ms}|{ms},aformat=channel_layouts=stereo{lbl}")
    mix_labels.append(lbl)
    idx += 1

filter_parts.append(
    f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,"
    f"alimiter=limit=0.95:attack=3:release=50[out]"
)

out_mp3 = os.path.join(AUDIO_V2, "master-mix.mp3")
subprocess.run([
    "ffmpeg", "-y", *inputs,
    "-filter_complex", ";".join(filter_parts),
    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", out_mp3
], check=True, capture_output=True)
print(f"Created V2 {out_mp3} ({os.path.getsize(out_mp3)/1024:.1f} KB, dur={total_dur}s)")
