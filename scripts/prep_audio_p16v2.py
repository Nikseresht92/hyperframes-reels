import os, subprocess, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
TOOL_GEN = "/working_dir/c_1ef4152708632837/user_uploaded_files/ttl=63d/tool_generated"
OUT = os.path.join(BASE, "intermediate/audio_p16v2")
os.makedirs(OUT, exist_ok=True)

CLIPS = [
    ("01_hook", "p16v2_01_hook.wav"),
    ("02_recall", "p16v2_02_recall.wav"),
    ("03_machine", "p16v2_03_machine.wav"),
    ("04_you_trap", "p16v2_04_you_trap.wav"),
    ("05_names", "p16v2_05_names.wav"),
    ("06_quiz_q", "p16v2_06_quiz_q.wav"),
    ("07_quiz_a_outro", "p16v2_07_quiz_a_outro.wav"),
]

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)

def get_dur(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path])
    return float(r.stdout.strip())

def detect_silences(path, noise="-32dB", d="0.14"):
    r = subprocess.run(
        ["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"],
        capture_output=True, text=True
    )
    events = []
    cur_start = None
    for line in r.stderr.splitlines():
        if "silence_start:" in line:
            cur_start = float(line.split("silence_start:")[1].strip().split()[0])
        elif "silence_end:" in line:
            parts = line.split("silence_end:")[1].strip().split()
            end_t = float(parts[0])
            events.append((cur_start if cur_start is not None else 0.0, end_t))
            cur_start = None
    return events

meta = {}
cursor = 0.0
GAP = 0.18
QUIZ_PAUSE = 2.00

for key, fname in CLIPS:
    src = os.path.join(TOOL_GEN, fname)
    dst = os.path.join(OUT, f"{key}_proc.wav")
    af = (
        "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-50dB,"
        "atempo=1.36,"
        "loudnorm=I=-16:TP=-1.5:LRA=11,"
        "aresample=44100"
    )
    run(["ffmpeg", "-y", "-i", src, "-af", af, "-ac", "1", "-ar", "44100", dst])
    dur = get_dur(dst)
    silences = detect_silences(dst)
    start_t = round(cursor, 3)
    end_t = round(cursor + dur, 3)
    meta[key] = {
        "file": dst,
        "dur": round(dur, 3),
        "start": start_t,
        "end": end_t,
        "silences_local": [(round(a, 3), round(b, 3)) for a, b in silences],
        "silences_global": [(round(start_t + a, 3), round(start_t + b, 3)) for a, b in silences],
    }
    if key == "06_quiz_q":
        cursor += dur + QUIZ_PAUSE
    elif key == "07_quiz_a_outro":
        cursor += dur + 0.85
    else:
        cursor += dur + GAP

meta["total_dur"] = round(cursor, 2)
with open(os.path.join(OUT, "timing.json"), "w") as f:
    json.dump(meta, f, indent=2)

print(f"P16V2 TOTAL_DUR = {meta['total_dur']}s")
for key, _ in CLIPS:
    m = meta[key]
    print(f"\n=== {key}: {m['start']:.2f}s -> {m['end']:.2f}s (dur {m['dur']:.2f}s) ===")
    for i, (gs, ge) in enumerate(m["silences_global"]):
        ls, le = m["silences_local"][i]
        print(f"  p{i+1}: local {ls:.2f}->{le:.2f} | global {gs:.2f}->{ge:.2f} (gap {le-ls:.2f}s)")
