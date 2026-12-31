import os, subprocess, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
A_P16 = os.path.join(BASE, "intermediate/audio_p16v2")
A_SFX = os.path.join(BASE, "intermediate/audio_p15")

with open(os.path.join(A_P16, "timing.json")) as f:
    t = json.load(f)

TOTAL_DUR = t["total_dur"]

sfx_hits = [
    # 01 Hook (0.00 -> 10.14)
    ("sfx_whoosh.wav", 0.02, 0.25),
    ("sfx_pop.wav",    2.93, 0.24),
    ("sfx_chime.wav",  5.75, 0.24),

    # 02 Recall: Statement -> Question (10.32 -> 34.75)
    ("sfx_whoosh.wav", 10.32, 0.26),
    ("sfx_pop.wav",    17.97, 0.24),  # Ali is studying.
    ("sfx_whoosh.wav", 25.20, 0.28),  # Swap first 2 words!
    ("sfx_pop.wav",    29.09, 0.26),  # Is Ali studying?

    # 03 3-Slot Swap Machine: Pos + Neg (34.93 -> 66.10)
    ("sfx_whoosh.wav", 34.93, 0.26),
    ("sfx_buzz.wav",   38.25, 0.22),  # Strike studying!
    ("sfx_whoosh.wav", 44.08, 0.26),  # Swap Is <-> Ali
    ("sfx_pop.wav",    46.23, 0.26),  # Ali -> he
    ("sfx_chime.wav",  50.67, 0.28),  # Yes, he is.
    ("sfx_buzz.wav",   54.74, 0.28),  # Don't write Yes, he's!
    ("sfx_whoosh.wav", 59.10, 0.25),  # Negative swap
    ("sfx_pop.wav",    64.67, 0.28),  # No, he isn't.

    # 04 You Exception + Red I amn't Trap (66.28 -> 102.62)
    ("sfx_whoosh.wav", 66.28, 0.26),
    ("sfx_pop.wav",    72.99, 0.24),  # you -> I
    ("sfx_chime.wav",  77.95, 0.26),  # Yes, I am.
    ("sfx_pop.wav",    80.37, 0.25),  # No, I'm not.
    ("sfx_buzz.wav",   84.28, 0.34),  # RED TRAP: I amn't!
    ("sfx_chime.wav",  88.70, 0.26),  # Only I'm not!
    ("sfx_whoosh.wav", 90.07, 0.26),  # Plural you -> we
    ("sfx_chime.wav",  98.69, 0.26),  # Yes, we are.
    ("sfx_pop.wav",   100.62, 0.25),  # No, we aren't.

    # 05 Names -> Pronouns + Swap (102.81 -> 135.24)
    ("sfx_whoosh.wav", 102.81, 0.26),
    ("sfx_pop.wav",    108.33, 0.24), # Is your mother cooking dinner?
    ("sfx_pop.wav",    112.81, 0.25), # mother -> she
    ("sfx_chime.wav",  115.42, 0.26), # Yes, she is.
    ("sfx_pop.wav",    117.86, 0.25), # No, she isn't.
    ("sfx_whoosh.wav", 120.76, 0.26), # Ex 2: Ali and Reza
    ("sfx_pop.wav",    124.61, 0.25), # Ali and Reza -> they
    ("sfx_chime.wav",  126.80, 0.26), # Yes, they are.
    ("sfx_pop.wav",    129.16, 0.25), # No, they aren't.
    ("sfx_buzz.wav",   131.93, 0.24), # Never repeat noun/ing!

    # 06 Quiz Q (135.42 -> 148.30 + 2s pause)
    ("sfx_whoosh.wav", 135.42, 0.28),
    ("sfx_pop.wav",    141.60, 0.22), # Opt A
    ("sfx_pop.wav",    143.37, 0.22), # Opt B
    ("sfx_pop.wav",    145.59, 0.22), # Opt C
    ("sfx_tick.wav",   148.35, 0.34), # Countdown 2
    ("sfx_tick.wav",   149.30, 0.36), # Countdown 1

    # 07 Quiz A + Outro (150.30 -> 174.18)
    ("sfx_chime.wav",  150.32, 0.42), # Reveal C!
    ("sfx_whoosh.wav", 159.38, 0.26), # 3-step cheat sheet
    ("sfx_pop.wav",    161.71, 0.22), # Step 1
    ("sfx_pop.wav",    163.86, 0.22), # Step 2
    ("sfx_pop.wav",    166.40, 0.22), # Step 3
    ("sfx_pop.wav",    170.10, 0.24), # Comment challenge
]

bgm_src = os.path.join(A_SFX, "bgm_loop.wav")
bgm_trim = os.path.join(A_P16, "bgm_trim.wav")
subprocess.run([
    "ffmpeg", "-y", "-stream_loop", "-1", "-i", bgm_src, "-t", str(TOTAL_DUR),
    "-af", f"afade=t=in:st=0:d=0.8,afade=t=out:st={TOTAL_DUR-1.8}:d=1.8,volume=0.095",
    "-ac", "2", "-ar", "44100", bgm_trim
], check=True, capture_output=True)

inputs = ["-i", bgm_trim]
voice_keys = ["01_hook", "02_recall", "03_machine", "04_you_trap", "05_names", "06_quiz_q", "07_quiz_a_outro"]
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
print(f"DONE P16V2 MASTER: {out_mp3} ({TOTAL_DUR}s)")
