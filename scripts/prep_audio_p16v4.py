import os, json, subprocess

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
TG = "/working_dir/c_1ef4152708632837/user_uploaded_files/ttl=63d/tool_generated"
OUT = os.path.join(BASE, "intermediate/audio_p16v4")
os.makedirs(OUT, exist_ok=True)

sources = [
    ("01_hook",         os.path.join(TG, "p16v3_01_hook.wav")),
    ("02_recall",       os.path.join(TG, "p16v2_02_recall.wav")),
    ("03_machine",      os.path.join(TG, "p16v2_03_machine.wav")),
    ("04_you_trap",     os.path.join(TG, "p16v3_04_you_trap.wav")),
    ("05_names",        os.path.join(TG, "p16v3_05_names.wav")),
    ("06_quiz_q",       os.path.join(TG, "p16v2_06_quiz_q.wav")),
    ("07_quiz_a_outro", os.path.join(TG, "p16v2_07_quiz_a_outro.wav")),
]

GAP = 0.20
QUIZ_PAUSE = 2.00
OUTRO_BREATH = 0.85

timing = {}
cur = 0.0

for key, src in sources:
    proc = os.path.join(OUT, f"{key}_proc.wav")
    subprocess.run([
        "ffmpeg", "-y", "-i", src,
        "-af", "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-50dB,atempo=1.38,loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "44100", "-ac", "1", proc
    ], check=True, capture_output=True)
    res = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", proc
    ], check=True, capture_output=True, text=True)
    dur = float(res.stdout.strip())
    timing[key] = {
        "file": proc,
        "start": round(cur, 2),
        "dur": round(dur, 2),
        "end": round(cur + dur, 2),
    }
    print(f"{key:18s} start={cur:6.2f}s  dur={dur:5.2f}s  end={cur+dur:6.2f}s")
    if key == "06_quiz_q":
        cur += dur + QUIZ_PAUSE
    elif key == "07_quiz_a_outro":
        cur += dur + OUTRO_BREATH
    else:
        cur += dur + GAP

timing["total_dur"] = round(cur, 2)
with open(os.path.join(OUT, "timing.json"), "w") as f:
    json.dump(timing, f, indent=2)
print(f"TOTAL_DUR = {timing['total_dur']:.2f}s (must be <= 179.0s)")
