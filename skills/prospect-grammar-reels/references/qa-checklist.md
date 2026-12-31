# Pre-Render Forensic QA, 7-Role Studio Audit & Render Commands

Run this checklist automatically before generating TTS (Section 0) and before rendering any final MP4 (Sections 1–4).

## 0. Pre-TTS Script & Pedagogy Gate

Before calling `generate_speech`, verify:

- Every line reads like natural colloquial Iranian-teacher Persian (zero translation-ese, zero stiff calques, zero comprehension-hurting compression)
- Every rule or exam trap tested in the final comment challenge is explicitly taught during a lesson scene (never deferred to practice/comments)
- Zero hidden stress/syllable edge-case traps in beginner examples (e.g., avoid 2-syllable `visit` for basic CVC doubling)
- Ending merges practice + comment into: Cheat Sheet -> 3-Option Comment Challenge (`A / B / C`, zero spoiler, plus a beginner-friendly clue)

## 1. Automated HTML & Pedagogical Hygiene Check

Verify all of the following on the generated `index.html`:

- Zero hardcoded episode numbers (`قسمت`) in visible HTML or narration
- Zero banned hype words (`طلایی`, `بی‌نقص`, `جادویی`, `نداره`)
- Zero English comic-noise words (`SNAP!`, `POP!`, `BOOM!`) next to lesson vocabulary (use textless starburst SVGs + `×۲`)
- Exclamation marks (`!`) capped at 2 to 3 genuine emphasis moments
- Zero raw OS emojis inside cards (use inline SVG icons with `#111111` stroke)
- Zero Persian kasre (`ِ`) inside `.headline` (`Lalezar`) elements
- RTL Persian hint pills use `←`; strict LTR formula/mapping rows use `→`
- Every English token inside Persian parentheses has `&#x200F;` before `)`
- Every late-triggering `tl.fromTo(...)` (stamps, callouts, bursts) sets `immediateRender: false`
- `whisper_words.json` exists and every animation cue, subtitle, and SFX timestamp is locked to Whisper word-level timestamps (`±0.05s`)
- Zero continuous idle sticker bobbing during active lesson scenes; Progressive Spotlight Dimming (`opacity: 0.30-0.36`) dims completed prior cards/examples/traps
- **Pedagogical Guardrails**:
  - Zero red `.pen-strike` or «خط بزن» on grammatically valid words (red strike is strictly for grammatical errors)
  - Zero split contractions across separate boxes (`[I'm] [not.]`, never `[I] ['m not.]`)
  - Full negative forms acknowledged alongside contractions
  - `فعل کمکی (am/is/are)` distinguished from `فعلِ ing دار`, `مفرد` included for `it`, and `با you` specified for `you -> I / we`

## 2. HyperFrames Snapshot & Autonomous 7-Role Studio Self-Audit

Always prepend Node 22 before running HyperFrames:

```bash
export PATH="/home/spark/.local/node22/bin:$PATH"
npx hyperframes snapshot <project_dir> --at t1,t2,t3,... --no-end --output <qa_dir>
```

Inspect `contact-sheet*.jpg` via `view_file` and run the **Autonomous 7-Role Studio Audit** before rendering:

1. **Director (کارگردان)**: Solo focal cards centered before gliding up for secondary examples; `t = 0.00` Studio Poster Hook clean; zero dead air (`<= 3s`); varied transitions; alive equal-weight `A → B → C` scan wave on closing challenge.
2. **Set Designer (طراح صحنه)**: Zero `StaticGuard` warnings; 100% loaded fonts; zero overlap or clipping; high-contrast error pills (text 100% legible under red slash); clean safe zones (`#sub-wrap` at `bottom: 285px`); zero reused stickers.
3. **Animator (انیماتور)**: Real kinetic motion on secondary examples too; anticipation squash/wiggle before deletion; magnetic squash-and-stretch on joins; wave follow-through; clean mid-arc clearance.
4. **Educational Video Animator (انیماتور آموزشی)**: Zero English comic-noise words (`SNAP!`/`POP!`); clear visual causal cues (Ghost-letter markers, curved copy-arrows, grouping brackets, micro-tags, locked gold shield-boxes/padlocks); spotlight dimming on previous trap/formula items.
5. **Editor (تدوین‌گر)**: Exact Whisper word-level sync (`±0.05s` from `whisper_words.json`) on every subtitle, animation cue, and SFX hit; zero premature spoilers or lingering elements.
6. **Teacher (معلم)**: 100% Prospect 3 accuracy; every tested trap taught; zero false absolutes.
7. **Complete Beginner Student (دانش‌آموز مبتدی)**: Plain Persian labels paired with acronyms; zero overwhelming clutter; clear beginner clue on closing challenge without spoiling the answer.

**Self-Fix Rule**: If ANY critical or visual-alignment issue is spotted, fix `index.html`, re-snapshot, and re-inspect via `view_file` until 10/10 (max 2 internal fix passes) before rendering MP4.

## 3. Chunked MP4 Render (Avoid 10-Minute Timeout)

Unless the user explicitly asked to review a preview before rendering, proceed automatically once Section 2 passes 10/10. Split full Reels into chunks (`~50-60s` each: 2 chunks for Explore Mode, 3 chunks for Classroom Mode) and run **1 chunk per bash call**:

```bash
export PATH="/home/spark/.local/node22/bin:$PATH"
npx hyperframes render <project_dir> --start 0 --end 60.0 --fps 30 --quality standard --workers 2 --output chunks/c1.mp4
```

Repeat for remaining chunks, then concat and mux with `master-mix.mp3`:

```bash
printf "file 'c1.mp4'\nfile 'c2.mp4'\nfile 'c3.mp4'\n" > chunks/list.txt
ffmpeg -y -f concat -safe 0 -i chunks/list.txt -i audio/master-mix.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest \
  output/<final_name>.mp4
```
