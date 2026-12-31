---
name: reel-execution-auditor
description: Forensically verify that every step of an educational Instagram Reel production (@Prospect.pro grammar Reels or @vision.pro.eng Final Exam Reels) was genuinely executed with zero AI shortcuts, skipped QA, stale files, or rubber-stamped checks. Use automatically right before final MP4 rendering and delivery on any Reel, or whenever the user asks to audit, verify, inspect, or check whether all production and 7-role studio QA steps were actually completed (کنترل اجرا، ممیزی ریلز، چک کن تنبلی نکرده باشی، بازرسی نهایی).
---
# Reel Execution Auditor

Enforce a strict, evidence-based anti-laziness gate on `@Prospect.pro` and `@vision.pro.eng` Reel productions. Never trust prior claims or assumptions. Verify every asset, code rule, Whisper word-level alignment, visual snapshot, 7-role studio audit, and rendered video directly from files and tool outputs before approving delivery.

## When to Use

- Automatically as the final gate before rendering and delivering any `@Prospect.pro` or `@vision.pro.eng` Reel
- Whenever the user asks to verify whether every step was truly executed or whether the assistant skipped steps or took shortcuts
- After any multi-pass edit or resumed session to catch stale chunks, out-of-sync audio, or unverified HTML changes

## Core Principle: Verify, Don't Trust

An audit item passes ONLY when backed by direct, fresh evidence from the current filesystem or tool output. Never mark a check as passed from memory, prose summaries, or code inspection alone when a visual or media check is required.

## Forensic Anti-Laziness Audit Steps

### Step 1: Freshness and File Integrity Check (Catch Stale Artifacts)

Run a single shell check on the active project directory to verify timestamps and file integrity:

- Confirm `index.html` exists and record its modification time.
- Confirm `whisper_words.json` exists and covers every processed narration clip (flag any Reel that skipped Whisper word-level alignment and relied only on `silencedetect` or guessed intra-clip offsets).
- Confirm `master-mix.mp3` exists, check its duration via `ffprobe` (`<= 179.0s`, 48 kHz stereo), and confirm it matches `data-duration` in `index.html` within `0.3s`.
- Confirm the latest QA contact sheet (`contact-sheet*.jpg`) is **newer than** `index.html`. If `index.html` was edited after the last snapshot, the visual QA is stale and MUST be re-run.
- Before final muxing, confirm every rendered chunk (`c1.mp4`, `c2.mp4`, ...) is **newer than** `index.html`. Delete and re-render any stale chunk.
- After final muxing, verify the final MP4 via `ffprobe`: `1080x1920`, `30fps`, valid video + audio streams, duration matching `master-mix.mp3`.

### Step 2: Automated Code and Shortcut Detection on `index.html`

Inspect `index.html` and the audio mix script programmatically (via a quick Python script) and flag any AI shortcut:

- **Word-Level Sync Shortcut**: Check that animation cues, subtitles, and SFX timestamps match actual `whisper_words.json` word timestamps (`±0.05s`)—not lazy hand-guessed round numbers (`5.0, 10.0, 15.0`) or `silencedetect`-only proportional estimates.
- **One-Focal-Point / Zero-Distraction Shortcut**: Flag any continuous idle sticker bobbing (`repeat: -1` y-bounce on character stickers `#st-*`) during active lesson scenes, and verify Progressive Spotlight Dimming (`opacity: 0.25-0.36`) is explicitly coded to dim completed cards, formulas, examples, and traps whenever narration moves to the next item.
- **Asset Shortcut**: Count unique sticker filenames referenced across scenes. Flag any reused sticker across two scenes in the same Reel, or any sticker/image over `2 MB`.
- **Animation Shortcut**: Verify `immediateRender: false` is present on late-triggering `tl.fromTo(...)` calls, verify secondary examples also have real kinetic tweens (not just static `opacity: 0 -> 1` fades), and verify no scene sits static for more than `3s` during narration.
- **Typography and BiDi Hygiene**: Flag any occurrence of banned hype words (`طلایی`, `بی‌نقص`, `جادویی`, `نداره`), hardcoded episode numbers (`قسمت`), English comic-noise words (`SNAP!`, `POP!`, `BOOM!`) next to lesson text, raw OS emojis inside cards, Persian kasre (`ِ`) inside `Lalezar` headlines, or English text before `)` without `&#x200F;`.
- **HyperFrames Contract**: Confirm `0` `StaticGuard` warnings and `0` failed fonts from the latest snapshot output.

### Step 3: Mandatory Visual Proof Inspection

Open the latest post-fix `contact-sheet*.jpg` via `view_file` (never skip `view_file` and never inspect an outdated sheet). Verify visually:

- `t = 0.00` opens immediately with studio-poster impact (zero blank fade-in, zero premature answer spoiler).
- **One-Focal-Point Progressive Dimming**: On multi-card scenes (examples, traps, cheat sheet + challenge, or multi-item exam rows), verify visually that completed prior cards/items are visibly dimmed (`opacity: 0.25-0.36`) while ONLY the currently spoken card/item is in crisp full contrast.
- Zero text overlap, zero clipping, clean safe zones above `#sub-wrap` (`bottom: 285px`) and below top chrome (including clean `#paper-viewport` clipping on Vision Final Exam Reels).
- High contrast on crossed-out error pills (text stays 100% legible underneath the red slash).
- Visual causal teaching cues (Ghost-letter cues, curved copy/clue arrows, grouping brackets, sweeping highlights, micro-tags, locked shield-boxes/padlocks) align precisely with their target letters or words.
- Closing Comment Challenge displays all options (`A / B / C`) cleanly with zero answer spoiler.

### Step 4: 7-Role Studio Evidence Scorecard

Score all 7 roles explicitly based on the real files inspected in Steps 1 to 3 (not generic boilerplate):

1. **Director**: Framing balance, solo centering before shift-up, eye-flow, pacing, alive closing scan.
2. **Set Designer**: Layout variety, contrast, safe zones, unique stickers, zero clutter or overlap.
3. **Animator**: Anticipation, squash-and-stretch, wave follow-through, real kinetic motion on secondary examples, clean arcs, zero distracting idle sticker bobbing.
4. **Educational Video Animator**: Zero English comic-noise words, clear visual causal cues, strict One-Focal-Point Progressive Spotlight Dimming on prior cards/items.
5. **Editor**: Exact Whisper word-level sync (`±0.05s`) across subtitles, animations, and SFX, zero dead air, pure instrumental BGM.
6. **Teacher**: 100% textbook or official answer-key (`راهنمای تصحیح`) accuracy, zero untaught rules in challenge, zero false absolutes.
7. **Beginner Student**: Plain Persian labels paired with acronyms, clear non-spoiling clue on comment challenge, zero cognitive overload.

### Step 5: Hard Gate Verdict

- **FAIL**: If ANY check in Steps 1 to 4 fails or lacks direct evidence, block final delivery, fix the exact missing step immediately, re-run verification on the updated artifacts, and re-score.
- **PASS**: Only when every check passes with fresh evidence, report a concise Persian **Execution Proof Summary** (status of each gate + any fixes caught and resolved) alongside the final deliverable.

## Gotchas

- Never accept "I already checked this earlier" after an edit or compaction. Re-verify file mtimes and inspect the newest contact sheet.
- Never report a fix as verified until `npx hyperframes snapshot` has been re-run and the new contact sheet has been viewed with `view_file`.
- Keep the final user-facing audit summary crisp and scannable (compact table or short bullets in Persian) without dumping raw shell logs or internal file paths.
