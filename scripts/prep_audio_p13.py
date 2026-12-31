import os, json, math, wave, struct, subprocess

BASE = "/working_dir/c_1ef4152708632837"
RAW_DIR = f"{BASE}/user_uploaded_files/ttl=63d/tool_generated"
OUT_DIR = f"{BASE}/artifacts/file_generation/ttl=63d/intermediate/audio_p13"
os.makedirs(OUT_DIR, exist_ok=True)

CLIPS = [
    ("01_hook", "p13_01_hook.wav", 0.34),
    ("02_recipe", "p13_02_recipe.wav", 0.36),
    ("03_am_is_are", "p13_03_am_is_are.wav", 0.36),
    ("04_trap", "p13_04_trap.wav", 0.38),
    ("05_examples", "p13_05_examples.wav", 0.38),
    ("06_quiz_q", "p13_06_quiz_q.wav", 2.00),  # Exact 2.00s quiz pause
    ("07_quiz_a", "p13_07_quiz_a.wav", 0.85),  # Clean end pad
]

TEMPO = 1.15
SR = 44100

def ffprobe_dur(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ]).decode().strip()
    return float(out)

# 1. Process each clip: ONLY leading silence trim (-50dB), ZERO trailing chop!
proc_files = []
timeline = {}
cur = 0.14  # small clean lead-in

for key, fname, pause_after in CLIPS:
    src = f"{RAW_DIR}/{fname}"
    dst = f"{OUT_DIR}/{key}_proc.wav"
    cmd = [
        "ffmpeg", "-y", "-i", src,
        "-af", f"silenceremove=start_periods=1:start_duration=0.04:start_threshold=-50dB,atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", dst
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    dur = ffprobe_dur(dst)
    timeline[key] = {
        "start": round(cur, 3),
        "end": round(cur + dur, 3),
        "dur": round(dur, 3),
        "pause_after": pause_after,
    }
    proc_files.append((key, dst, cur, dur))
    cur += dur + pause_after

total_dur = round(cur, 3)
print(f"Total timeline duration: {total_dur:.3f}s")
for k, v in timeline.items():
    print(f"  {k:14s}: {v['start']:7.3f} -> {v['end']:7.3f} (dur {v['dur']:6.3f}s, pause {v['pause_after']:.2f}s)")

# 2. Synthesize subtle studio SFX
def write_wav(path, samples):
    with wave.open(path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        data = struct.pack("<" + "h" * len(samples), *[max(-32767, min(32767, int(s * 32767))) for s in samples])
        wf.writeframes(data)

# Soft pop for scene transitions
pop_n = int(SR * 0.08)
pop_s = [math.sin(2 * math.pi * (420 + 260 * (1 - i / pop_n)) * (i / SR)) * math.exp(-i / (SR * 0.018)) * 0.14 for i in range(pop_n)]
write_wav(f"{OUT_DIR}/sfx_pop.wav", pop_s)

# Calm quiz tick
tick_n = int(SR * 0.06)
tick_s = [math.sin(2 * math.pi * 880 * (i / SR)) * math.exp(-i / (SR * 0.012)) * 0.16 for i in range(tick_n)]
write_wav(f"{OUT_DIR}/sfx_tick.wav", tick_s)

# Warm answer chime (C5 + E5 + G5)
chime_n = int(SR * 0.45)
chime_s = [
    (0.5 * math.sin(2 * math.pi * 523.25 * (i / SR)) +
     0.35 * math.sin(2 * math.pi * 659.25 * (i / SR)) +
     0.25 * math.sin(2 * math.pi * 783.99 * (i / SR))) * math.exp(-i / (SR * 0.14)) * 0.16
    for i in range(chime_n)
]
write_wav(f"{OUT_DIR}/sfx_chime.wav", chime_s)

# 3. Mix voice + SFX into master-mix.mp3
inputs = []
filter_parts = []
idx = 0

# Base silence bed
inputs += ["-f", "lavfi", "-t", f"{total_dur:.3f}", "-i", f"anullsrc=r={SR}:cl=mono"]
idx += 1

mix_labels = ["[0:a]"]
for key, dst, st, dur in proc_files:
    inputs += ["-i", dst]
    ms = int(round(st * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[v{idx}]")
    mix_labels.append(f"[v{idx}]")
    idx += 1

# Scene pops at scenes 2, 3, 4, 5, 6
pop_times = [
    timeline["02_recipe"]["start"] - 0.12,
    timeline["03_am_is_are"]["start"] - 0.12,
    timeline["04_trap"]["start"] - 0.12,
    timeline["05_examples"]["start"] - 0.12,
    timeline["06_quiz_q"]["start"] - 0.12,
]
for pt in pop_times:
    inputs += ["-i", f"{OUT_DIR}/sfx_pop.wav"]
    ms = int(round(pt * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
    mix_labels.append(f"[s{idx}]")
    idx += 1

# Quiz ticks (2 calm ticks during 2.00s pause)
quiz_pause_start = timeline["06_quiz_q"]["end"]
for dt in [0.50, 1.25]:
    inputs += ["-i", f"{OUT_DIR}/sfx_tick.wav"]
    ms = int(round((quiz_pause_start + dt) * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
    mix_labels.append(f"[s{idx}]")
    idx += 1

# Warm chime right at answer reveal
inputs += ["-i", f"{OUT_DIR}/sfx_chime.wav"]
ms = int(round((timeline["07_quiz_a"]["start"] - 0.04) * 1000))
filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
mix_labels.append(f"[s{idx}]")
idx += 1

filter_complex = ";".join(filter_parts) + f";{''.join(mix_labels)}amix=inputs={len(mix_labels)}:normalize=0:duration=first,alimiter=limit=0.95[out]"
master_mp3 = f"{OUT_DIR}/master-mix.mp3"
subprocess.run(
    ["ffmpeg", "-y"] + inputs + ["-filter_complex", filter_complex, "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", master_mp3],
    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
)

meta = {
    "total_dur": total_dur,
    "quiz_pause_start": round(quiz_pause_start, 3),
    "quiz_pause_end": round(timeline["07_quiz_a"]["start"], 3),
    "timeline": timeline,
}
with open(f"{OUT_DIR}/p13_meta.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("Master mix saved:", master_mp3, "dur:", ffprobe_dur(master_mp3))

# 4. Extract word-level timestamps using faster-whisper (if available) or whisper
try:
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(master_mp3, language="fa", word_timestamps=True)
    words = []
    for s in segs:
        for w in (s.words or []):
            words.append({"start": round(w.start, 3), "end": round(w.end, 3), "word": w.word.strip()})
    with open(f"{OUT_DIR}/p13_words.json", "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
    print(f"Whisper extracted {len(words)} words.")
    # Print key landmark words in 05_examples and 07_quiz_a for exact scene splits
    for w in words:
        if (timeline["05_examples"]["start"] <= w["start"] <= timeline["05_examples"]["end"]) or (timeline["07_quiz_a"]["start"] <= w["start"] <= timeline["07_quiz_a"]["end"]):
            print(f"  {w['start']:6.2f}s: {w['word']}")
except Exception as e:
    print("Whisper note:", e)
