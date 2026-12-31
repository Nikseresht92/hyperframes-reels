import os, subprocess, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
A_V3 = os.path.join(BASE, "intermediate/audio_p15_v3")
A_SFX = os.path.join(BASE, "intermediate/audio_p15")

with open(os.path.join(A_V3, "timing.json")) as f:
    t = json.load(f)

# Split 04_quiz around the natural pause (local 6.14s) to give a crisp 1.9s countdown gap
q_src = os.path.join(A_V3, "04_quiz_proc.wav")
q_part1 = os.path.join(A_V3, "04_quiz_p1.wav")
q_part2 = os.path.join(A_V3, "04_quiz_p2.wav")

subprocess.run(["ffmpeg", "-y", "-i", q_src, "-t", "6.14", "-c:a", "pcm_s16le", q_part1], check=True, capture_output=True)
subprocess.run(["ffmpeg", "-y", "-i", q_src, "-ss", "6.14", "-c:a", "pcm_s16le", q_part2], check=True, capture_output=True)

# Timeline anchors
S1 = 0.00
S2 = 6.20
S3 = 15.88
S4_P1 = 25.62   # ends at 25.62 + 6.14 = 31.76
PAUSE_DUR = 1.40
S4_P2 = round(S4_P1 + 6.14 + PAUSE_DUR, 3)  # 33.16
# p2 dur = 11.88 - 6.14 = 5.74 -> ends at 38.90
TOTAL_DUR = 39.50

print(f"V3 MIX TIMELINE: S1={S1}, S2={S2}, S3={S3}, S4_P1={S4_P1}, S4_P2={S4_P2}, TOTAL={TOTAL_DUR}")

# Build SFX hits list: (filename, start_sec, volume)
sfx_hits = [
    ("sfx_whoosh.wav", 0.02, 0.28),
    ("sfx_buzz.wav",   2.25, 0.34),  # Does slashed in Hook
    ("sfx_whoosh.wav", 6.18, 0.26),  # Transition to Rule
    ("sfx_buzz.wav",   8.10, 0.26),  # No Do/Does
    ("sfx_whoosh.wav", 12.40, 0.32), # Swap 'is' to front!
    ("sfx_pop.wav",    13.75, 0.30), # Lands in front slot
    ("sfx_whoosh.wav", 15.86, 0.24), # Transition to Groups
    ("sfx_pop.wav",    16.05, 0.26), # Group 1: I -> Am
    ("sfx_pop.wav",    17.85, 0.26), # Group 2: he/she/it -> Is
    ("sfx_pop.wav",    20.90, 0.26), # Group 3: you/we/they -> Are
    ("sfx_chime.wav",  23.75, 0.28), # + ing lock
    ("sfx_whoosh.wav", 25.60, 0.28), # Transition to Quiz
    ("sfx_tick.wav",   31.55, 0.32), # Countdown 3
    ("sfx_tick.wav",   32.12, 0.32), # Countdown 2
    ("sfx_tick.wav",   32.68, 0.35), # Countdown 1
    ("sfx_chime.wav",  33.42, 0.40), # Answer reveal!
    ("sfx_pop.wav",    36.85, 0.26), # CTA badge pop
]

bgm_src = os.path.join(A_SFX, "bgm_loop.wav")
bgm_trim = os.path.join(A_V3, "bgm_trim.wav")
subprocess.run([
    "ffmpeg", "-y", "-i", bgm_src, "-t", str(TOTAL_DUR),
    "-af", f"afade=t=in:st=0:d=0.35,afade=t=out:st={TOTAL_DUR-1.2}:d=1.2,volume=0.115",
    "-ac", "2", "-ar", "44100", bgm_trim
], check=True, capture_output=True)

inputs = [
    "-i", bgm_trim,
    "-i", os.path.join(A_V3, "01_hook_proc.wav"),
    "-i", os.path.join(A_V3, "02_rule_proc.wav"),
    "-i", os.path.join(A_V3, "03_groups_proc.wav"),
    "-i", q_part1,
    "-i", q_part2,
]

voice_delays = [int(S1*1000), int(S2*1000), int(S3*1000), int(S4_P1*1000), int(S4_P2*1000)]
fc_parts = []
mix_labels = ["[0:a]"]

for idx, dms in enumerate(voice_delays, start=1):
    lbl = f"[v{idx}]"
    fc_parts.append(f"[{idx}:a]adelay={dms}|{dms},aformat=channel_layouts=stereo:sample_rates=44100,volume=1.08{lbl}")
    mix_labels.append(lbl)

next_idx = 6
for sfx_name, st, vol in sfx_hits:
    inputs.extend(["-i", os.path.join(A_SFX, sfx_name)])
    dms = int(st * 1000)
    lbl = f"[s{next_idx}]"
    fc_parts.append(f"[{next_idx}:a]adelay={dms}|{dms},aformat=channel_layouts=stereo:sample_rates=44100,volume={vol}{lbl}")
    mix_labels.append(lbl)
    next_idx += 1

fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[outa]")
fc = ";".join(fc_parts)

out_mp3 = os.path.join(A_V3, "master-mix.mp3")
subprocess.run(
    ["ffmpeg", "-y"] + inputs + [
        "-filter_complex", fc,
        "-map", "[outa]",
        "-t", str(TOTAL_DUR),
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        out_mp3
    ],
    check=True, capture_output=True
)
print(f"DONE: {out_mp3}")
