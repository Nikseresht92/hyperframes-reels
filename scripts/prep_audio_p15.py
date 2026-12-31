import os, subprocess, json, math, wave, struct

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
TOOL_GEN = "/working_dir/c_1ef4152708632837/user_uploaded_files/ttl=63d/tool_generated"
OUT = os.path.join(BASE, "intermediate/audio_p15")
os.makedirs(OUT, exist_ok=True)

CLIPS = [
    ("01_hook", "p15_01_hook.wav"),
    ("02_rule", "p15_02_rule.wav"),
    ("03_groups", "p15_03_groups.wav"),
    ("04_traps", "p15_04_traps.wav"),
    ("05_examples", "p15_05_examples.wav"),
    ("06_quiz_q", "p15_06_quiz_q_v2.wav"),
    ("07_quiz_a_outro", "p15_07_quiz_a_outro.wav"),
]

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)

def get_dur(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path])
    return float(r.stdout.strip())

def detect_silences(path, noise="-32dB", d="0.16"):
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

# 1. Process voice clips
meta = {}
cursor = 0.0
GAP = 0.25
QUIZ_PAUSE = 2.00

for key, fname in CLIPS:
    src = os.path.join(TOOL_GEN, fname)
    dst = os.path.join(OUT, f"{key}_proc.wav")
    # Leading-only silence trim + atempo 1.20 + loudnorm + 44.1kHz mono
    af = (
        "silenceremove=start_periods=1:start_duration=0.05:start_threshold=-50dB,"
        "atempo=1.20,"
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

total_dur = round(cursor, 2)
meta["total_dur"] = total_dur

# 2. Synthesize clean studio SFX (44.1kHz mono 16-bit PCM)
SR = 44100
def write_wav(path, samples):
    with wave.open(path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        raw = bytearray()
        for s in samples:
            v = max(-1.0, min(1.0, s))
            raw.extend(struct.pack("<h", int(v * 32767)))
        wf.writeframes(raw)

# sfx_pop: crisp bright pop
def make_pop():
    n = int(SR * 0.12)
    out = []
    for i in range(n):
        t = i / SR
        f = 520 + 680 * math.exp(-t * 40)
        env = math.exp(-t * 32) * (1 - math.exp(-t * 400))
        out.append(0.45 * env * math.sin(2 * math.pi * f * t))
    return out

# sfx_opop: warm upward bubble pop for options/pills
def make_opop():
    n = int(SR * 0.14)
    out = []
    for i in range(n):
        t = i / SR
        f = 380 + 520 * (t / 0.14)
        env = math.exp(-t * 24) * (1 - math.exp(-t * 350))
        out.append(0.40 * env * math.sin(2 * math.pi * f * t))
    return out

# sfx_tick: crisp clock tick for quiz countdown
def make_tick():
    n = int(SR * 0.09)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 55)
        sig = math.sin(2 * math.pi * 1200 * t) + 0.5 * math.sin(2 * math.pi * 2400 * t)
        out.append(0.42 * env * sig)
    return out

# sfx_chime: warm major-chord sparkle chime for correct answer / hero reveal
def make_chime():
    n = int(SR * 0.65)
    freqs = [523.25, 659.25, 783.99, 1046.50]
    out = []
    for i in range(n):
        t = i / SR
        val = 0.0
        for idx, f in enumerate(freqs):
            dt = max(0.0, t - idx * 0.045)
            if dt > 0:
                env = math.exp(-dt * 5.5) * (1 - math.exp(-dt * 250))
                val += 0.22 * env * math.sin(2 * math.pi * f * dt)
        out.append(val)
    return out

# sfx_thud: punchy low kinetic impact for swap landing / camera punch
def make_thud():
    n = int(SR * 0.18)
    out = []
    for i in range(n):
        t = i / SR
        f = 165 * math.exp(-t * 16) + 55
        env = math.exp(-t * 22) * (1 - math.exp(-t * 350))
        out.append(0.55 * env * math.sin(2 * math.pi * f * t))
    return out

# sfx_whoosh: soft air whoosh for scene transitions & curved arc sweep
def make_whoosh():
    import random
    random.seed(42)
    n = int(SR * 0.26)
    out = []
    lp = 0.0
    for i in range(n):
        t = i / SR
        x = random.uniform(-1, 1)
        alpha = 0.04 + 0.16 * math.sin(math.pi * (t / 0.26))
        lp = lp + alpha * (x - lp)
        env = math.sin(math.pi * (t / 0.26)) ** 1.6
        out.append(0.32 * env * lp)
    return out

# sfx_buzz: soft low-frequency error buzz (educational, never harsh) for traps & wrong option
def make_buzz():
    n = int(SR * 0.24)
    out = []
    for i in range(n):
        t = i / SR
        # Two gentle descending muted tones (185Hz -> 145Hz) with soft harmonics
        f = 185.0 - 40.0 * (t / 0.24)
        env = math.sin(math.pi * (t / 0.24)) ** 0.7 * math.exp(-t * 5.0)
        sig = (
            0.55 * math.sin(2 * math.pi * f * t)
            + 0.25 * math.sin(2 * math.pi * (f * 1.5) * t)
            + 0.12 * math.sin(2 * math.pi * (f * 2.0) * t)
        )
        out.append(0.38 * env * sig)
    return out

sfx_files = {
    "pop": make_pop(),
    "opop": make_opop(),
    "tick": make_tick(),
    "chime": make_chime(),
    "thud": make_thud(),
    "whoosh": make_whoosh(),
    "buzz": make_buzz(),
}
for name, samps in sfx_files.items():
    write_wav(os.path.join(OUT, f"sfx_{name}.wav"), samps)

with open(os.path.join(OUT, "timing.json"), "w") as f:
    json.dump(meta, f, indent=2)

print(f"TOTAL_DUR = {total_dur}s")
for key, _ in CLIPS:
    m = meta[key]
    print(f"\n=== {key}: {m['start']:.2f}s -> {m['end']:.2f}s (dur {m['dur']:.2f}s) ===")
    for i, (gs, ge) in enumerate(m["silences_global"]):
        ls, le = m["silences_local"][i]
        print(f"  pause {i+1}: local {ls:.2f}->{le:.2f} | global {gs:.2f}->{ge:.2f} (gap {le-ls:.2f}s)")
