import os, subprocess, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
A_P16 = os.path.join(BASE, "intermediate/audio_p16v3")
A_SFX = os.path.join(BASE, "intermediate/audio_p15")

with open(os.path.join(A_P16, "timing.json")) as f:
    t = json.load(f)

TOTAL_DUR = t["total_dur"]

sfx_hits = [
    # 01 Hook (0.00 -> 11.88)
    ("sfx_whoosh.wav", 0.02, 0.25),
    ("sfx_buzz.wav",   4.60, 0.26),  # Yes, he's!
    ("sfx_chime.wav",  6.90, 0.26),  # Yes, he is!

    # 02 Recall (12.06 -> 36.55)
    ("sfx_whoosh.wav", 12.06, 0.26),
    ("sfx_pop.wav",    19.70, 0.24),
    ("sfx_whoosh.wav", 26.90, 0.28),
    ("sfx_pop.wav",    30.80, 0.26),

    # 03 3-Slot Machine (36.73 -> 67.91)
    ("sfx_whoosh.wav", 36.73, 0.26),
    ("sfx_buzz.wav",   40.05, 0.22),
    ("sfx_whoosh.wav", 45.88, 0.26),
    ("sfx_pop.wav",    48.03, 0.26),
    ("sfx_chime.wav",  52.47, 0.28),
    ("sfx_buzz.wav",   56.54, 0.28),
    ("sfx_whoosh.wav", 60.90, 0.25),
    ("sfx_pop.wav",    66.47, 0.28),

    # 04 You Exception + Red Trap (68.09 -> 105.09)
    ("sfx_whoosh.wav", 68.09, 0.26),
    ("sfx_pop.wav",    74.80, 0.24),
    ("sfx_chime.wav",  79.90, 0.26),
    ("sfx_pop.wav",    82.40, 0.25),
    ("sfx_buzz.wav",   87.50, 0.34),  # I amn't!
    ("sfx_chime.wav",  90.60, 0.26),
    ("sfx_whoosh.wav", 91.91, 0.26),  # plural you -> we
    ("sfx_chime.wav", 100.80, 0.26),
    ("sfx_pop.wav",   103.10, 0.25),

    # 05 Names -> she / it / they (105.27 -> 140.68)
    ("sfx_whoosh.wav", 105.27, 0.26),
    ("sfx_pop.wav",    112.60, 0.25), # your mother -> she
    ("sfx_chime.wav",  115.60, 0.26),
    ("sfx_pop.wav",    118.20, 0.25),
    ("sfx_whoosh.wav", 120.77, 0.26), # Ex 2: the cat -> it
    ("sfx_pop.wav",    123.50, 0.25),
    ("sfx_chime.wav",  125.60, 0.26),
    ("sfx_pop.wav",    127.60, 0.25),
    ("sfx_whoosh.wav", 128.91, 0.26), # Ex 3: Ali and Reza -> they
    ("sfx_pop.wav",    132.40, 0.25),
    ("sfx_chime.wav",  134.50, 0.26),
    ("sfx_pop.wav",    136.60, 0.25),
    ("sfx_buzz.wav",   138.60, 0.24),

    # 06 Quiz Q (140.86 -> 153.74 + 2s pause)
    ("sfx_whoosh.wav", 140.86, 0.28),
    ("sfx_pop.wav",    147.00, 0.22),
    ("sfx_pop.wav",    148.80, 0.22),
    ("sfx_pop.wav",    151.00, 0.22),
    ("sfx_tick.wav",   153.80, 0.34),
    ("sfx_tick.wav",   154.75, 0.36),

    # 07 Quiz A + Outro (155.74 -> 179.69)
    ("sfx_chime.wav",  155.78, 0.42),
    ("sfx_whoosh.wav", 164.82, 0.26),
    ("sfx_pop.wav",    167.15, 0.22),
    ("sfx_pop.wav",    169.30, 0.22),
    ("sfx_pop.wav",    171.80, 0.22),
    ("sfx_pop.wav",    175.40, 0.24),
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
print(f"DONE P16V3 MASTER: {out_mp3} ({TOTAL_DUR}s)")
