---
name: prospect-grammar-reels
description: Produce complete 9:16 Instagram Grammar Reels (1080x1920, 30fps) in either Explore Mode (~1:25-1:45 viral fast-hook edition) or Classroom Mode (~2:15-2:55 thorough lesson edition) plus matching Reels Covers for @Prospect.pro (Iranian Grade 9 Prospect 3 English textbook) using HyperFrames, GSAP, transparent cel-shaded Iranian-teen stickers, Persian TTS (Zephyr), pure instrumental BGM, and studio SFX, with an autonomous 7-role studio QA and self-correction loop before final render. Use whenever the user asks to create, revise, plan, audit, or render a @Prospect.pro grammar Reel, Grade 9 English Reel (ریلز گرامر پایه نهم / پراسپکت ۳ / درس ۱ یا درس ۲), or matching Reels cover.
---
# Prospect Grammar Reels

Build studio-grade, evergreen 9:16 Instagram Grammar Reels and matching Reels Covers for `@Prospect.pro` (Iranian Grade 9 Prospect 3 students) using HyperFrames and GSAP, preserving the locked comic-editorial visual identity, word-token color system, low-cognitive-load pedagogy, and an **autonomous 7-role studio QA & self-correction loop** before final render.

## When to Use

- Creating a new `@Prospect.pro` Grade 9 (Prospect 3) grammar Reel or cover
- Revising visuals, animation sync, subtitles, audio, or pedagogy on an existing Reel
- Auditing a Reel draft against `@Prospect.pro` visual identity and educational standards

## Core Philosophy

Treat these standards as a quality floor and visual continuity baseline, never a rigid cookie-cutter cage. Keep the visual identity, token color system, safe zones, audio stack, and autonomous 7-role QA gate 100% shared across both modes while adapting pacing, cover palette, and depth to the chosen mode.

## Production Modes

Both modes share the exact same comic-editorial visual identity, token colors, audio rules, Studio Poster Hook bar, and QA checklist. Follow the user's explicit choice of **Explore Mode** vs. **Classroom Mode** for each Reel (do not auto-generate both unless requested; if unspecified, default to Explore Mode):

### 1. Explore Mode (`1:25-1:45`)

Optimized for Instagram Explore retention, saves, and shares:

- **Instant `0.00s` Studio Poster Hook (`0 -> 10s`)**: Open immediately at `t = 0.00` (zero fade-in) on a luminous studio-poster frame in our Spider-Verse comic-editorial style. **Scene 1 does NOT have to be red (`bg-hazard`)** — vary/randomize Scene 1's background palette and layered texture across Reels (`bg-indigo`, `bg-purple`, `bg-blue`, `bg-teal`, `bg-green`, `bg-amber`, `bg-orange`, `bg-hazard`, `bg-alert` paired with `tex-halftone`, `tex-dots`, `tex-grid`, `tex-bands`, `tex-ripples`, or sunburst bloom + diagonal sheen, floating 4-point sparkles, dashed spotlight halo behind hero sticker, two-tone `Lalezar` headline). Present a sharp **Double-Trap or Mistake-Shock Challenge** (e.g., 2 plausible exam answers `A` vs `B` with `یا` badge, BOTH struck with sleek readable red slashes + `هر دوتاش غلطه!` stamp, zero premature answer spoiler) so viewers cannot scroll past. Teaching starts by `9-11s`.
- **Fast Single-Rule Demo**: Jump straight into the core kinetic transformation (single-stage in-place morph + dim-rest-of-sentence trick) without long warm-ups.
- **Tight Pacing**: Group subjects compactly (never omit `You -> are`), teach **2 rapid-fire exam traps** during the lesson, demonstrate **2 authentic textbook examples** (with pre-translated vocab pills), and close with a **saveable 3-step Cheat Sheet + merged 3-Option Comment Challenge (`A / B / C`, no answer spoiler)** + explicit Share CTA (`سیو کن و بفرست برای دوستت`).
- **Chunked Render**: 2 chunks (`~45-52s` each, 1 chunk per bash command).

### 2. Classroom Mode (`2:15-2:55`, strictly `<= 2:59`)

Thorough, step-by-step school-lesson pacing for students who want complete classroom reinforcement without losing Explore retention:

- **Instant `0.00s` Studio Poster Hook (`0 -> 10s`)**: Never open with a slow 15-second warm-up or dump a formula in Scene 1. Use the exact same luminous Studio Poster **Double-Trap / Mistake-Shock Hook** (`0 -> 10s`, zero premature spoiler, with varied non-red or red comic-editorial background palettes and textures) to lock attention immediately, then transition smoothly into the lesson.
- **Scaffolded Recall with Live Spotlight Dimming**: Recall the known structure from the previous lesson first (keep recall tight—`<= 24s`—with **Spotlight Dimming** lighting up each spoken formula block 1-by-1 while dimming the rest), then introduce ONE new change.
- **Full Coverage (Never Compress Comprehension)**: Teach every rule and exam trap **during the lesson itself** (never defer an untaught rule to the practice/comment quiz). Demonstrate **3 authentic textbook examples** with distinct verbs (never repeat the same verb in consecutive scenes) and pre-translated vocabulary pills right before each sentence.
- **Merged High-Retention Ending**: Close with a saveable **3-Step Cheat Sheet** followed by a **merged 3-Option Comment Challenge (`A / B / C`, no answer spoiler)** — never waste runtime on a redundant separate quiz + separate comment CTA.
- **Chunked Render**: 3 chunks (`~55-60s` each, 1 chunk per bash command).

## Production Workflow

### Step 0: Autonomous Execution vs. Explicit Pause

By default, execute the full production pipeline **autonomously end-to-end** (Script -> TTS/Audio Mix -> Stickers -> HTML -> Autonomous 7-Role Studio QA & Self-Fix -> Cover -> Chunked Final MP4 Render -> Caption & Pinned Comment) so the user receives a ready-to-publish deliverable in one go. Only pause before TTS or before MP4 rendering if the user explicitly asks to review the script or preview first (e.g., «فعلاً رندر نگیر / اول اسکریپت یا پیش‌نمایش رو نشون بده»).

### Step 1: Pedagogy and Script Design

Target weak 9th-grade Iranian students (14 to 15 years old) and keep total duration strictly under `2:59`.

- Ground examples in authentic sentences/verbs from `Student_book_9.pdf` (Prospect 3) when available, and use concrete, unambiguous examples (never slip hidden multi-syllable stress edge cases like `visit` into a beginner CVC rule, and never repeat the same verb in consecutive scenes).
- Keep every Reel 100% evergreen: never hardcode episode numbers (`قسمت ۱۴`, `قسمت ۱۷`) inside video chrome, cards, cover eyebrow, or narration. Use `@Prospect.pro • پایه نهم` and relative references (`ویدیوی قبل`, `ویدیوی بعدی`).
- **Strict Pedagogical Accuracy Guardrails**:
  - **Teach Every Rule During the Lesson**: Every grammar rule or exam trap tested in the final comment challenge MUST be explicitly taught in a lesson scene—never ambush students with an untaught trap at the end.
  - **Beginner-Friendly Persian Labels (Strict LTR Formula Order)**: Pair any acronym with plain Persian (`قانون ساندویچی حروف` + `۱ صدادار وسط ۲ بی‌صدا (C-V-C)`), and use natural Persian labels inside LTR formulas (`فاعل + am / is / are + فعلِ ing دار`, never raw English `Subject` or `Verb+ing`).
  - **Never Cross Out Grammatically Valid Words**: Reserve animated red-pen strike-through (`.pen-strike`) **strictly for actual grammatical errors** (`Yes, he's.`, `I amn't`, `What she is playing?`). For omitted/unrepeated words, gently dim and slide them aside—never strike them in red or tell students to «خط بزن».
  - **Never Split Contractions Across Separate Boxes**: Always group contractions as intact orthographic units (`[No,] [I'm] [not.]`, never `[No,] [I] ['m not.]`).
  - **Avoid False Absolutes**: Always acknowledge valid full forms alongside contractions (`در حالت مخفف فقط این شکل درسته`, never «در انگلیسی فقط اینجوری می‌گیم»).
  - **Precise Grammar Terms**: Label `am / is / are` as `فعل کمکی (am/is/are)` (not bare `فعل`) whenever a main `-ing` verb is present; keep `مفرد` for `it` (`حیوان یا شیء مفرد`) and specify `وقتی با you از یک نفر / چند نفر می‌پرسی` for `you -> I / we`.
- **Natural Colloquial Iranian-Teacher Persian (Pre-TTS Audit Gate)**:
  - Read every spoken line aloud as a real Tehran 9th-grade teacher: zero AI-ese, zero translation-ese/calques, zero stiff bookish phrasing, and zero over-compressed shorthand that hurts comprehension.
  - Never use `نداره درس میخونه` (use `الان در حالِ ... نیست / نیستم / نیستن`).
  - Teach the grammar directly rather than narrating the animation (never say "now this box slides up"). Keep on-screen cards short and scannable, never verbatim clones of subtitles.
  - Ban hype cliches (`طلایی`, `بی‌نقص`, `جادویی`) and robotic `اولی / دومی / سومی`. Cap exclamation marks (`!`) to 2–3 genuine emphasis moments across all cards and subtitles.
  - Pre-translate any new textbook verb right before its sentence.

### Step 2: Stickers, Visual Identity, and Director's Composition

Read `references/visual-identity.css` before writing any Reel HTML. Never drift to plain light web-card themes or untextured muddy dark gradients.

- Generate distinct 1:1 transparent PNG stickers (`sticker: true`) in cel-shaded 2D editorial Iranian-teen style with thick black outlines and zero text inside the art. **Never reuse the same sticker across two scenes in the same Reel**. Resize generated stickers to max `768x768` PNG so every asset stays well under HyperFrames' 2 MB inline limit.
- **Studio Poster Scene 1 Visual Bar (Varied Palettes)**: Scene 1 must look like a polished studio poster at `t = 0.00` — **do NOT lock Scene 1 to red**. Rotate/randomize Scene 1 across our high-contrast comic-editorial palettes (`bg-indigo`, `bg-purple`, `bg-blue`, `bg-teal`, `bg-green`, `bg-amber`, `bg-orange`, `bg-hazard`, `bg-alert`) and varied background textures (`tex-halftone`, `tex-dots`, `tex-grid`, `tex-bands`, `tex-ripples`) while preserving the studio-poster look: multi-stop luminous gradient + warm radial bloom + subtle texture + diagonal light sheen + floating 4-point gold sparkles + dashed spotlight halo behind hero sticker + two-tone `Lalezar` headline + sleek readable red strike (`stroke-width: 6.5` so crossed-out text stays 100% legible).
- **Framing, Layout Variety, and Copy Hygiene**:
  - **Hero Sticker Scale**: Size focal stickers generously (`440-460px` on Hook, `410-430px` on Examples, `360-380px` on Traps/Challenge, `285-300px` in side-by-side duo headers) with an entrance pop and subtle key-beat reaction, keeping stickers **calm during active teaching** (zero continuous idle y-bobbing that competes with letter/word animations) + oval ground shadow (`.sticker-shadow`).
  - **Dynamic Centering**: When a scene starts with a single focal card, center it vertically first, then smoothly glide it up only when secondary examples enter—never leave an awkward empty lower half during the opening explanation.
  - **Break Layout Fatigue**: Never stack 3+ consecutive example scenes with the exact same vertical layout. Alternate between `[map-pill -> morph-card -> sticker + comic speech-bubble]` and a compact side-by-side **duo-header** (`sticker + map-pill/bubble` above `morph-card` + bottom takeaway strip).
  - **Zero 3x Copy Redundancy**: Assign distinct roles to Headline (short framing title), Comic Speech Bubble (2–3 word character tag), and Subtitle (spoken narration)—never repeat the same sentence verbatim across all three.
  - **Zero Premature Spoilers**: Keep `map-pill`, `speech-bubble`, warning cards, and answer tokens hidden (`opacity: 0`) until the exact spoken morph moment.
  - **Dynamic Notebook Status Tabs & Textless Comic Sparks**: Attach a color-coded `.card-tab` on top of morphing cards and flash brief **pure textless comic starburst SVGs** (or compact symbols like `×۲`) on key landings—**never** place English comic-noise words (`SNAP!`, `POP!`, `BOOM!`) next to English lesson vocabulary.
- **Layered Studio Backgrounds & GPU-Accelerated Ambient Drift**:
  - Pair every scene's multi-stop radial gradient with a subtle atmospheric texture drifted via GPU-composited `transform: translate3d` on oversized `inset: -96px` layers (never `backgroundPosition`), subtle 4-point corner sparkles, and soft edge vignette (`.tex-vignette`).
  - Reserve sunburst rays (`tex-rays`) strictly for at most **1 climax scene** per Reel. Rotate distinct textures across remaining scenes (`tex-dots`, `tex-grid`, `tex-halftone`, `tex-bands`, `tex-ripples`).
  - Use studio yellow-black caution tape (`hazard-tape`) on Exam Traps scenes (optional on Scene 1 when using a hazard theme).
- Enforce the locked word-token color system with comic-editorial outlines (`5px solid #111111`) and hard shadows (`0 8px 0 #111111`):
  - Subject (`.wb-subj`): `#111827` background, `#FFFFFF` text
  - `to be` (`am / is / are`, `.wb-be`): `#38BDF8` background, `#0F172A` text
  - `I'm`: `#0284C7` background, `#FFFFFF` text
  - `Wh-word` / Negative (`.wb-wh` / `.wb-neg`): `#7C3AED` background, `#FFFFFF` text (or `#EC4899` / `#F97316` when contrasting Wh-word with negative)
  - `Verb+ing` (`.wb-ing`): `#FACC15` background, `#111111` text, with white black-bordered `.ing-hi` around `ing`
  - Error / Trap (`.wb-bad`): `#EF4444` background, `#FFFFFF` text (or high-contrast white pill with red border & sleek red slash for trap comparison rows)
  - Object (`.wb-obj`): `#F1F5F9` background, `#0F172A` text
  - Question mark / Correct (`.wb-q`, `.wb-ok`): `#16A34A` background, `#FFFFFF` text
- Keep persistent chrome minimal and inside Instagram Reels safe zones:
  - Top yellow progress bar (`top: 0`, `height: 11-12px`, `#FACC15`)
  - Subtle borderless top watermark (`.top-watermark` at `top: 40px`, `@Prospect.pro • پایه نهم`, `26px`) so `.kicker` sits at `top: 102px` and `.headline` at `top: 180px`
  - Bottom accent bar (`bottom: 246px`)
  - Live synchronized subtitles (`#sub-wrap` at `bottom: 285px`, `max-width: 990px`, `38px`, 1 `.fa-hi` gold keyword per beat)
  - Keep bottommost content cards at or above `y <= 1485px`
- Use crisp inline SVG vector icons with thick `#111111` strokes instead of raw OS emojis inside cards.
- Typography, Mobile-First Sizing, and BiDi hygiene:
  - `Lalezar` for display headlines and cover titles (always omit Persian kasre `ِ` on `Lalezar` text)
  - `Vazirmatn` (`.woff2`) for Persian UI and subtitles; `Andika` (`.ttf`) for all English words and formulas
  - Mobile-First Font Floors (`1080x1920`): Watermark `26px`, step labels `27-32px`, badges/pills `32-34px`, subtitles `38-40px`, English tokens `44-56px`, headlines `78-86px`
  - Wrap every English formula and token row in `direction: ltr; unicode-bidi: isolate;`
  - Insert `&#x200F;` (RLM) right before closing `)` whenever English text precedes `)` inside Persian parentheses
  - Use `←` for Persian RTL hint pills and `→` only inside strict LTR formula/mapping rows

### Step 3: Best-of-Archive & Educational Kinetic Mechanics

Apply these proven motion patterns where they clarify the grammar:

- **One-Focal-Point Zero-Distraction & Progressive Spotlight Dimming**: At every single second of teaching, keep **strictly ONE bright focal card/token** active (`opacity: 1`). Whenever narration moves to a new example, trap, or closing challenge, smoothly dim the completed prior card/formula/trap (`opacity: 0.30-0.36`, e.g., dim vowels card when Rule 1 starts, dim hero example when secondary example starts, dim Trap 1 when Trap 2 enters, dim Cheat Sheet when Comment Challenge enters). Keep stickers calm during active teaching (no continuous idle bobbing) and keep ambient background drift ultra-subtle (`<= 16px`).
- **Anticipation, Squash-and-Stretch & Wave Follow-Through**: Give deleted/morphed letters brief anticipation (squash + wiggle before curved ejection), tactile magnetic squash-and-stretch on joins, and a clean left-to-right wave ripple across the finished word. Apply real kinetic motion to secondary examples too, not just the hero example.
- **Visual Causal Teaching Cues (Educational Animator Toolkit)**:
  - **Ghost-Letter Retention Cue**: After deleting a silent letter (e.g., `write → writing`), leave a subtle dashed marker (`e حذف شد`) pointing at the seam so students see *why* it vanished.
  - **Curved Copy-Arrows & Grouping Brackets**: Use a curved SVG arrow (`t1 → t2`) + `×۲` badge when cloning a consonant, and a visual SVG bracket under grouped letters (e.g., CVC sandwich bracket) to make the structural rule instantly visible.
  - **Micro-Tags & Locked Shield-Boxes**: Add crisp micro-tags (`۲ صدادار`) under vowel pairs and gold shield-boxes + comic SVG padlocks on invariant/locked letters (`w, x, y`).
- **Live Word-by-Word Kinetic Build & Single-Stage In-Place Morphing**: Build example, morph, and challenge sentences word-by-word on one track rather than fading in static finished sentences or stacking duplicate cards.
- **Alive Non-Spoiling Closing Scan**: On the 3-option Comment Challenge (`A / B / C`), run an equal-weight `A → B → C` scan pulse + subtle CTA breathing glow + beginner clue (`سرنخ`) without ever hinting at the correct option.
- **Varied Director Transitions (`enterScene` Modes) & Zero Visual Dead Air (`<= 3s`)**: Match transition energy (`rise`, `punch`, `whip-left`, `drop`), trigger `beatPulse` highlights on holds `> 3s`, and apply subtle `#camera-rig` push-ins (`scale: 1 -> 1.035 -> 1`) and micro-shakes on exam traps.
- **Animated Red-Pen Strike-Through (`.pen-strike`) & Curved SVG Arrows (`stroke-dashoffset`)**: Use `markerUnits="userSpaceOnUse"`, keep `opacity: 0` until drawing starts, and arc moving tokens high enough (`y: -46` to `-68`) to clear adjacent tokens cleanly.

### Step 4: Audio, Pure Instrumental BGM, and SFX

- Generate Persian narration per scene with `text_to_speech:generate_speech` using voice `Zephyr`, `language_code: "fa-IR"`. Separate spoken TTS text (`آی‌اِن‌جی`, `دَبلیو‌اِیچ`) from display subtitles (`-ing`, `Wh`).
- Process each clip with `ffmpeg`: leading-only `silenceremove` (`-50dB`, never trailing), `atempo=1.25` to `1.42` (keeping total duration strictly `<= 179.0s` while preserving natural clarity), `loudnorm=I=-16:TP=-1.5:LRA=11`, 44100 Hz mono.
- **Mandatory Whisper Word-Level Alignment (`±0.05s`)**: Never rely on `silencedetect` alone or hand-guessed intra-clip offsets. Run local Whisper (`whisper.load_model("/home/spark/.cache/whisper/tiny.pt")`, slicing any clip `> 20s` at `silencedetect` boundaries to prevent hallucination) on all processed clips to generate `whisper_words.json` with exact word-level timestamps for every English word, letter, formula block, and trap. Lock **every** GSAP animation cue, subtitle beat, and SFX hit directly to `whisper_words.json` (`±0.05s`). Whenever any narration clip is regenerated, re-run Whisper and re-sync subtitles, animations, and SFX.
- Place `0.20s` breathing gaps between scenes and `0.85s` trailing breath at the end.
- Mix strictly 100% pure instrumental BGM (zero vocals, singing, lyrics, humming, choir, or vocal chops) ducked to `volume=0.14` (`~-22dB`) with smooth fade-in (`0.6s`) and fade-out (`1.8s`).
- Layer tactile studio SFX: `pop` / `opop` on card and token reveals, `whoosh` on transitions and curved arcs, `thud` on kinetic landings, `chime` on correct reveals, and soft non-harsh `buzz` on mistake hooks and exam traps.

### Step 5: Reels Cover (Emerald Classroom Cover vs. High-Contrast Explore Cover)

Read `references/cover-template.html` and build a matching `1080x1920` cover inside the 3:4 / 4:5 profile-grid safe zone:

- **Classroom Mode Cover**: Radial emerald gradient (`#10B968 -> #066C3E -> #022C1B`), masked grid, concentric rings, neon top bar, evergreen eyebrow pill, two-line `Lalezar` headline (zero kasre), crimson `hook-badge`, hero sticker + yellow `cue-badge`, tilted white `en-card`, `@Prospect.pro` footer.
- **Explore Mode Cover**: Does **NOT** have to be emerald green—use any high-contrast, scroll-stopping Spider-Verse comic palette (e.g., midnight indigo/violet, cobalt/gold, crimson/navy, amber/charcoal) with bold curiosity-gap framing (such as side-by-side crossed-out trap cards + shock ribbon) that stays razor-sharp even at small Explore thumbnail size.

### Step 6: Mandatory Autonomous 7-Role Studio QA & Chunked Render

Follow `references/qa-checklist.md` before rendering MP4. **Never skip the internal self-audit loop.**

1. Prepend Node 22 (`export PATH="/home/spark/.local/node22/bin:$PATH"`) before any `npx hyperframes` command.
2. Verify zero `StaticGuard` warnings, 100% loaded fonts, and automated HTML/BiDi hygiene pass.
3. Snapshot key frames (opening hook, Spotlight recall, mid-morph arcs, kinetic secondary examples, traps, cheat sheet, comment challenge) using `npx hyperframes snapshot <dir> --at t1,t2,... --no-end --output <qa_dir>` and visually inspect contact sheets via `view_file`.
4. **Autonomous 7-Role Studio Self-Audit & Fix Loop (Internal — Do Not Wait for User Prompting)**:
   Audit the snapshot contact sheet and timeline critically from all 7 perspectives in order:
   - **Director**: Centered framing when solo, eye-flow hierarchy, zero dead air (`<= 3s`), varied transitions, alive closing scan wave.
   - **Set Designer**: Zero overlap/clipping, safe-zone clearance, high-contrast error pills, balanced breathing room, zero reused stickers.
   - **Animator**: Real kinetic motion on secondary examples, anticipation squash/wiggle, wave follow-through, clean arc clearance.
   - **Educational Video Animator**: Zero English comic-noise words (`SNAP!`/`POP!`) next to lesson vocab, clear visual causal cues (Ghost-letter cues, copy-arrows, grouping brackets, micro-tags, locked shield-boxes/padlocks), spotlight dimming on prior traps/cards.
   - **Editor**: Exact Whisper word-level sync (`whisper_words.json`, `±0.05s`) across subtitles, animations, and SFX, zero awkward pauses or rushed cuts.
   - **Teacher**: 100% Prospect 3 accuracy, zero untaught rules in challenge, zero hidden stress/syllable edge cases.
   - **Beginner Student**: Plain Persian labels alongside acronyms, zero visual clutter, helpful non-spoiling clue on comment challenge.
   Immediately apply all critical/high-impact fixes, rebuild, re-snapshot, and re-verify via `view_file` until 10/10 (up to 2 internal fix passes).
5. **Render & Deliver**: Unless the user explicitly asked to pause for preview approval before rendering, proceed directly to chunked MP4 render (`~50-60s` each: 2 chunks for Explore Mode, 3 chunks for Classroom Mode, **1 chunk per bash call** via `npx hyperframes render <dir> --start S --end E --fps 30 --quality standard --workers 2 --output <chunk>`). Concat with `ffmpeg -f concat -c:v copy` and mux with `master-mix.mp3` (`-c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest`).
6. Present the final MP4 and matching Cover via `google:show_file`, followed by a concise note of any key polish applied during the 7-role studio audit, plus a natural human-sounding (zero AI-slop, zero emoji-bullet checklists) Instagram Caption (strictly **max 5 hashtags**) and Pinned Comment matching the Reel's 3-option comment challenge.

## Gotchas

- **HyperFrames Contract**: Always set `data-composition-id`, `data-start="0"`, `data-duration`, `data-width="1080"`, `data-height="1920"` on `#stage` and register `window.__timelines = { '<id>': tl }` plus `window.__hf`.
- **Smooth Subpixel Motion**: Animate `x`/`y`/`scale`/`opacity` transforms in GSAP, never `left`/`top` or `backgroundPosition`.
- **GSAP `fromTo` `immediateRender`**: For late-triggering stamps, callouts, or particles, always pass `immediateRender: false` so they do not appear at `t = 0`.
- **HyperFrames CLI Flags**: Never pass `--no-audio` to `render` or `--frames` for timestamps in `snapshot`. Use `--at` with `--no-end`.
- **Never Skip Visual Verification**: Always inspect the final post-fix contact sheet via `view_file` before starting the chunked MP4 render.
