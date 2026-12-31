import os, subprocess, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
A_P16 = os.path.join(BASE, "intermediate/audio_p16")
A_SFX = os.path.join(BASE, "intermediate/audio_p15")

with open(os.path.join(A_P16, "timing.json")) as f:
    t = json.load(f)

TOTAL_DUR = t["total_dur"]

sfx_hits = [
    # Scene 1: Hook
    ("sfx_whoosh.wav", 0.02, 0.25),
    ("sfx_pop.wav",    1.68, 0.24),
    ("sfx_buzz.wav",   8.10, 0.26),  # Half-point warning
    # Scene 2: Rule & Recall
    ("sfx_whoosh.wav", 15.30, 0.26),
    ("sfx_pop.wav",    21.80, 0.24), # Yes formula
    ("sfx_pop.wav",    25.40, 0.24), # No formula
    ("sfx_whoosh.wav", 33.15, 0.28), # Ali -> he swap!
    ("sfx_pop.wav",    36.10, 0.26), # Yes, he is.
    ("sfx_pop.wav",    38.20, 0.26), # No, he isn't.
    # Scene 3: 3 Groups
    ("sfx_whoosh.wav", 42.44, 0.25),
    ("sfx_pop.wav",    45.40, 0.26), # Are you -> I
    ("sfx_pop.wav",    50.20, 0.26), # he/she/it -> is
    ("sfx_pop.wav",    55.50, 0.26), # they/we -> are
    # Scene 4: 3 Exam Traps
    ("sfx_whoosh.wav", 61.24, 0.28),
    ("sfx_buzz.wav",   67.90, 0.30), # Trap 1: Yes, he's!
    ("sfx_chime.wav",  70.50, 0.26), # Fix 1: Yes, he is.
    ("sfx_buzz.wav",   74.90, 0.30), # Trap 2: Yes, Ali is!
    ("sfx_chime.wav",  77.60, 0.26), # Fix 2: Yes, he is.
    ("sfx_buzz.wav",   82.80, 0.30), # Trap 3: verb-ing in short answer!
    ("sfx_chime.wav",  85.90, 0.26), # Fix 3: just be
    # Scene 5: 3 Examples
    ("sfx_whoosh.wav", 88.97, 0.25),
    ("sfx_pop.wav",    91.05, 0.24), # cooking vocab
    ("sfx_pop.wav",    93.00, 0.26), # Ex 1
    ("sfx_pop.wav",    100.90, 0.24),# packing vocab
    ("sfx_pop.wav",    102.70, 0.26),# Ex 2
    ("sfx_pop.wav",    109.80, 0.24),# talking vocab
    ("sfx_pop.wav",    111.55, 0.26),# Ex 3
    # Scene 6: Quiz
    ("sfx_whoosh.wav", 117.65, 0.28),
    ("sfx_pop.wav",    124.50, 0.22), # Opt A
    ("sfx_pop.wav",    126.80, 0.22), # Opt B
    ("sfx_pop.wav",    129.00, 0.22), # Opt C
    ("sfx_tick.wav",   132.95, 0.34), # Countdown 2
    ("sfx_tick.wav",   133.90, 0.36), # Countdown 1
    ("sfx_chime.wav",  134.86, 0.42), # Reveal!
    # Scene 7: Cheat-sheet Outro
    ("sfx_whoosh.wav", 140.40, 0.26),
    ("sfx_pop.wav",    144.90, 0.24), # Save CTA
    ("sfx_pop.wav",    149.90, 0.24), # Next video teaser
]

bgm_src = os.path.join(A_SFX, "bgm_loop.wav")
bgm_trim = os.path.join(A_P16, "bgm_trim.wav")
subprocess.run([
    "ffmpeg", "-y", "-i", bgm_src, "-t", str(TOTAL_DUR),
    "-af", f"afade=t=in:st=0:d=0.8,afade=t=out:st={TOTAL_DUR-1.8}:d=1.8,volume=0.095",
    "-ac", "2", "-ar", "44100", bgm_trim
], check=True, capture_output=True)

inputs = ["-i", bgm_trim]
voice_keys = ["01_hook", "02_rule", "03_groups", "04_traps", "05_examples", "06_quiz_q", "07_quiz_a_outro"]
fc_parts = []
mix_labels = ["[0:a]"]

for idx, k in enumerate(voice_keys, start=1):
    inputs.extend(["-i", t[k]["file"]])
    dms = int(t[k]["start"] * 1000)
    lbl = f"[v{idx}]"
    fc_parts.append(f"[{idx}:a]adelay={dms}|{dms},aformat=channel_layouts=stereo:sample_rates=44100,volume=1.08{lbl}")
    mix_labels.append(lbl)

next_idx = len(voice_keys) + 1
for sfx_name, st, vol in sfx_hits:
    inputs.extend(["-i", os.path.join(A_SFX, sfx_name)])
    dms = int(st * 1000)
    lbl = f"[s{next_idx}]"
    fc_parts.append(f"[{next_idx}:a]adelay={dms}|{dms},aformat=channel_layouts=stereo:sample_rates=44100,volume={vol}{lbl}")
    mix_labels.append(lbl)
    next_idx += 1

fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[outa]")
fc = ";".join(fc_parts)

out_mp3 = os.path.join(A_P16, "master-mix.mp3")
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
print(f"DONE P16 MASTER: {out_mp3} ({TOTAL_DUR}s)")
