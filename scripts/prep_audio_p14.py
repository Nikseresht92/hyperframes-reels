import os, json, math, wave, struct, subprocess, re

BASE = "/working_dir/c_1ef4152708632837"
RAW_DIR = f"{BASE}/user_uploaded_files/ttl=63d/tool_generated"
OUT_DIR = f"{BASE}/artifacts/file_generation/ttl=63d/intermediate/audio_p14"
os.makedirs(OUT_DIR, exist_ok=True)

CLIPS = [
    ("01_hook", "p14_v3_01_hook.wav", 0.28),
    ("02_rule", "p14_v3_02_rule.wav", 0.30),
    ("03_short", "p14_v2_03_short.wav", 0.32),
    ("04_traps", "p14_v2_04_traps.wav", 0.32),
    ("05_examples", "p14_v3_05_examples.wav", 0.32),
    ("06_quiz_q", "p14_v3_06_quiz_q.wav", 2.00),
    ("07_quiz_a", "p14_v3_07_quiz_a_outro.wav", 0.85),
]

TEMPO = 1.20
SR = 44100

def ffprobe_dur(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ]).decode().strip())

proc_files = []
timeline = {}
cur = 0.12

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
    timeline[key] = {"start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3), "pause_after": pause_after}
    proc_files.append((key, dst, cur, dur))
    cur += dur + pause_after

total_dur = round(cur, 3)
print(f"Total timeline duration: {total_dur:.3f}s")
for k, v in timeline.items():
    print(f"  {k:14s}: {v['start']:7.3f} -> {v['end']:7.3f} (dur {v['dur']:6.3f}s)")

def write_wav(path, samples):
    with wave.open(path, "w") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(struct.pack("<" + "h" * len(samples), *[max(-32767, min(32767, int(s * 32767))) for s in samples]))

pop_n = int(SR * 0.08)
write_wav(f"{OUT_DIR}/sfx_pop.wav", [math.sin(2 * math.pi * (440 + 260 * (1 - i / pop_n)) * (i / SR)) * math.exp(-i / (SR * 0.018)) * 0.14 for i in range(pop_n)])
tick_n = int(SR * 0.06)
write_wav(f"{OUT_DIR}/sfx_tick.wav", [math.sin(2 * math.pi * 880 * (i / SR)) * math.exp(-i / (SR * 0.012)) * 0.16 for i in range(tick_n)])
chime_n = int(SR * 0.45)
write_wav(f"{OUT_DIR}/sfx_chime.wav", [
    (0.5 * math.sin(2 * math.pi * 523.25 * (i / SR)) + 0.35 * math.sin(2 * math.pi * 659.25 * (i / SR)) + 0.25 * math.sin(2 * math.pi * 783.99 * (i / SR))) * math.exp(-i / (SR * 0.14)) * 0.16
    for i in range(chime_n)
])
# Tactile Micro-SFX (~-18dB under voice) for kinetic word physics
thud_n = int(SR * 0.14)
write_wav(f"{OUT_DIR}/sfx_thud.wav", [
    math.sin(2 * math.pi * (155 - 85 * (i / thud_n)) * (i / SR)) * math.exp(-i / (SR * 0.032)) * 0.13
    for i in range(thud_n)
])
opop_n = int(SR * 0.09)
write_wav(f"{OUT_DIR}/sfx_opop.wav", [
    math.sin(2 * math.pi * (520 + 480 * (i / opop_n)) * (i / SR)) * math.exp(-i / (SR * 0.022)) * 0.11
    for i in range(opop_n)
])
repel_n = int(SR * 0.18)
write_wav(f"{OUT_DIR}/sfx_repel.wav", [
    (0.65 * math.sin(2 * math.pi * (240 + 130 * math.sin(2 * math.pi * 16 * (i / SR))) * (i / SR)) + 0.35 * math.sin(2 * math.pi * 180 * (i / SR))) * math.exp(-i / (SR * 0.055)) * 0.11
    for i in range(repel_n)
])
whoosh_n = int(SR * 0.20)
import random
random.seed(42)
write_wav(f"{OUT_DIR}/sfx_whoosh.wav", [
    (random.uniform(-1, 1) * 0.45 + 0.55 * math.sin(2 * math.pi * (380 - 240 * (i / whoosh_n)) * (i / SR))) * math.sin(math.pi * (i / whoosh_n)) * 0.09
    for i in range(whoosh_n)
])

# Optional micro-SFX event timestamps (populated during final audio re-sync)
MICRO_SFX_EVENTS = [
    ("sfx_thud",   14.55),  # Scene 1: not chip lands
    ("sfx_thud",   36.35),  # Scene 2: hero 'not' drop impact + shockwave
    ("sfx_opop",   52.18),  # Scene 3: isn't letter 'o' ejection
    ("sfx_opop",   55.93),  # Scene 3: aren't letter 'o' ejection
    ("sfx_repel",  59.37),  # Scene 3: am + not magnetic repulsion
    ("sfx_opop",   63.52),  # Scene 3: I + am letter 'a' ejection
    ("sfx_whoosh", 72.78),  # Scene 4: Act 1 doesn't yeet
    ("sfx_thud",   73.51),  # Scene 4: Act 1 isn't lands
    ("sfx_thud",   78.73),  # Scene 4: Act 2 is props up not
    ("sfx_opop",   83.63),  # Scene 4: Act 3 +ing snaps onto play
]


inputs = ["-f", "lavfi", "-t", f"{total_dur:.3f}", "-i", f"anullsrc=r={SR}:cl=mono"]
filter_parts = []
mix_labels = ["[0:a]"]
idx = 1

for key, dst, st, dur in proc_files:
    inputs += ["-i", dst]
    ms = int(round(st * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[v{idx}]")
    mix_labels.append(f"[v{idx}]")
    idx += 1

for key in ["02_rule", "03_short", "04_traps", "05_examples", "06_quiz_q"]:
    inputs += ["-i", f"{OUT_DIR}/sfx_pop.wav"]
    ms = int(round((timeline[key]["start"] - 0.10) * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
    mix_labels.append(f"[s{idx}]")
    idx += 1

quiz_pause_start = timeline["06_quiz_q"]["end"]
for dt in [0.50, 1.25]:
    inputs += ["-i", f"{OUT_DIR}/sfx_tick.wav"]
    ms = int(round((quiz_pause_start + dt) * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
    mix_labels.append(f"[s{idx}]")
    idx += 1

inputs += ["-i", f"{OUT_DIR}/sfx_chime.wav"]
ms = int(round((timeline["07_quiz_a"]["start"] - 0.04) * 1000))
filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
mix_labels.append(f"[s{idx}]")
idx += 1

for sfx_name, t_sec in MICRO_SFX_EVENTS:
    inputs += ["-i", f"{OUT_DIR}/{sfx_name}.wav"]
    ms = int(round(max(0.0, t_sec) * 1000))
    filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}[s{idx}]")
    mix_labels.append(f"[s{idx}]")
    idx += 1

BGM_PATH = f"{OUT_DIR}/bgm_edu.wav"
if os.path.exists(BGM_PATH):
    inputs += ["-stream_loop", "-1", "-i", BGM_PATH]
    fade_out_st = max(0.0, total_dur - 1.4)
    filter_parts.append(
        f"[{idx}:a]atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,volume=-22dB,"
        f"afade=t=in:st=0:d=0.6,afade=t=out:st={fade_out_st:.3f}:d=1.3[bgm]"
    )
    mix_labels.append("[bgm]")
    idx += 1

filter_complex = ";".join(filter_parts) + f";{''.join(mix_labels)}amix=inputs={len(mix_labels)}:normalize=0:duration=first,alimiter=limit=0.95[out]"
master_mp3 = f"{OUT_DIR}/master-mix.mp3"
subprocess.run(["ffmpeg", "-y"] + inputs + ["-filter_complex", filter_complex, "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", master_mp3], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

meta = {"total_dur": total_dur, "quiz_pause_start": round(quiz_pause_start, 3), "quiz_pause_end": round(timeline["07_quiz_a"]["start"], 3), "timeline": timeline}
json.dump(meta, open(f"{OUT_DIR}/p14_meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Master mix saved:", master_mp3, "dur:", ffprobe_dur(master_mp3))

# Extract exact phrase boundaries via silencedetect
for key, _, _ in CLIPS:
    st = timeline[key]["start"]
    dur = timeline[key]["dur"]
    p = subprocess.run(["ffmpeg", "-i", f"{OUT_DIR}/{key}_proc.wav", "-af", "silencedetect=noise=-32dB:d=0.22", "-f", "null", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    silences, cur_s = [], None
    for line in p.stderr.splitlines():
        m1 = re.search(r"silence_start:\s*([0-9.]+)", line)
        m2 = re.search(r"silence_end:\s*([0-9.]+)", line)
        if m1: cur_s = float(m1.group(1))
        if m2 and cur_s is not None:
            silences.append((cur_s, float(m2.group(1))))
            cur_s = None
    print(f"=== {key} ({st:.2f} -> {st+dur:.2f}) ===")
    prev = 0.0
    for s0, s1 in silences:
        if s0 - prev > 0.22:
            print(f"  speech: {st+prev:6.2f} -> {st+s0:6.2f} (len {s0-prev:4.2f}s) [gap {s1-s0:.2f}s]")
        prev = s1
    if dur - prev > 0.22:
        print(f"  speech: {st+prev:6.2f} -> {st+dur:6.2f} (len {dur-prev:4.2f}s)")
