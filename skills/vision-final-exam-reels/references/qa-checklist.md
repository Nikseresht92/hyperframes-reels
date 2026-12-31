# Pre-Render Forensic QA, 7-Role Studio Audit & Render Commands

Run this checklist automatically before generating final TTS (Section 0) and before rendering any final MP4 (Sections 1–3).

## 0. Pre-TTS Script & Rubric Gate

Before calling `generate_speech`, verify:

- Target grade, exam term, row/section split, and exact point breakdown (`بارم`) match the official exam paper
- Official answer key / rubric (`راهنمای تصحیح`) nuances are accurate and cited where helpful
- Every line reads like an energetic, sharp Iranian Final-Exam Coach (zero AI-ese, zero translation-ese, zero yellow-press hype)
- Every rule tested in the closing Comment Challenge is explicitly taught during the Reel

## 1. Automated HTML, Skeleton Paper & BiDi Hygiene Check

Verify all of the following on `index.html`:

- Zero hardcoded episode numbers (`قسمت`) in visible HTML or narration
- `#paper-viewport` has `overflow: hidden` cleanly below `.top-chrome-bg` so zoomed paper never overlaps `@vision.pro.eng` or `.score-tracker`
- Live `.score-tracker` uses deterministic GSAP-animated `.sc-step` spans matching exact `بارم` totals
- Inactive exam rows render cleanly as Skeleton UI placeholders while ONLY the target row renders in full crisp detail
- Curved SVG connector arrows stay hidden (`opacity: 0`) until drawn and clear adjacent text cleanly
- Yellow highlighter sweeps left-to-right (`scaleX: 0 -> 1`) on exact clue keywords
- Colored Sticky Notes sit cleanly between `#paper-viewport` and `#sub-wrap` with zero overlap
- Zero English comic-noise words (`SNAP!`, `POP!`, `BOOM!`) next to exam text (use textless SVG sparkles/starbursts)
- Zero banned hype words (`طلایی`, `بی‌نقص`, `جادویی`), `!` capped at 2-3 moments, zero raw OS emojis inside cards, zero Persian kasre (`ِ`) in `Lalezar` headlines
- BiDi clean: Persian-English CTA pills begin with Persian (`گزینه A، B یا C؟`), `&#x200F;` before `)` after English text, `←` for RTL hints, `→` only inside strict LTR rows
- Every late-triggering `tl.fromTo(...)` sets `immediateRender: false`
- `whisper_words.json` exists and every zoom, arrow, highlighter sweep, answer fill, subtitle, and SFX hit is locked to Whisper word-level timestamps (`±0.05s`)
- Strict One-Focal-Point Progressive Spotlight Dimming (`opacity: 0.25-0.35`) dims completed sub-items and recap bars; zero distracting continuous idle bobbing

## 2. HyperFrames Snapshot & Autonomous 7-Role Studio Self-Audit

```bash
export PATH="/home/spark/.local/node22/bin:$PATH"
npx hyperframes snapshot <project_dir> --at t1,t2,t3,... --no-end --output <qa_dir>
```

Inspect `contact-sheet*.jpg` via `view_file` and run the **Autonomous 7-Role Studio Audit** before rendering:

1. **Director (کارگردان)**: `t = 0.00` opens immediately on full Skeleton Exam Paper; zoomed frames lock cleanly on active sub-questions; zoom-out showcases the completed row; zero dead air (`<= 3s`); alive equal-weight `A → B → C` scan wave on closing challenge.
2. **Set Designer (طراح صحنه)**: Zero `StaticGuard` warnings; 100% loaded fonts; clean top viewport clipping; sticky notes clear of paper and subtitles; zero overlap or clipping; legible red-struck distractors.
3. **Animator (انیماتور)**: Smooth zoom/micro-tilt choreography; deterministic `.sc-step` score progression across snapshots; sweeping highlighter (`scaleX`); crisp curved SVG arrows (`stroke-dashoffset`); anticipation/follow-through on Grammar Pop-Out.
4. **Educational Video Animator (انیماتور آموزشی)**: Zero English comic-noise words (`SNAP!`/`POP!`); visual causal links clear (clue-to-answer arrows, highlighted trigger words, Ghost/copy-arrow cues in Grammar Pop-Out); spotlight dimming on inactive sub-items.
5. **Editor (تدوین‌گر)**: Exact Whisper word-level sync (`±0.05s` from `whisper_words.json`) on every zoom, highlight, arrow, subtitle, and exam-desk SFX hit; zero awkward pauses or rushed cuts.
6. **Teacher / Final-Exam Coach (معلم و مصحح نهایی)**: 100% official answer-key (`راهنمای تصحیح`) & `بارم` accuracy; partial-credit tips accurate; distractor elimination explained.
7. **Complete Beginner Student (دانش‌آموز مبتدی)**: Clue-hunting shortcuts crystal clear in plain Persian; zero overwhelming clutter; beginner clue on closing challenge without spoiling the answer.

**Self-Fix Rule**: If ANY critical or visual-alignment issue is spotted, fix `index.html`, re-snapshot, and re-inspect via `view_file` until 10/10 (max 2 internal fix passes) before rendering MP4.

## 3. Chunked MP4 Render (Avoid 10-Minute Timeout)

Unless the user explicitly asked to review a preview before rendering, proceed automatically once Section 2 passes 10/10. Split `1:15-2:58` Reels into chunks (`~50-60s` each, **1 chunk per bash call**):

```bash
export PATH="/home/spark/.local/node22/bin:$PATH"
npx hyperframes render <project_dir> --start 0 --end 55.0 --fps 30 --quality standard --workers 2 --output chunks/c1.mp4
```

Concat and mux with `master-mix.mp3`:

```bash
printf "file 'c1.mp4'\nfile 'c2.mp4'\n" > chunks/list.txt
ffmpeg -y -f concat -safe 0 -i chunks/list.txt -i audio/master-mix.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest \
  output/<final_name>.mp4
```
