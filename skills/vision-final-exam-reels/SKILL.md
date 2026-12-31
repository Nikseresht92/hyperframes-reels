---
name: vision-final-exam-reels
description: Produce complete 9:16 Instagram Reels (1080x1920, 30fps) and matching grade-coded Explore Covers for @vision.pro.eng that solve real Iranian High School Final Exam (امتحان نهایی) English papers section by section (Vocabulary, Grammar, Reading, Cloze, Writing) for Grades 10 (Vision 1), 11 (Vision 2), and 12 (Vision 3) using a Skeleton Full Exam Paper simulation with cinematic camera zoom, curved SVG arrows, sweeping highlighter, Grammar Pop-Out flexibility, rubric-driven Final-Exam Coach pedagogy, HyperFrames, GSAP, Persian TTS (Zephyr), pure instrumental BGM, and studio SFX, with an autonomous 7-role studio QA and self-correction loop before final render. Use whenever the user asks to create, plan, script, revise, audit, or render a Grade 10, 11, or 12 Vision English Final Exam Reel (ریلز امتحان نهایی زبان دهم، یازدهم، دوازدهم / ویژن ۱، ۲، ۳) or matching Final Exam Reels cover.
---
# Vision Final Exam Reels

Build studio-grade, evergreen 9:16 Instagram Reels (`1080x1920`, `30fps`) and matching grade-coded Explore Covers for `@vision.pro.eng` that solve real Iranian High School Final Exam English papers (Grades 10, 11, and 12 - Vision 1, 2, 3) **section by section** using a **Skeleton Full Exam Paper + Cinematic Camera Zoom** simulation in HTML/CSS from `t = 0.00`, HyperFrames, GSAP, Persian TTS (`Zephyr`), pure instrumental BGM, studio SFX, and an **autonomous 7-role studio QA & self-correction loop** before final render.

## When to Use

- Creating a new Grade 10 (Vision 1), Grade 11 (Vision 2), or Grade 12 (Vision 3) Final Exam Reel solving a specific exam row/section (Vocabulary, Grammar, Reading, Cloze, or Writing)
- Designing a matching grade-coded Final Exam Explore Cover (`1080x1920`)
- Revising scripts, Skeleton Exam Paper camera choreography, kinetic grammar/vocabulary animations, subtitles, audio sync, or pedagogy on an existing Final Exam Reel
- Auditing a Final Exam Reel draft before rendering MP4

## Core Format: Skeleton Full Exam Paper + Cinematic Camera Zoom

Never display blurry raw PDF scans. Simulate the **authentic full Iranian Final Exam page layout** (official header box, `ردیف | سوالات | نمره` table) in crisp HTML/CSS from `t = 0.00`:

- **Skeleton Context + Active Row Spotlight**: Render all other rows on the page as clean, muted **Skeleton UI placeholders** (grey bars and dimmed row numbers/scores) while ONLY the target row/section renders in full razor-sharp clarity with a grade-colored border. When moving to the next row in a future Reel, the previous row becomes skeleton and the new row lights up.
- **Clipped Camera Viewport (`#paper-viewport`)**: Wrap `#camera-rig` inside `#paper-viewport` (`top: 158px; bottom: 385px; overflow: hidden;`) so zoomed paper never bleeds behind the top watermark (`@vision.pro.eng`) or score tracker.
- **Camera Choreography**:
  - `t = 0.00` Establishing Hook: Open immediately on the full Skeleton Exam Paper (`scale: 0.96`) so viewers instantly recognize a real Final Exam sheet.
  - Active Solving (`scale: 1.32-1.35`): Smoothly zoom into the active row so side `ردیف / نمره` columns exit the crop and English questions fill the phone width cleanly. Dim non-active sub-items inside the row (`opacity: 0.22-0.30`).
  - Dramatic Zoom-Out: Pull back (`scale: 0.96`) after solving the last sub-question to showcase the fully completed row with blue-ink answers, yellow highlights, red strikes on distractors, and a green `کامل ✓` stamp.
- **Grammar Pop-Out Flexibility**: For transformational or reordering grammar rows (Passive, Conditionals, Relative Clauses, Sentence Rearrangement), zoom into the question on the Skeleton Exam Paper first, then **Pop-Out** that single sentence onto a dark/colored studio overlay using locked-color word tokens, curved swap/copy arrows, anticipation/follow-through, and Ghost-word cues, and finally dock the finished blue-ink answer back onto the exam sheet.
- **One Section/Row per Reel (`1:15-2:30`, strictly `<= 2:59`)**: Split oversized sections (such as long Reading passages) into 1 Reel per passage/row so pacing stays fast and mobile-readable.
- **Deterministic Live Score Tracker (`.score-tracker`)**: Use stacked `.sc-step` spans animated via GSAP `opacity` (`duration: 0.01`) so every scrubbed frame and snapshot shows the exact score (`۰ → ۰.۵ → ۱ → ...`) matching the official `بارم`, with a scale pop + textless SVG sparkle burst on each increment and green turn on full score.
- **Grade Color System**:
  - Grade 10 (`دهم - Vision 1`): Cobalt Blue (`#2563EB` / `#1E3A8A`)
  - Grade 11 (`یازدهم - Vision 2`): Royal Purple (`#7E22CE` / `#3B0764`)
  - Grade 12 (`دوازدهم - Vision 3`): Crimson-Gold (`#BE123C` / `#FACC15` / `#1E1B4B`)
- **Evergreen Labeling**: Never hardcode episode numbers (`قسمت ۴`) inside video chrome, paper headers, covers, or narration. Identify by Grade, Exam Term, and Row/Section (`دوازدهم • نهایی تیر ۱۴۰۵ • ردیف ۴`).

## Anti-Monotony & Educational Animator Toolkit

Prevent white-paper fatigue while keeping cognitive load focused strictly on exam clues:

1. **Curved SVG Connector Arrows (`stroke-dashoffset`)**: Draw bright curved arrows (`markerUnits="userSpaceOnUse"`, `opacity: 0` until drawn) connecting active pictures, trigger words, or transformed tokens directly to their matching answers on the paper.
2. **Sweeping Yellow Highlighter (`.hl-bg`)**: Animate keyword highlights left-to-right (`transform-origin: left center; scaleX: 0 -> 1`) like a real marker rather than static colored spans.
3. **Zero English Comic-Noise Words**: Never put English comic words (`SNAP!`, `POP!`, `BOOM!`) next to exam sentences; use pure textless SVG starbursts/sparkles and crisp numeric score badges (`+۰.۵`).
4. **Dynamic Camera Micro-Tilt & Impacts**: Add subtle energetic camera tilts (`±0.6deg` to `±1.0deg`) when shifting between sub-questions, a brief **micro-shake** when red-striking a distractor/trap, and a **score sparkle burst** on each earned point.
5. **Colored Tilted Sticky Notes (`.sticky-note`)**: Pop concise vocab/root/trap notes (`yellow`, `blue`, `purple`, `red`) cleanly between the paper viewport and subtitles to break white monotony without covering the active question.
6. **Color-Pop Closing Comment Challenge**: Transition off the zoomed-out completed exam sheet onto a vibrant studio-colored closing scene (e.g., Emerald Green) holding the compact solved recap bar (`13. d | 14. e | ...`) + a 3-option (`A / B / C`) Comment Challenge card with an alive equal-weight `A → B → C` scan pulse, a beginner clue, and zero answer spoiler.

## Production Workflow

### Step 0: Autonomous Execution vs. Explicit Pause

By default, once the target exam paper/row is provided, execute the full production pipeline **autonomously end-to-end** (Script & Rubric Verification -> TTS/Audio Mix -> Watermark-Free Illustrations if needed -> HTML -> Autonomous 7-Role Studio QA & Self-Fix -> Grade-Coded Cover -> Chunked Final MP4 Render -> Caption & Pinned Comment) so the user receives a ready-to-publish deliverable without multi-turn back-and-forth. Only pause before TTS or before MP4 rendering if the user explicitly asks to review the script or preview first (e.g., «فعلاً رندر نگیر / اول پیش‌نمایش بده»).

### Step 1: Final-Exam Coach Pedagogy and Script Design

Adopt the persona of a sharp, energetic, supportive **Iranian High-School Final-Exam Coach** (not a dry word-for-word translator, and not clickbait hype):

- **Clue-Hunting Over Full Translation**: Teach students how to spot the exact trigger word, prefix/root (`mono` vs `bi`), collocation, or tense marker in seconds, while always giving the real 1-sentence reason so they succeed on exam day.
- **Official Rubric Awareness (`راهنمای تصحیح`)**: Whenever the user provides the official answer key/rubric, cite exact partial-credit or grading nuances (e.g., `۰.۲۵` for `been`, exact word-order requirements, full-sentence requirements in Writing).
- **Always Eliminate the Trap/Distractor**: Briefly explain why the extra sentence or tempting wrong option is struck in red.
- **Teach Every Rule Before Testing It**: Every rule tested in the closing Comment Challenge must be explicitly taught during the Reel.
- **Natural Colloquial Iranian-Teacher Persian (Pre-TTS Gate)**: Zero AI-ese, zero translation-ese, zero banned hype cliches (`طلایی`, `بی‌نقص`, `جادویی`), zero robotic `اولی / دومی / سومی`, cap `!` to 2-3 moments. Never narrate the animation mechanics.
- **Formula & Typography Guardrails**: Wrap English formulas/tokens in `direction: ltr; unicode-bidi: isolate;` with natural Persian labels in LTR order. Reserve red `.pen-strike` strictly for grammatical errors or eliminated wrong distractors. Never split contractions across separate boxes.

### Step 2: Visual Identity, Illustrations, and BiDi Hygiene

Read `references/exam-paper-identity.css` before writing any Reel HTML.

- **Watermark-Free Exam Illustrations**: Whenever the official exam PDF contains pictures covered by Ministry watermarks, generate crisp, matching 2D flat cel-shaded editorial illustrations (4:3, zero text inside art, resized to max `720px` wide) and overlay any required Persian labels (e.g., `فرهنگ فارسی`) cleanly via HTML typography.
- **Locked Word-Token Color System (Grammar Pop-Out Mode)**: Subject `#111827` (white), Aux/Modal/Be `#38BDF8` (dark), Neg/Wh/Connector `#7C3AED` (white), Main Verb/Morph `#FACC15` (dark, `.morph-hi` pill), Object `#F1F5F9` (dark), Error/Trap `#EF4444` (white), Correct/Score `#16A34A` (white).
- **Safe Zones (`1080x1920`)**: Top progress bar (`12px`), top chrome band (`height: 156px` holding `@vision.pro.eng` watermark at `top: 30px` and pills at `top: 82px`), clipped `#paper-viewport` (`top: 158px; bottom: 385px`), bottom bar (`bottom: 246px`), live subtitles (`#sub-wrap` at `bottom: 285px`, `37-39px`, 1 `.fa-hi` gold keyword per beat).
- **Typography & BiDi**: `Lalezar` for headlines/covers (zero Persian kasre `ِ`), `Vazirmatn` (`.woff2`) for Persian UI/subtitles, `Andika` (`.ttf`) for English text/tokens/answers. Always start Persian-English CTA pills with Persian (e.g., `گزینه A، B یا C؟`) and wrap inline English tokens in `.ltr` / `.en-inline`. Insert `&#x200F;` before closing `)` after English text inside Persian parentheses. Use `←` for RTL hints and `→` only inside strict LTR rows.
- **Icons**: Use crisp inline SVG vector icons with `#111111` strokes instead of raw OS emojis inside cards.

### Step 3: Audio, Pure Instrumental BGM, and Exam-Desk SFX

- Generate Persian narration per scene with `text_to_speech:generate_speech` using voice `Zephyr`, `language_code: "fa-IR"`. Separate phonetic TTS text (`پی‌سی`, `اِی، بی، سی`) from clean display subtitles (`PC`, `A, B, C`).
- Process each clip with `ffmpeg`: leading-only `silenceremove` (`-50dB`, never trailing), `atempo=1.22` to `1.40` (total strictly `<= 179.0s`), `loudnorm=I=-16:TP=-1.5:LRA=11`, 44100 Hz mono.
- **Mandatory Whisper Word-Level Alignment (`±0.05s`)**: Never rely on `silencedetect` alone or hand-guessed intra-clip offsets. Run local Whisper (`whisper.load_model("/home/spark/.cache/whisper/tiny.pt")`, slicing any clip `> 20s` at `silencedetect` boundaries to prevent hallucination) on all processed clips to generate `whisper_words.json`. Lock **every** camera zoom, curved SVG arrow, highlighter sweep, blue-ink fill, sticky note, score tick, subtitle, and Exam-Desk SFX hit to exact word timestamps (`±0.05s`). Always re-run Whisper and re-sync after regenerating any clip.
- Add `0.20s` breathing gaps between scenes and `0.85s` trailing breath at the end.
- Mix strictly 100% pure instrumental BGM (zero vocals, singing, lyrics, humming, choir, or vocal chops) ducked to `volume=0.14` (`~-22dB`) with smooth fade-in (`0.6s`) and fade-out (`1.8s`).
- Layer Exam-Desk Foley & studio SFX: soft marker sweep on highlights, short pen-write on blue-ink answers, `whoosh` on camera zooms and curved arrows, `pop` on sticky notes, `thud + chime` on score increments, and soft non-harsh `buzz` on eliminated distractors/traps.

### Step 4: Grade-Coded Final Exam Explore Cover

Read `references/cover-template.html` and build a matching `1080x1920` grade-coded Explore Cover with eyebrow pill (`پایه دوازدهم • نهایی تیر ۱۴۰۵ • ردیف ۴`), two-line `Lalezar` headline (zero kasre `ِ`), score/hook badge, tilted mini vector exam-sheet preview, and `@vision.pro.eng` footer inside the 3:4 grid safe zone.

### Step 5: Mandatory Autonomous 7-Role Studio QA & Chunked Render

Follow `references/qa-checklist.md` before rendering MP4. **Never skip the internal self-audit loop.**

1. Prepend Node 22 (`export PATH="/home/spark/.local/node22/bin:$PATH"`) before any `npx hyperframes` command.
2. Verify zero `StaticGuard` warnings, 100% loaded fonts, and automated HTML/BiDi hygiene pass.
3. Snapshot key frames (`t = 0` full skeleton paper, zoomed active questions with curved arrows + sweeping highlights + sticky notes, Grammar Pop-Out if used, red-struck distractor, zoom-out completed row, color-pop comment challenge) via `npx hyperframes snapshot <dir> --at t1,t2,... --no-end --output <qa_dir>` and inspect contact sheets via `view_file`.
4. **Autonomous 7-Role Studio Self-Audit & Fix Loop (Internal — Do Not Wait for User Prompting)**:
   Audit the snapshot contact sheet and timeline critically from all 7 perspectives in order:
   - **Director**: Immediate `t = 0.00` full-paper hook, clean zoom focus on active sub-question, dramatic zoom-out payoff, zero dead air (`<= 3s`), alive closing scan wave.
   - **Set Designer**: Clean `#paper-viewport` top clipping (zero bleed behind `@vision.pro.eng` or `.score-tracker`), sticky notes cleanly between paper and subtitles, zero overlap/clipping, high contrast.
   - **Animator**: Smooth zoom/micro-tilt choreography, deterministic `.sc-step` score ticks, crisp sweeping highlights (`scaleX`), curved SVG arrows (`stroke-dashoffset`), anticipation/follow-through on Pop-Out transforms.
   - **Educational Video Animator**: Zero English comic-noise words (`SNAP!`/`POP!`) next to exam text, clear visual causal links (clue-to-answer arrows, trigger highlights, Ghost/copy-arrow cues in Grammar Pop-Out), strict One-Focal-Point Progressive Spotlight Dimming (`opacity: 0.25-0.35`) on completed sub-items/recap bars, and zero distracting continuous idle bobbing.
   - **Editor**: Exact Whisper word-level sync (`whisper_words.json`, `±0.05s`) across subtitles, zooms, arrows, highlights, and exam-desk SFX, zero rushed cuts or dead air.
   - **Teacher / Final-Exam Coach**: 100% official answer key (`راهنمای تصحیح`) & `بارم` accuracy, partial-credit rules cited accurately, distractor elimination explained, zero untaught rules in challenge.
   - **Complete Beginner Student**: Clue-hunting shortcuts explained in plain colloquial Persian, zero overwhelming clutter, helpful non-spoiling clue on closing challenge.
   Immediately apply all critical/high-impact fixes, rebuild, re-snapshot, and re-verify via `view_file` until 10/10 (up to 2 internal fix passes).
5. **Render & Deliver**: Unless the user explicitly asked to pause for preview approval before rendering, proceed directly to chunked MP4 render (`~50-60s` each, **1 chunk per bash call**) via `npx hyperframes render <dir> --start S --end E --fps 30 --quality standard --workers 2 --output <chunk>`, concat, and mux with `master-mix.mp3`.
6. Present the final MP4 and Cover via `google:show_file`, followed by a concise note of key polish applied during the 7-role studio audit, plus a natural ready-to-paste Instagram Caption (strictly **max 5 hashtags**) and Pinned Comment.

## Gotchas

- **HyperFrames Contract**: Always set `data-composition-id`, `data-start="0"`, `data-duration`, `data-width="1080"`, `data-height="1920"` on `#stage` and register `window.__timelines = { '<id>': tl }` plus `window.__hf`.
- **Deterministic Score Scrubbing**: Never rely solely on `window.__hf.seek()` for live text updates; HyperFrames scrubs `tl.time(t)` directly. Animate stacked `.sc-step` spans on `tl` so snapshots and renders match 100%.
- **Top Chrome Clipping**: Always keep `#paper-viewport` clipped (`overflow: hidden`) below the top chrome band so zoomed paper never slides behind the watermark or score tracker.
- **GSAP `fromTo` `immediateRender`**: Always pass `immediateRender: false` on late-triggering stamps, sticky notes, blue-ink fills, and challenge options so they remain hidden at `t = 0`.
- **HyperFrames CLI Flags**: Never pass `--no-audio` to `render` or `--frames` for timestamps in `snapshot`. Use `--at` with `--no-end`.
- **Never Skip Visual Verification**: Always inspect the final post-fix contact sheet via `view_file` before starting the chunked MP4 render.
