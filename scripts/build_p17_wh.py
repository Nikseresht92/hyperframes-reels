#!/usr/bin/env python3
"""
Generator for @Prospect.pro Grade 9 Lesson 2 — Wh-Questions in Present Continuous (V2 Classroom Mode, 191.47s)
V2 Pedagogical Upgrades:
- Explicit Wh -> Answer-Type mapping badges (What -> چیز / کار, Where -> مکان, How -> روش / وسیله, Who -> شخص)
- Word-by-word animated answer construction with numbered Persian word-order labels (۱. فاعل → ۲. فعل کمکی → ۳. فعلِ ing‌دار → ۴. ...)
- Scene 4 Who word-by-word answer build (۱. شخص جای Who + ۲. بقیه جمله کپی می‌شه)
- Spider-Verse Pop-Art Comic V2 backgrounds + Studio Poster Scene 1 Double-Trap Hook + 6 distinct stickers
- Zero episode numbers, zero banned words, zero kasre in Lalezar headlines, strict LTR bidi isolation
"""
import os, re

OUT_HTML = "intermediate/reel-grammar9-l2-part17/index.html"
TOTAL_DUR = 191.47

HTML = r'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>@Prospect.pro — Wh-Questions in Present Continuous (V2)</title>
<script src="assets/js/gsap.min.js"></script>
<style>
@font-face { font-family:'Lalezar'; src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }
@font-face { font-family:'Andika'; src:url('assets/fonts/Andika-Regular.ttf') format('truetype'); font-weight:400; }
@font-face { font-family:'Andika'; src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }

* { box-sizing:border-box; margin:0; padding:0; }
html, body {
  width:1080px; height:1920px; overflow:hidden;
  font-family:'Vazirmatn',sans-serif;
  background:#0F172A;
  -webkit-font-smoothing:antialiased;
}
#stage { position:relative; width:1080px; height:1920px; overflow:hidden; }
#camera-rig { position:absolute; inset:0; width:1080px; height:1920px; transform-origin:540px 960px; }
.scene { position:absolute; inset:0; width:1080px; height:1920px; overflow:hidden; opacity:0; }

/* Teen-Friendly Pop-Art Comic Book Palettes */
.bg-hazard { background:radial-gradient(circle at 50% 36%, #FF3D7F 0%, #E11D48 48%, #7F0931 86%, #3B061B 100%); }
.bg-teal   { background:radial-gradient(circle at 50% 36%, #22D3EE 0%, #0891B2 48%, #0E4D64 84%, #06283D 100%); }
.bg-blue   { background:radial-gradient(circle at 50% 36%, #38BDF8 0%, #2563EB 52%, #1E3A8A 100%); }
.bg-indigo { background:radial-gradient(circle at 50% 36%, #A78BFA 0%, #6366F1 50%, #2E1065 100%); }
.bg-orange { background:radial-gradient(circle at 50% 36%, #FBBF24 0%, #F97316 52%, #9A3412 100%); }
.bg-alert  { background:radial-gradient(circle at 50% 34%, #3B1D5E 0%, #1E1B4B 52%, #0B1120 100%); }
.bg-green  { background:radial-gradient(circle at 50% 38%, #34D399 0%, #059669 52%, #064E3B 100%); }
.bg-purple { background:radial-gradient(circle at 50% 38%, #C084FC 0%, #9333EA 50%, #4C1D95 100%); }

/* Comic-Book Studio Layers (Ben-Day Halftone, Action Rays, Graphic Slash, Panel Frame) */
.tex-vignette { position:absolute; inset:0; pointer-events:none; background:radial-gradient(ellipse at 50% 44%, transparent 54%, rgba(10,10,22,0.38) 100%); }
.comic-frame {
  position:absolute; top:22px; left:20px; right:20px; bottom:262px; pointer-events:none; z-index:3;
  border:4px solid rgba(255,255,255,0.22); border-radius:36px;
  box-shadow:inset 0 0 0 3px rgba(17,17,17,0.18);
}
.comic-burst {
  position:absolute; left:50%; top:46%; width:2300px; height:2300px; transform:translate(-50%,-50%);
  pointer-events:none; opacity:0.15;
  background:repeating-conic-gradient(from 0deg, #FFFFFF 0deg 8deg, transparent 8deg 20deg);
}
.comic-burst.gold {
  opacity:0.17;
  background:repeating-conic-gradient(from 6deg, #FDE047 0deg 7deg, transparent 7deg 20deg);
}
.comic-burst.crimson {
  opacity:0.20;
  background:repeating-conic-gradient(from 4deg, #F43F5E 0deg 7deg, transparent 7deg 22.5deg);
}
.comic-benday {
  position:absolute; inset:-96px; pointer-events:none; opacity:0.22;
  background-image:
    radial-gradient(circle, rgba(17,17,17,0.38) 4.2px, transparent 4.8px),
    radial-gradient(circle, rgba(255,255,255,0.55) 2.6px, transparent 3.1px);
  background-size:32px 32px, 32px 32px;
  background-position:0 0, 16px 16px;
  -webkit-mask-image:radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0.22) 28%, rgba(0,0,0,1) 82%);
  mask-image:radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0.22) 28%, rgba(0,0,0,1) 82%);
}
.comic-slash {
  position:absolute; left:-140px; right:-140px; top:38%; height:360px; pointer-events:none;
  transform:rotate(-9deg);
  background:linear-gradient(180deg, rgba(255,255,255,0.14) 0%, rgba(255,255,255,0.04) 100%);
  border-top:5px solid rgba(17,17,17,0.16);
  border-bottom:5px solid rgba(17,17,17,0.16);
}
.comic-doodle { position:absolute; pointer-events:none; z-index:4; filter:drop-shadow(0 6px 0 rgba(17,17,17,0.35)); }

.tex-grid { position:absolute; inset:-96px; pointer-events:none; opacity:0.16; background-image:linear-gradient(to right, rgba(255,255,255,0.58) 2px, transparent 2px), linear-gradient(to bottom, rgba(255,255,255,0.58) 2px, transparent 2px); background-size:60px 60px; }
.tex-dots { position:absolute; inset:-96px; pointer-events:none; opacity:0.20; background-image:radial-gradient(rgba(255,255,255,0.90) 3.8px, transparent 4.3px); background-size:36px 36px; }
.tex-halftone { position:absolute; inset:-96px; pointer-events:none; opacity:0.20; background-image:radial-gradient(rgba(17,17,17,0.42) 4px, transparent 4.6px); background-size:30px 30px; }
.tex-bands { position:absolute; inset:-220px; pointer-events:none; opacity:0.16; background:repeating-linear-gradient(-26deg, #FFFFFF 0px, #FFFFFF 38px, transparent 38px, transparent 104px); }
.tex-ripples { position:absolute; inset:0; pointer-events:none; }
.rc { position:absolute; left:50%; top:46%; transform:translate(-50%,-50%); border-radius:50%; border:4px solid rgba(255,255,255,0.20); }
.rc-dash { border-style:dashed; border-width:4px; border-color:rgba(253,224,71,0.34); }
.tex-rays { position:absolute; left:50%; top:46%; width:2300px; height:2300px; transform:translate(-50%,-50%); pointer-events:none; opacity:0.20; background:repeating-conic-gradient(from 0deg, #FFFFFF 0deg 9deg, transparent 9deg 22.5deg); }

/* Studio Poster Scene 1 Lighting & Halo */
.hk-bloom { position:absolute; left:50%; top:62%; width:920px; height:920px; transform:translate(-50%,-50%); border-radius:50%; pointer-events:none; background:radial-gradient(circle, rgba(253,224,71,0.26) 0%, rgba(244,63,94,0.10) 45%, transparent 72%); }
.hk-sheen { position:absolute; inset:-240px; pointer-events:none; background:linear-gradient(122deg, transparent 36%, rgba(255,255,255,0.08) 46%, rgba(255,255,255,0.02) 52%, transparent 62%); }
.hk-halo {
  position:relative; width:440px; height:440px; display:flex; align-items:center; justify-content:center;
}
.hk-halo-ring {
  position:absolute; inset:14px; border-radius:50%;
  background:radial-gradient(circle, rgba(253,224,71,0.34) 0%, rgba(255,255,255,0.08) 60%, transparent 74%);
  border:4px dashed rgba(253,224,71,0.58);
}
.hk-vs-badge {
  position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); z-index:18;
  width:54px; height:54px; border-radius:50%;
  background:#FACC15; color:#111111; border:4px solid #111111;
  box-shadow:0 5px 0 #111111;
  display:flex; align-items:center; justify-content:center;
  font-size:26px; font-weight:900;
}

/* Caution tape */
.hazard-tape {
  position:absolute; left:-60px; right:-60px; height:28px; z-index:20;
  background:repeating-linear-gradient(-45deg, #FACC15 0px, #FACC15 26px, #111827 26px, #111827 52px);
  border-top:4px solid #111111; border-bottom:4px solid #111111;
  box-shadow:0 6px 16px rgba(0,0,0,0.4);
}

/* Persistent Chrome (Instagram Reels Safe Zones) */
.progress-track { position:absolute; top:0; left:0; right:0; height:11px; background:rgba(0,0,0,0.30); z-index:95; }
#progress-fill { height:100%; width:0%; background:#FACC15; }
.top-watermark {
  position:absolute; top:40px; left:0; right:0; z-index:85;
  display:flex; justify-content:center; align-items:center; gap:10px;
  color:rgba(255,255,255,0.68); font-size:26px; font-weight:700;
  text-shadow:0 2px 6px rgba(0,0,0,0.3); pointer-events:none;
}
.top-watermark .wm-handle { font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate; }
.bottom-bar { position:absolute; bottom:246px; left:-40px; right:-40px; height:11px; background:#FACC15; border-top:3.5px solid #111111; border-bottom:3.5px solid #111111; transform:rotate(-1.1deg); z-index:80; opacity:0.94; }

/* Live Subtitles */
#sub-wrap { position:absolute; bottom:285px; left:40px; right:40px; z-index:88; display:flex; justify-content:center; pointer-events:none; }
.sub-item {
  position:absolute; bottom:0;
  background:rgba(15,23,42,0.95); color:#FFFFFF;
  font-size:37px; font-weight:700; line-height:1.38; text-align:center;
  padding:14px 28px; border-radius:22px;
  border:3.5px solid rgba(255,255,255,0.22);
  box-shadow:0 10px 26px rgba(0,0,0,0.44);
  max-width:990px; opacity:0;
}
.en-inline { direction:ltr; unicode-bidi:isolate; display:inline-block; font-family:'Andika',sans-serif; font-weight:700; color:#FACC15; margin:0 4px; }
.fa-hi { color:#FACC15; font-weight:900; }

/* Scene Headers */
.kicker {
  position:absolute; top:102px; left:50%; transform:translateX(-50%);
  background:#FACC15; color:#111111; font-size:33px; font-weight:900;
  padding:10px 34px; border-radius:999px; border:4px solid #111111;
  box-shadow:0 6px 0 #111111; white-space:nowrap;
  display:inline-flex; align-items:center; gap:10px; z-index:10;
}
.headline {
  position:absolute; top:180px; left:30px; right:30px; text-align:center;
  color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:80px; line-height:1.12;
  text-shadow:0 7px 0 #111111, 0 14px 26px rgba(0,0,0,0.42); z-index:10;
}

/* Balanced Content Band between Headline (y~285) and Subtitles (y~1485) */
.content-band {
  position:absolute; top:298px; bottom:435px; left:44px; right:44px;
  display:flex; flex-direction:column; align-items:center; justify-content:center; gap:24px;
  z-index:10;
}

/* Comic-Editorial Cards & Tabs */
.card {
  position:relative; background:#FFFFFF; border:6px solid #111111; border-radius:30px;
  box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.34);
}
.card-tab {
  position:absolute; top:-26px; right:28px; z-index:15;
  padding:6px 26px; border-radius:16px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111; font-size:27px; font-weight:900;
  background:#0F172A; color:#FFFFFF; white-space:nowrap;
}
.callout-bubble {
  padding:12px 32px; border-radius:999px; border:4.5px solid #111111;
  box-shadow:0 7px 0 #111111; font-size:33px; font-weight:900; color:#111111;
  background:#FEF08A; display:inline-flex; align-items:center; gap:12px;
}
.map-pill {
  padding:10px 26px; border-radius:999px; border:4.5px solid #111111;
  box-shadow:0 6px 0 #111111; font-size:31px; font-weight:900;
  background:#FEF9C3; color:#111111; display:inline-flex; align-items:center; gap:10px;
  opacity:0; flex-wrap:nowrap; white-space:nowrap;
}
.wh-need {
  background:#16A34A; color:#FFFFFF; border:3px solid #111111;
  border-radius:999px; padding:2px 14px; font-size:26px; font-weight:900;
}
.vocab-pill {
  padding:8px 22px; border-radius:999px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111; font-size:28px; font-weight:900;
  background:#E0F2FE; color:#0F172A; display:inline-flex; align-items:center; gap:8px;
  opacity:0; white-space:nowrap;
}

/* Locked Word-Token System */
.ltr { direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; display:inline-block; }
.ltr-row { direction:ltr; unicode-bidi:isolate; display:flex; align-items:center; justify-content:center; gap:11px; flex-wrap:nowrap; }
.wblock {
  position:relative; direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:44px;
  display:inline-flex; align-items:center; justify-content:center;
  padding:10px 18px; border-radius:18px; border:5px solid #111111;
  box-shadow:0 7px 0 #111111; white-space:nowrap; transform-origin:center center;
}
.wblock.sm { font-size:36px; padding:7px 14px; border-width:4px; box-shadow:0 5px 0 #111111; }
.wblock.xs { font-size:33px; padding:6px 12px; border-width:4px; box-shadow:0 5px 0 #111111; }
.wblock.lg { font-size:52px; padding:12px 22px; }
.wb-subj { background:#111827; color:#FFFFFF; }
.wb-be   { background:#38BDF8; color:#0F172A; }
.wb-wh   { background:#7C3AED; color:#FFFFFF; }
.wb-ing  { background:#FACC15; color:#111111; }
.wb-obj  { background:#F1F5F9; color:#0F172A; }
.wb-bad  { background:#EF4444; color:#FFFFFF; }
.wb-ok   { background:#16A34A; color:#FFFFFF; }
.wb-q    { background:#16A34A; color:#FFFFFF; }

.ing-hi {
  background:#FFFFFF; color:#111111; border:3.5px solid #111111;
  border-radius:11px; padding:0 8px; margin-left:4px; display:inline-block;
}

/* Spotlight Formula Labels */
.spot-col { display:flex; flex-direction:column; align-items:center; gap:10px; }
.spot-lbl {
  font-family:'Vazirmatn',sans-serif; font-size:27px; font-weight:900;
  color:#0F172A; background:#F1F5F9; border:3px solid #111111;
  padding:4px 14px; border-radius:12px; white-space:nowrap;
}

/* V2 Word-by-Word Answer Columns & Numbered Order Labels */
.ans-row {
  direction:ltr; unicode-bidi:isolate;
  display:flex; align-items:flex-start; justify-content:center; gap:12px; flex-wrap:nowrap;
  width:100%; padding-top:12px; border-top:3px dashed #CBD5E1;
}
.ans-col {
  display:flex; flex-direction:column; align-items:center; gap:8px;
  opacity:0;
}
.ans-lbl {
  font-family:'Vazirmatn',sans-serif; font-size:20px; font-weight:900;
  color:#0F172A; background:#F1F5F9; border:3px solid #111111;
  border-radius:10px; padding:2px 10px; white-space:nowrap;
  direction:rtl; unicode-bidi:isolate;
  box-shadow:0 3px 0 #111111;
}
.ans-lbl.c-subj { background:#E2E8F0; color:#0F172A; }
.ans-lbl.c-be   { background:#E0F2FE; color:#0369A1; }
.ans-lbl.c-ing  { background:#FEF9C3; color:#92400E; }
.ans-lbl.c-ans  { background:#DCFCE7; color:#15803D; }
.ans-lbl.c-copy { background:#F3E8FF; color:#581C87; }

/* Animated Diagonal Strike SVG (strictly for grammatical errors) */
.pen-strike {
  position:absolute; inset:-8px; width:calc(100% + 16px); height:calc(100% + 16px);
  pointer-events:none; overflow:visible; z-index:16;
}
.pen-path {
  fill:none; stroke:#EF4444; stroke-width:7; stroke-linecap:round;
  filter:drop-shadow(0 2px 0 #111111);
}
.pen-path.on-red { stroke:#FACC15; stroke-width:6.5; }

/* Stickers & Speech Bubbles */
.sticker-wrap { position:relative; display:flex; flex-direction:column; align-items:center; }
.sticker-img { width:360px; height:360px; object-fit:contain; filter:drop-shadow(0 18px 24px rgba(0,0,0,0.38)); }
.sticker-img.hook { width:420px; height:420px; }
.sticker-img.duo  { width:260px; height:260px; }
.sticker-img.trap { width:290px; height:290px; }
.sticker-img.quiz { width:310px; height:310px; }
.sticker-shadow { width:220px; height:22px; border-radius:50%; background:rgba(0,0,0,0.28); margin-top:-12px; filter:blur(4px); }

.speech-bubble {
  background:#FFFFFF; color:#111111; border:4.5px solid #111111;
  box-shadow:0 7px 0 #111111; border-radius:22px;
  padding:9px 22px; font-size:30px; font-weight:900; white-space:nowrap;
  opacity:0;
}

/* Duo Header (breaks layout fatigue) */
.duo-header {
  width:100%; display:flex; align-items:center; justify-content:center; gap:20px;
}
.duo-side { display:flex; flex-direction:column; align-items:flex-start; gap:12px; }

/* Cheat Sheet Rows */
.cs-row {
  width:100%; background:#FFFFFF; border:5.5px solid #111111; border-radius:26px;
  box-shadow:0 10px 0 #111111; padding:22px 24px;
  display:flex; align-items:center; gap:18px; opacity:0;
}
.cs-num {
  width:64px; height:64px; flex-shrink:0; border-radius:18px;
  background:#FACC15; color:#111111; border:4px solid #111111; box-shadow:0 5px 0 #111111;
  display:flex; align-items:center; justify-content:center;
  font-size:36px; font-weight:900;
}
.cs-body { display:flex; flex-direction:column; gap:6px; flex:1; }
.cs-title { font-size:32px; font-weight:900; color:#0F172A; }
.cs-sub   { font-size:27px; font-weight:700; color:#475569; }

/* Comment Challenge Options */
.q-opt {
  width:100%; background:#FFFFFF; border:5px solid #111111; border-radius:22px;
  box-shadow:0 8px 0 #111111; padding:16px 24px;
  display:flex; align-items:center; gap:18px; direction:ltr; opacity:0;
}
.q-letter {
  width:52px; height:52px; border-radius:14px; background:#FACC15; color:#111111;
  border:4px solid #111111; display:inline-flex; align-items:center; justify-content:center;
  font-family:'Andika',sans-serif; font-size:34px; font-weight:700; flex-shrink:0;
}
.q-txt { font-family:'Andika',sans-serif; font-size:44px; font-weight:700; color:#111111; }
.challenge-box {
  background:#0F172A; border:5px solid #111111; border-radius:26px;
  box-shadow:0 10px 0 #111111; display:flex; flex-direction:column; align-items:center; text-align:center;
  opacity:0;
}

/* Visual Storytelling Connectors */
.qa-bridge {
  display: inline-flex; align-items: center; gap: 10px;
  background: #F3E8FF; border: 3.5px solid #111111; border-radius: 999px;
  padding: 4px 20px; font-family: 'Vazirmatn', sans-serif; font-size: 25px; font-weight: 900;
  color: #581C87; box-shadow: 0 4px 0 #111111; opacity: 0;
  direction: ltr; unicode-bidi: isolate;
}
.qa-bridge .wh-tok { font-family: 'Andika', sans-serif; font-weight: 700; color: #7C3AED; }
.qa-bridge .arr { color: #16A34A; font-weight: 900; }
.qa-bridge .ans-chip { color: #15803D; direction: rtl; unicode-bidi: isolate; }
.seat-arc-svg {
  position: absolute; top: -54px; left: 50%; transform: translateX(-50%);
  width: 120px; height: 54px; pointer-events: none; overflow: visible; z-index: 12;
}
.seat-arc-path {
  fill: none; stroke: #7C3AED; stroke-width: 5.5; stroke-linecap: round;
  opacity: 0;
}
.cs-stack {
  position: relative; width: 100%; display: flex; flex-direction: column; gap: 24px;
}
.cs-spine {
  position: absolute; right: 54px; top: 46px; bottom: 46px; width: 6px;
  background: repeating-linear-gradient(to bottom, #FACC15 0 12px, transparent 12px 22px);
  z-index: 0; opacity: 0.75; border-radius: 3px;
}
.cs-row { position: relative; z-index: 1; }

/* === COMIC V2: SPIDER-VERSE POP-ART UPGRADE === */
.comic-speed-ring {
  position:absolute; inset:0; pointer-events:none; z-index:2; opacity:0.26;
  background:repeating-conic-gradient(
    from 0deg at 50% 45%,
    rgba(255,255,255,0.85) 0deg 1.1deg,
    transparent 1.1deg 5.5deg,
    rgba(250,204,21,0.75) 5.5deg 6.3deg,
    transparent 6.3deg 11deg
  );
  -webkit-mask-image:radial-gradient(ellipse at 50% 45%, transparent 46%, rgba(0,0,0,0.9) 76%, #000 100%);
  mask-image:radial-gradient(ellipse at 50% 45%, transparent 46%, rgba(0,0,0,0.9) 76%, #000 100%);
}
.comic-chroma-dots {
  position:absolute; inset:-96px; pointer-events:none; opacity:0.28;
  background-image:
    radial-gradient(circle, rgba(56,189,248,0.65) 4px, transparent 4.6px),
    radial-gradient(circle, rgba(244,63,94,0.65) 4px, transparent 4.6px);
  background-size:34px 34px, 34px 34px;
  background-position:0 0, 5px 5px;
  -webkit-mask-image:radial-gradient(ellipse at 50% 46%, transparent 34%, rgba(0,0,0,0.95) 86%);
  mask-image:radial-gradient(ellipse at 50% 46%, transparent 34%, rgba(0,0,0,0.95) 86%);
}
.comic-split-bg {
  position:absolute; inset:-120px; pointer-events:none; opacity:0.28;
  background:linear-gradient(112deg, rgba(250,204,21,0.22) 0% 49.4%, #111111 49.4% 50.2%, rgba(56,189,248,0.22) 50.2% 100%);
}
.comic-bg-glyph {
  position:absolute; pointer-events:none; z-index:2;
  font-family:'Andika',sans-serif; font-weight:700;
  color:rgba(255,255,255,0.11);
  -webkit-text-stroke:4px rgba(17,17,17,0.16);
  user-select:none;
}
.comic-world-svg {
  position:absolute; left:0; right:0; bottom:246px; width:1080px; height:320px;
  pointer-events:none; z-index:2; opacity:0.26;
}
.comic-sfx-burst {
  position:absolute; z-index:24; pointer-events:none;
  display:flex; align-items:center; justify-content:center;
  filter:drop-shadow(5px 7px 0 #111111);
}
.comic-sfx-txt {
  position:absolute; font-family:'Lalezar',sans-serif;
  color:#111111; text-align:center; line-height:1;
  text-shadow:0 2px 0 rgba(255,255,255,0.65);
}
.comic-chevrons {
  position:absolute; pointer-events:none; z-index:3; opacity:0.24;
  font-family:'Andika',sans-serif; font-weight:700; font-size:64px;
  letter-spacing:-8px; color:#FACC15;
  -webkit-text-stroke:3px #111111;
}

/* Corner Sparkles */
.sparkle { position:absolute; pointer-events:none; z-index:4; }
</style>
</head>
<body>
<div id="stage" data-composition-id="prospect9-l2-p17-wh" data-start="0" data-duration="191.47" data-width="1080" data-height="1920">
  <div id="camera-rig">

    <!-- ===================== SCENE 1: STUDIO POSTER DOUBLE-TRAP HOOK (0 -> 11.96s) ===================== -->
    <section class="scene bg-hazard" id="s1">
      <div class="comic-burst gold"></div>
      <div class="comic-benday drift-layer"></div>
      <div class="hk-bloom"></div>
      <div class="hk-sheen"></div>
      <div class="tex-vignette"></div>
      <div class="comic-split-bg"></div>
      <div class="comic-speed-ring"></div>
      <div class="comic-bg-glyph" style="top:340px; left:28px; font-size:210px; transform:rotate(-16deg);">?</div>
      <div class="comic-bg-glyph" style="bottom:360px; right:36px; font-size:220px; transform:rotate(14deg);">!</div>
      <div class="comic-frame"></div>
      <div class="comic-sfx-burst" id="s1-boom" style="top:1035px; right:58px; width:190px; height:190px; transform:rotate(10deg); opacity:0;">
        <svg viewBox="0 0 200 200" width="190" height="190"><polygon points="100,6 120,44 162,24 152,66 194,78 160,108 186,144 142,146 144,190 106,162 78,194 72,150 28,162 48,120 10,102 48,80 26,38 70,52 78,10" fill="#FACC15" stroke="#111111" stroke-width="8" stroke-linejoin="round"/></svg>
        <span class="comic-sfx-txt" style="font-size:44px; transform:rotate(-6deg);">شوکه شدی؟</span>
      </div>
      <svg class="comic-doodle" style="top:195px; left:46px; transform:rotate(-14deg);" width="68" height="82" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#FACC15" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="top:210px; right:48px; transform:rotate(16deg);" width="60" height="74" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#38BDF8" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>
      <div class="hazard-tape" style="top:11px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>

      <svg class="sparkle" style="top:310px; left:68px;" width="42" height="42" viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="#FDE047"/></svg>
      <svg class="sparkle" style="top:960px; right:76px;" width="48" height="48" viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="#FDE047"/></svg>
      <svg class="sparkle" style="top:1120px; left:88px;" width="34" height="34" viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="#FEF08A"/></svg>

      <div class="kicker">
        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
        <span>تله امتحانی پایه نهم</span>
      </div>
      <h1 class="headline">کدوم سوال <span style="color:#FDE047;">درسته؟</span></h1>

      <div class="content-band" style="gap:30px;">
        <div class="card" style="width:100%; padding:38px 24px 44px 24px; display:flex; flex-direction:column; align-items:center; gap:24px;">
          <div class="card-tab" style="background:#111827; color:#FACC15;">سوال برگه امتحان</div>
          <div style="font-size:36px; font-weight:900; color:#0F172A; text-align:center;">
            سارا الان داره چی بازی می‌کنه؟
          </div>

          <div style="position:relative; width:100%; display:flex; flex-direction:row; align-items:center; justify-content:center; gap:24px; direction:ltr;">
            <div id="hk-opt-a" style="position:relative; flex:1; padding:18px 12px; border-radius:22px; background:#FFFFFF; border:5px solid #111111; box-shadow:0 7px 0 #111111; display:flex; align-items:center; justify-content:center; gap:10px;">
              <span style="width:44px;height:44px;flex-shrink:0;border-radius:12px;background:#38BDF8;color:#0F172A;border:3.5px solid #111111;display:inline-flex;align-items:center;justify-content:center;font-family:'Andika',sans-serif;font-size:28px;font-weight:700;">A</span>
              <span class="ltr" style="font-size:34px;color:#111111;">What she is playing?</span>
              <svg class="pen-strike" viewBox="0 0 380 90"><path id="hk-pen-a" class="pen-path" style="stroke-width:6.5;opacity:0.92;" d="M 16 76 L 364 14"/></svg>
            </div>

            <div class="hk-vs-badge">یا</div>

            <div id="hk-opt-b" style="position:relative; flex:1; padding:18px 12px; border-radius:22px; background:#FFFFFF; border:5px solid #111111; box-shadow:0 7px 0 #111111; display:flex; align-items:center; justify-content:center; gap:10px;">
              <span style="width:44px;height:44px;flex-shrink:0;border-radius:12px;background:#FACC15;color:#111111;border:3.5px solid #111111;display:inline-flex;align-items:center;justify-content:center;font-family:'Andika',sans-serif;font-size:28px;font-weight:700;">B</span>
              <span class="ltr" style="font-size:34px;color:#111111;">What is she play?</span>
              <svg class="pen-strike" viewBox="0 0 380 90"><path id="hk-pen-b" class="pen-path" style="stroke-width:6.5;opacity:0.92;" d="M 16 76 L 364 14"/></svg>
            </div>
          </div>

          <div id="hk-both-wrong" style="position:absolute; bottom:-30px; left:50%; transform:translateX(-50%) rotate(-3deg); background:linear-gradient(135deg,#F43F5E 0%,#DC2626 100%); color:#FFFFFF; border:5px solid #111111; box-shadow:0 9px 0 #111111; border-radius:22px; padding:10px 40px; font-size:40px; font-weight:900; white-space:nowrap; opacity:0; z-index:25;">
            هر دوتاش غلطه!
          </div>
        </div>

        <div class="callout-bubble" id="hk-callout" style="margin-top:16px; background:linear-gradient(135deg,#FEF08A 0%,#FACC15 100%);">
          <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
          <span id="hk-callout-txt">سریع یکی رو انتخاب کن...</span>
        </div>

        <div class="hk-halo">
          <div class="hk-halo-ring"></div>
          <img class="sticker-img hook live-st" src="assets/stickers/wh_hook_girl.png" alt="دانش‌آموز متفکر">
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 2: RECALL SPOTLIGHT + PHYSICAL WH INSERTION (11.96 -> 41.50s) ===================== -->
    <section class="scene bg-teal" id="s2">
      <div class="comic-slash"></div>
      <div class="tex-grid drift-layer"></div>
      <div class="comic-chroma-dots"></div>
      <div class="comic-bg-glyph" style="bottom:330px; left:36px; font-size:210px; transform:rotate(-10deg);">Wh</div>
      <div class="comic-chevrons" style="top:310px; right:42px; transform:rotate(-8deg);">&gt;&gt;&gt;</div>
      <div class="comic-benday"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:196px; left:52px; transform:rotate(-12deg);" width="64" height="64" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="top:215px; right:58px; transform:rotate(18deg);" width="48" height="48" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#F472B6" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>

      <div class="kicker">قدم اول • فرمول اصلی</div>
      <h1 class="headline">کلمه پرسشی جلو میاد</h1>

      <div class="content-band" style="gap:24px;">
        <div class="card" style="width:100%; padding:44px 24px 34px 24px; display:flex; flex-direction:column; align-items:center; gap:26px;">
          <div class="card-tab" id="s2-tab" style="background:#0F766E; color:#FFFFFF;">سوال Yes / No (ویدیوی قبل)</div>

          <div class="ltr-row" id="s2-row" style="gap:12px; align-items:flex-start;">
            <div class="spot-col" id="s2-col-wh" style="opacity:0; width:0; overflow:hidden;">
              <span class="wblock wb-wh" id="s2-wh">What</span>
              <span class="spot-lbl" style="background:#F3E8FF; color:#581C87;">کلمه پرسشی</span>
            </div>
            <div class="spot-col" id="s2-col-be">
              <span class="wblock wb-be" id="s2-be">Is</span>
              <span class="spot-lbl" id="s2-lbl-be">فعل کمکی</span>
            </div>
            <div class="spot-col" id="s2-col-subj">
              <span class="wblock wb-subj" id="s2-subj">she</span>
              <span class="spot-lbl" id="s2-lbl-subj">فاعل</span>
            </div>
            <div class="spot-col" id="s2-col-ing">
              <span class="wblock wb-ing" id="s2-ing">play<span class="ing-hi">ing</span></span>
              <span class="spot-lbl" id="s2-lbl-ing" dir="rtl" style="unicode-bidi:isolate;">فعلِ <bdi dir="ltr">ing</bdi>‌دار</span>
            </div>
            <div class="spot-col" id="s2-col-q">
              <span class="wblock wb-q" id="s2-q">?</span>
              <span class="spot-lbl" style="opacity:0;">?</span>
            </div>
          </div>

          <div id="s2-formula-pill" style="background:#FEF9C3; border:4px solid #111111; border-radius:20px; padding:12px 24px; font-size:29px; font-weight:900; color:#111111; display:inline-flex; flex-direction:row; align-items:center; justify-content:center; gap:10px; direction:ltr; opacity:0;">
            <span style="font-family:'Andika',sans-serif; color:#7C3AED;">Wh</span>
            <span>+</span>
            <span style="font-family:'Andika',sans-serif; color:#0284C7;">am / is / are</span>
            <span>+</span>
            <span dir="rtl" style="unicode-bidi:isolate;">فاعل</span>
            <span>+</span>
            <span dir="rtl" style="unicode-bidi:isolate;">فعلِ <bdi dir="ltr" style="font-family:'Andika',sans-serif; color:#D97706;">ing</bdi>‌دار</span>
            <span>+</span>
            <span style="font-family:'Andika',sans-serif; color:#16A34A;">?</span>
          </div>
        </div>

        <div style="width:100%; display:flex; flex-direction:column; gap:18px;">
          <div class="card" id="s2-err1" style="width:100%; padding:18px 24px; background:#FEF2F2; display:flex; align-items:center; justify-content:space-between; gap:16px; opacity:0;">
            <span class="wblock wb-bad sm">What she is playing?
              <svg class="pen-strike" viewBox="0 0 320 75"><path id="s2-pen1" class="pen-path on-red" d="M 10 64 L 310 12"/></svg>
            </span>
            <span style="font-size:30px; font-weight:900; color:#991B1B; text-align:right;">جای <span class="ltr" style="color:#111;">is</span> و <span class="ltr" style="color:#111;">she</span> برعکسه!</span>
          </div>

          <div class="card" id="s2-err2" style="width:100%; padding:18px 24px; background:#FEF2F2; display:flex; align-items:center; justify-content:space-between; gap:16px; opacity:0;">
            <span class="wblock wb-bad sm">What is she play?
              <svg class="pen-strike" viewBox="0 0 300 75"><path id="s2-pen2" class="pen-path on-red" d="M 10 64 L 290 12"/></svg>
            </span>
            <span style="font-size:30px; font-weight:900; color:#991B1B; text-align:right;"><span class="ltr" style="color:#111;">ing</span> هیچ‌وقت حذف نمی‌شه!</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 3A: WHAT EXAMPLE (41.50 -> 72.00s) — Word-by-Word Answer Build ===================== -->
    <section class="scene bg-blue" id="s3a">
      <div class="comic-burst"></div>
      <div class="comic-speed-ring" style="opacity:0.18;"></div>
      <div class="comic-benday drift-layer"></div>
      <div class="comic-bg-glyph" style="bottom:420px; left:40px; font-size:170px; transform:rotate(-12deg);">WHAT</div>
      <svg class="comic-world-svg" viewBox="0 0 1080 320" preserveAspectRatio="none">
        <path d="M 0 320 L 180 140 L 900 140 L 1080 320 Z" fill="rgba(255,255,255,0.22)" stroke="#111111" stroke-width="6"/>
        <line x1="540" y1="140" x2="540" y2="320" stroke="#111111" stroke-width="6" stroke-dasharray="18 14"/>
        <line x1="90" y1="230" x2="990" y2="230" stroke="#FFFFFF" stroke-width="6"/>
        <circle cx="880" cy="90" r="34" fill="#FACC15" stroke="#111111" stroke-width="6"/>
      </svg>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:200px; left:56px; transform:rotate(-15deg);" width="62" height="62" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="bottom:390px; left:54px; transform:rotate(12deg);" width="52" height="64" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#4ADE80" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>

      <div class="kicker">مثال کتاب درسی • What</div>
      <h1 class="headline">چی یا چه کاری؟</h1>

      <div class="content-band" style="gap:20px;">
        <div class="map-pill" id="s3a-map">
          <span class="ltr" style="color:#7C3AED; font-size:36px;">What</span>
          <span>= چی</span>
          <span style="color:#16A34A; font-weight:900;">⬅</span>
          <span class="wh-need">جواب: چیز / کار</span>
        </div>

        <div class="card" style="width:100%; padding:42px 22px 28px 22px; display:flex; flex-direction:column; align-items:center; gap:16px;">
          <div class="card-tab" id="s3a-tab" style="background:#7C3AED; color:#FFFFFF;">سوال با What</div>

          <!-- Question Row -->
          <div class="ltr-row" id="s3a-qrow">
            <span class="wblock wb-wh">What</span>
            <span class="wblock wb-be">is</span>
            <span class="wblock wb-subj">she</span>
            <span class="wblock wb-ing">play<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q">?</span>
          </div>

          <div class="qa-bridge" id="s3a-bridge">
            <span class="wh-tok">What</span><span class="arr">➔</span><span class="ans-chip">چیز / کار</span>
          </div>

          <!-- V2 Word-by-Word Answer Row with Numbered Order Badges -->
          <div class="ans-row" id="s3a-arow">
            <div class="ans-col" id="s3a-a1">
              <span class="wblock wb-subj sm">She</span>
              <span class="ans-lbl c-subj">۱. فاعل</span>
            </div>
            <div class="ans-col" id="s3a-a2">
              <span class="wblock wb-be sm">is</span>
              <span class="ans-lbl c-be">۲. فعل کمکی</span>
            </div>
            <div class="ans-col" id="s3a-a3">
              <span class="wblock wb-ing sm">play<span class="ing-hi">ing</span></span>
              <span class="ans-lbl c-ing">۳. فعلِ <bdi dir="ltr">ing</bdi>‌دار</span>
            </div>
            <div class="ans-col" id="s3a-a4">
              <span class="wblock wb-ok sm">tennis.</span>
              <span class="ans-lbl c-ans">۴. چیز / کار</span>
            </div>
          </div>
        </div>

        <div style="display:flex; align-items:center; justify-content:center; gap:20px;">
          <div class="sticker-wrap">
            <img class="sticker-img live-st" src="assets/stickers/wh_girl_tennis.png" alt="دختر در حال تنیس">
            <div class="sticker-shadow"></div>
          </div>
          <div class="speech-bubble" id="s3a-bub">تنیس بازی می‌کنه!</div>
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 3B: WHERE EXAMPLE (72.00 -> 96.85s) — Duo-Header + Word-by-Word ===================== -->
    <section class="scene bg-indigo" id="s3b">
      <div class="comic-slash"></div>
      <div class="comic-chroma-dots" style="opacity:0.22;"></div>
      <div class="comic-benday drift-layer"></div>
      <div class="comic-bg-glyph" style="top:310px; left:30px; font-size:150px; transform:rotate(-10deg);">WHERE</div>
      <svg class="comic-world-svg" viewBox="0 0 1080 320" preserveAspectRatio="none">
        <path d="M 0 320 L 0 210 Q 160 150 320 210 T 680 195 T 1080 215 L 1080 320 Z" fill="rgba(17,17,17,0.32)" stroke="#111111" stroke-width="5"/>
        <path d="M 760 205 C 760 140 840 140 840 205 Z" fill="#FACC15" stroke="#111111" stroke-width="5"/>
        <rect x="855" y="135" width="16" height="75" rx="6" fill="#FFFFFF" stroke="#111111" stroke-width="4"/>
        <rect x="730" y="135" width="16" height="75" rx="6" fill="#FFFFFF" stroke="#111111" stroke-width="4"/>
        <path d="M 90 190 Q 380 40 780 130" fill="none" stroke="#FACC15" stroke-width="6" stroke-dasharray="16 14" stroke-linecap="round"/>
      </svg>
      <div class="tex-ripples">
        <div class="rc" style="width:460px;height:460px;"></div>
        <div class="rc rc-dash" style="width:760px;height:760px;"></div>
        <div class="rc" style="width:1080px;height:1080px;"></div>
      </div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:198px; right:52px; transform:rotate(14deg);" width="58" height="58" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>

      <div class="kicker">مثال کتاب درسی • Where</div>
      <h1 class="headline">کجا دارن میرن؟</h1>

      <div class="content-band" style="gap:18px;">
        <div class="duo-header">
          <img class="sticker-img duo live-st" src="assets/stickers/wh_friends_travel.png" alt="دو دوست مسافر">
          <div class="duo-side">
            <div class="map-pill" id="s3b-map" style="font-size:29px; padding:9px 22px;">
              <span class="ltr" style="color:#7C3AED; font-size:34px;">Where</span>
              <span>= کجا</span>
              <span style="color:#16A34A; font-weight:900;">⬅</span>
              <span class="wh-need">جواب: مکان</span>
            </div>
            <div class="speech-bubble" id="s3b-bub">به سمت شیراز</div>
          </div>
        </div>

        <div class="card" style="width:100%; padding:40px 20px 26px 20px; display:flex; flex-direction:column; align-items:center; gap:15px;">
          <div class="card-tab" id="s3b-tab" style="background:#7C3AED; color:#FFFFFF;">سوال با Where</div>

          <div class="ltr-row" id="s3b-qrow">
            <span class="wblock wb-wh">Where</span>
            <span class="wblock wb-be">are</span>
            <span class="wblock wb-subj">they</span>
            <span class="wblock wb-ing">go<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q">?</span>
          </div>

          <div class="qa-bridge" id="s3b-bridge">
            <span class="wh-tok">Where</span><span class="arr">➔</span><span class="ans-chip">مکان</span>
          </div>

          <div class="ans-row" id="s3b-arow">
            <div class="ans-col" id="s3b-a1">
              <span class="wblock wb-subj sm">They</span>
              <span class="ans-lbl c-subj">۱. فاعل</span>
            </div>
            <div class="ans-col" id="s3b-a2">
              <span class="wblock wb-be sm">are</span>
              <span class="ans-lbl c-be">۲. فعل کمکی</span>
            </div>
            <div class="ans-col" id="s3b-a3">
              <span class="wblock wb-ing sm">go<span class="ing-hi">ing</span></span>
              <span class="ans-lbl c-ing">۳. فعلِ <bdi dir="ltr">ing</bdi>‌دار</span>
            </div>
            <div class="ans-col" id="s3b-a4">
              <span class="wblock wb-ok sm">to Shiraz.</span>
              <span class="ans-lbl c-ans">۴. مکان</span>
            </div>
          </div>
        </div>

        <div class="card" id="s3b-warn" style="width:100%; padding:15px 22px; background:#FEF2F2; display:flex; align-items:center; justify-content:space-between; gap:16px; opacity:0;">
          <span class="wblock wb-bad sm">Yes, they are.
            <svg class="pen-strike" viewBox="0 0 240 70"><path id="s3b-pen" class="pen-path on-red" d="M 10 60 L 230 12"/></svg>
          </span>
          <span style="font-size:29px; font-weight:900; color:#991B1B; text-align:right;">جواب <span class="ltr" style="color:#111;">Wh</span> با <span class="ltr" style="color:#111;">Yes / No</span> نیست!</span>
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 3C: HOW EXAMPLE (96.85 -> 118.66s) — Word-by-Word + Vocab ===================== -->
    <section class="scene bg-orange" id="s3c">
      <div class="tex-bands drift-layer"></div>
      <div class="comic-speed-ring" style="opacity:0.20;"></div>
      <div class="comic-benday"></div>
      <div class="comic-bg-glyph" style="bottom:430px; right:36px; font-size:185px; transform:rotate(10deg);">HOW</div>
      <svg class="comic-world-svg" viewBox="0 0 1080 320" preserveAspectRatio="none">
        <path d="M 0 320 L 380 170 L 700 170 L 1080 320 Z" fill="rgba(17,17,17,0.28)" stroke="#111111" stroke-width="5"/>
        <line x1="220" y1="240" x2="860" y2="240" stroke="#FACC15" stroke-width="8"/>
        <line x1="120" y1="285" x2="960" y2="285" stroke="#FACC15" stroke-width="10"/>
      </svg>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:196px; left:52px; transform:rotate(-16deg);" width="58" height="70" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#FEF08A" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="bottom:495px; right:58px; transform:rotate(14deg);" width="56" height="56" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#38BDF8" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>

      <div class="kicker">مثال کتاب درسی • How</div>
      <h1 class="headline">چطوری سفر میکنه؟</h1>

      <div class="content-band" style="gap:18px;">
        <div style="display:flex; align-items:center; gap:12px; flex-wrap:wrap; justify-content:center;">
          <div class="map-pill" id="s3c-map" style="font-size:28px; padding:8px 20px;">
            <span class="ltr" style="color:#7C3AED; font-size:33px;">How</span>
            <span>= چطوری</span>
            <span style="color:#16A34A; font-weight:900;">⬅</span>
            <span class="wh-need" style="font-size:24px;">جواب: روش / وسیله</span>
          </div>
          <div class="vocab-pill" id="s3c-voc">
            <span class="ltr" style="color:#0369A1;">travel</span>
            <span>=</span>
            <span>سفر کردن</span>
          </div>
        </div>

        <div class="card" style="width:100%; padding:40px 20px 26px 20px; display:flex; flex-direction:column; align-items:center; gap:15px;">
          <div class="card-tab" id="s3c-tab" style="background:#7C3AED; color:#FFFFFF;">سوال با How</div>

          <div class="ltr-row" id="s3c-qrow">
            <span class="wblock wb-wh">How</span>
            <span class="wblock wb-be">is</span>
            <span class="wblock wb-subj">he</span>
            <span class="wblock wb-ing">travel<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q">?</span>
          </div>

          <div class="qa-bridge" id="s3c-bridge">
            <span class="wh-tok">How</span><span class="arr">➔</span><span class="ans-chip">روش / وسیله</span>
          </div>

          <div class="ans-row" id="s3c-arow">
            <div class="ans-col" id="s3c-a1">
              <span class="wblock wb-subj sm">He</span>
              <span class="ans-lbl c-subj">۱. فاعل</span>
            </div>
            <div class="ans-col" id="s3c-a2">
              <span class="wblock wb-be sm">is</span>
              <span class="ans-lbl c-be">۲. فعل کمکی</span>
            </div>
            <div class="ans-col" id="s3c-a3">
              <span class="wblock wb-ing sm">travel<span class="ing-hi">ing</span></span>
              <span class="ans-lbl c-ing">۳. فعلِ <bdi dir="ltr">ing</bdi>‌دار</span>
            </div>
            <div class="ans-col" id="s3c-a4">
              <span class="wblock wb-ok sm">by train.</span>
              <span class="ans-lbl c-ans">۴. روش / وسیله</span>
            </div>
          </div>
        </div>

        <div style="display:flex; align-items:center; justify-content:center; gap:20px;">
          <div class="sticker-wrap">
            <img class="sticker-img live-st" style="width:350px;height:350px;" src="assets/stickers/wh_boy_train.png" alt="پسر کنار قطار">
            <div class="sticker-shadow"></div>
          </div>
          <div class="speech-bubble" id="s3c-bub">با قطار!</div>
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 4: BIG EXAM TRAP — WHO (118.66 -> 155.42s) — Swap + Word-by-Word Answer ===================== -->
    <section class="scene bg-alert" id="s4">
      <div class="comic-burst crimson"></div>
      <div class="comic-speed-ring" style="opacity:0.24;"></div>
      <div class="comic-chroma-dots" style="opacity:0.34;"></div>
      <div class="comic-benday drift-layer"></div>
      <div class="comic-bg-glyph" style="bottom:420px; left:36px; font-size:195px; transform:rotate(-12deg);">WHO</div>
      <div class="comic-sfx-burst" id="s4-boom" style="bottom:430px; right:44px; width:168px; height:168px; transform:rotate(11deg); opacity:0;">
        <svg viewBox="0 0 200 200" width="168" height="168"><polygon points="100,6 120,44 162,24 152,66 194,78 160,108 186,144 142,146 144,190 106,162 78,194 72,150 28,162 48,120 10,102 48,80 26,38 70,52 78,10" fill="#F43F5E" stroke="#111111" stroke-width="8" stroke-linejoin="round"/></svg>
        <span class="comic-sfx-txt" style="font-size:42px; color:#FFFFFF; text-shadow:0 3px 0 #111111; transform:rotate(-6deg);">تله مهم!</span>
      </div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:196px; left:50px; transform:rotate(-15deg);" width="60" height="72" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#FACC15" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="top:206px; right:50px; transform:rotate(15deg);" width="60" height="72" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#F43F5E" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>
      <div class="hazard-tape" style="top:11px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>

      <div class="kicker" style="background:#F43F5E; color:#FFFFFF;">
        <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
        <span>بزرگ‌ترین تله امتحانی</span>
      </div>
      <h1 class="headline">سوال با <span class="ltr" style="color:#FACC15; font-size:78px;">Who</span> (چه کسی)</h1>

      <div class="content-band" style="gap:15px;">
        <div style="display:flex; align-items:center; gap:12px; flex-wrap:wrap; justify-content:center;">
          <div class="map-pill" id="s4-map" style="font-size:27px; padding:7px 18px;">
            <span class="ltr" style="color:#7C3AED; font-size:32px;">Who</span>
            <span>= چه کسی</span>
            <span style="color:#16A34A; font-weight:900;">⬅</span>
            <span class="wh-need" style="font-size:23px;">جواب: شخص</span>
          </div>
          <div class="vocab-pill" id="s4-voc" style="font-size:26px; padding:7px 18px;">
            <span class="ltr" style="color:#0369A1;">speak</span>
            <span>=</span>
            <span>صحبت کردن</span>
          </div>
        </div>

        <div class="card" style="width:100%; padding:54px 18px 22px 18px; display:flex; flex-direction:column; align-items:center; gap:13px;">
          <div class="card-tab" id="s4-tab" style="background:#111827; color:#FACC15;">جمله خبری</div>

          <!-- Statement / Question Row: Ali gently floats up, Who lands in its seat -->
          <div class="ltr-row" id="s4-row" style="gap:8px; position:relative;">
            <div style="position:relative; display:inline-flex; align-items:center; justify-content:center;">
              <svg class="seat-arc-svg" viewBox="0 0 120 54">
                <path id="s4-arc" class="seat-arc-path" d="M 16 44 C 24 8, 96 8, 104 42"/>
                <path id="s4-arc-head" class="seat-arc-path" d="M 94 34 L 104 43 L 111 31"/>
              </svg>
              <span class="wblock wb-subj xs" id="s4-ali">Ali</span>
              <span class="wblock wb-wh xs" id="s4-who" style="position:absolute; opacity:0;">Who</span>
            </div>
            <span class="wblock wb-be xs" id="s4-is">is</span>
            <span class="wblock wb-ing xs" id="s4-spk">speak<span class="ing-hi">ing</span></span>
            <span class="wblock wb-obj xs" id="s4-obj">to the teacher</span>
            <span class="wblock wb-q xs" id="s4-punct" style="background:#111827;">.</span>
          </div>

          <div class="qa-bridge" id="s4-bridge">
            <span class="wh-tok">Who</span><span class="arr">➔</span><span class="ans-chip">شخص (اسم آدم&#x200F;)</span>
          </div>

          <!-- V2 Word-by-Word Answer Row for Who -->
          <div class="ans-row" id="s4-arow" style="gap:10px; padding-top:10px;">
            <div class="ans-col" id="s4-a1">
              <span class="wblock wb-ok xs">Ali</span>
              <span class="ans-lbl c-ans" style="font-size:19px;">۱. شخص (جای <bdi dir="ltr">Who</bdi>)</span>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:8px;">
              <div class="ltr-row" style="gap:8px;">
                <span class="wblock wb-be xs" id="s4-a2" style="opacity:0;">is</span>
                <span class="wblock wb-ing xs" id="s4-a3" style="opacity:0;">speak<span class="ing-hi">ing</span></span>
                <span class="wblock wb-obj xs" id="s4-a4" style="opacity:0;">to the teacher.</span>
              </div>
              <span class="ans-lbl c-copy" id="s4-acopy-lbl" style="opacity:0; font-size:19px;">۲. بقیه جمله کپی می‌شه</span>
            </div>
          </div>
        </div>

        <!-- Trap card: Who + is ALWAYS (never Who are speaking?) -->
        <div class="card" id="s4-trap" style="width:100%; padding:13px 20px; background:#FEF2F2; display:flex; align-items:center; justify-content:space-between; gap:14px; opacity:0;">
          <span class="wblock wb-bad xs">Who are speaking?
            <svg class="pen-strike" viewBox="0 0 280 70"><path id="s4-pen" class="pen-path on-red" d="M 10 60 L 270 12"/></svg>
          </span>
          <span style="font-size:28px; font-weight:900; color:#991B1B; text-align:right;">بعد از <span class="ltr" style="color:#111;">Who</span> همیشه <span class="ltr" style="color:#0284C7;">is</span> میاد!</span>
        </div>

        <div class="sticker-wrap">
          <img class="sticker-img trap live-st" src="assets/stickers/wh_who_speaking.png" alt="صحبت با معلم">
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 5: SAVEABLE 3-STEP CHEAT SHEET (155.42 -> 174.66s) ===================== -->
    <section class="scene bg-green" id="s5">
      <div class="comic-slash"></div>
      <div class="tex-grid drift-layer"></div>
      <div class="comic-chroma-dots" style="opacity:0.22;"></div>
      <div class="comic-benday"></div>
      <div class="comic-bg-glyph" style="bottom:360px; right:44px; font-size:175px; transform:rotate(8deg);">SAVE</div>
      <div class="comic-chevrons" style="top:315px; right:46px; transform:rotate(-8deg);">&gt;&gt;&gt;</div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:198px; left:54px; transform:rotate(-14deg);" width="62" height="62" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="bottom:430px; left:58px; transform:rotate(16deg);" width="52" height="52" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#38BDF8" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>

      <div class="kicker">برگه تقلب شب امتحان</div>
      <h1 class="headline">این ۳ نکته رو سیو کن</h1>

      <div class="content-band" style="gap:24px;">
        <div class="cs-stack">
          <div class="cs-spine"></div>
        <div class="cs-row" id="cs-1">
          <div class="cs-num">۱</div>
          <div class="cs-body">
            <div class="cs-title" style="display:flex; flex-direction:row; align-items:center; justify-content:flex-end; gap:8px; direction:ltr; font-size:28px;">
              <span style="font-family:'Andika',sans-serif; color:#7C3AED;">Wh</span>
              <span>+</span>
              <span style="font-family:'Andika',sans-serif; color:#0284C7;">am / is / are</span>
              <span>+</span>
              <span dir="rtl" style="unicode-bidi:isolate;">فاعل</span>
              <span>+</span>
              <span dir="rtl" style="unicode-bidi:isolate;">فعلِ <bdi dir="ltr" style="font-family:'Andika',sans-serif; color:#D97706;">ing</bdi>‌دار</span>
              <span>+</span>
              <span style="font-family:'Andika',sans-serif; color:#16A34A;">?</span>
            </div>
            <div class="cs-sub">کلمه پرسشی جلو میاد و <span class="ltr" style="color:#0F172A;">ing</span> فعل سر جاش می‌مونه</div>
          </div>
        </div>

        <div class="cs-row" id="cs-2">
          <div class="cs-num">۲</div>
          <div class="cs-body">
            <div class="cs-title" style="display:flex; flex-direction:row; align-items:center; justify-content:flex-end; gap:8px; direction:ltr; font-size:29px;">
              <span style="font-family:'Andika',sans-serif; color:#7C3AED;">Who</span>
              <span>+</span>
              <span style="font-family:'Andika',sans-serif; color:#0284C7;">is</span>
              <span>+</span>
              <span dir="rtl" style="unicode-bidi:isolate;">فعلِ <bdi dir="ltr" style="font-family:'Andika',sans-serif; color:#D97706;">ing</bdi>‌دار</span>
              <span>+</span>
              <span style="font-family:'Andika',sans-serif; color:#16A34A;">?</span>
            </div>
            <div class="cs-sub">توی سوال با <span class="ltr" style="color:#7C3AED;">Who</span> فاعل نداریم و فعل کمکی همیشه <span class="ltr" style="color:#0284C7;">is</span> هست</div>
          </div>
        </div>

        <div class="cs-row" id="cs-3">
          <div class="cs-num">۳</div>
          <div class="cs-body">
            <div class="cs-title">جواب سوال‌های <span class="ltr" style="color:#7C3AED;">Wh</span> با <span class="ltr" style="color:#DC2626;">Yes / No</span> نیست</div>
            <div class="cs-sub">باید دقیقاً اطلاعات خواسته‌شده رو کامل بگی</div>
          </div>
        </div>
        </div>
      </div>
    </section>

    <!-- ===================== SCENE 6: MERGED 3-OPTION COMMENT CHALLENGE (174.66 -> 191.47s) ===================== -->
    <section class="scene bg-purple" id="s6">
      <div class="tex-rays" id="s6-rays"></div>
      <div class="comic-speed-ring" style="opacity:0.24;"></div>
      <div class="comic-chroma-dots" style="opacity:0.26;"></div>
      <div class="comic-benday drift-layer"></div>
      <div class="comic-bg-glyph" style="top:330px; left:36px; font-size:190px; transform:rotate(-14deg);">?</div>
      <div class="comic-bg-glyph" style="bottom:380px; left:40px; font-size:160px; transform:rotate(12deg);">A B C</div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <svg class="comic-doodle" style="top:198px; left:50px; transform:rotate(-15deg);" width="62" height="62" viewBox="0 0 64 64"><path d="M32 4 L39 22 L58 24 L43 37 L48 56 L32 46 L16 56 L21 37 L6 24 L25 22 Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg>
      <svg class="comic-doodle" style="top:206px; right:50px; transform:rotate(16deg);" width="56" height="68" viewBox="0 0 60 76"><path d="M36 4 L8 42 H28 L20 72 L52 32 H32 Z" fill="#38BDF8" stroke="#111111" stroke-width="5" stroke-linejoin="round"/></svg>

      <div class="kicker">چالش آخر ویدیو</div>
      <h1 class="headline">کدوم سوال <span style="color:#FDE047;">درسته؟</span></h1>

      <div class="content-band" style="gap:22px;">
        <div class="card" style="width:100%; padding:24px 28px; text-align:center;">
          <div style="font-size:36px; font-weight:900; color:#0F172A;">
            «کی الان داره کتاب می‌خونه؟»
          </div>
        </div>

        <div style="width:100%; display:flex; flex-direction:column; gap:16px;">
          <div class="q-opt" id="qo-a"><span class="q-letter" style="background:#38BDF8;">A</span><span class="q-txt">Who are reading now?</span></div>
          <div class="q-opt" id="qo-b"><span class="q-letter" style="background:#FB923C;">B</span><span class="q-txt">Who is read now?</span></div>
          <div class="q-opt" id="qo-c"><span class="q-letter" style="background:#FACC15;">C</span><span class="q-txt">Who is reading now?</span></div>
        </div>

        <div style="width:100%; display:flex; align-items:center; justify-content:center; gap:22px; margin-top:6px;">
          <img class="sticker-img quiz live-st" src="assets/stickers/wh_girl_reading.png" alt="دختر در حال کتاب خواندن">
          <div class="challenge-box" id="out-chal" style="flex:1; padding:22px 22px; gap:12px;">
            <div style="background:#FACC15; color:#111111; border:4px solid #111111; padding:6px 20px; border-radius:999px; font-size:29px; font-weight:900;">
              حرف گزینه درست رو کامنت کن
            </div>
            <div style="font-family:'Andika',sans-serif; font-size:52px; font-weight:700; color:#FACC15; direction:ltr; unicode-bidi:isolate;">
              A &nbsp;/&nbsp; B &nbsp;/&nbsp; C
            </div>
            <div style="font-size:27px; font-weight:800; color:#E2E8F0;">سیو کن و بفرست برای همکلاسیت</div>
          </div>
        </div>
      </div>
    </section>

  </div><!-- /#camera-rig -->

  <!-- Minimal Persistent Chrome -->
  <div class="progress-track"><div id="progress-fill"></div></div>
  <div class="top-watermark">
    <span class="wm-handle">@Prospect.pro</span>
    <span>•</span>
    <span>پایه نهم</span>
  </div>
  <div class="bottom-bar"></div>
  <div id="sub-wrap"></div>
</div>

<script>
const TOTAL = 191.47;
const tl = gsap.timeline({ paused: true });

// Progress bar
tl.to('#progress-fill', { width: '100%', duration: TOTAL, ease: 'none' }, 0);

// GPU-accelerated ambient drift + sticker float + rays spin
tl.to('.drift-layer', { x: 48, y: 48, duration: TOTAL, ease: 'none' }, 0);
tl.to('#s6-rays', { rotation: 36, duration: 20, ease: 'none' }, 174.5);
document.querySelectorAll('.comic-doodle').forEach((el, idx) => {
  tl.to(el, { y: idx % 2 === 0 ? -10 : 10, rotation: idx % 2 === 0 ? '+=6' : '-=6', duration: 2.6, yoyo: true, repeat: Math.ceil(TOTAL / 2.6), ease: 'sine.inOut' }, 0);
});
document.querySelectorAll('.live-st').forEach((el, idx) => {
  tl.to(el, { y: -8, rotation: idx % 2 === 0 ? 1.6 : -1.6, duration: 2.2, yoyo: true, repeat: Math.ceil(TOTAL / 2.2), ease: 'sine.inOut' }, 0);
});

// Prep seat-swap arc paths
document.querySelectorAll('.seat-arc-path').forEach(p => {
  const len = p.getTotalLength();
  p.style.strokeDasharray = len;
  p.style.strokeDashoffset = len;
  p.style.opacity = '0';
});

// Prep all error red-pen paths
document.querySelectorAll('.pen-path').forEach(p => {
  const len = p.getTotalLength();
  p.style.strokeDasharray = len;
  p.style.strokeDashoffset = len;
  p.style.opacity = '0';
});

function strikePen(sel, t, dur = 0.28) {
  tl.set(sel, { opacity: 0.94 }, t);
  tl.to(sel, { strokeDashoffset: 0, duration: dur, ease: 'power2.out' }, t);
}

function beatPulse(sel, t) {
  tl.to(sel, { scale: 1.08, y: -5, duration: 0.16, yoyo: true, repeat: 1, ease: 'power2.out' }, t);
}

function popAnsCol(sel, t) {
  tl.fromTo(sel,
    { opacity: 0, y: 22, scale: 0.78 },
    { opacity: 1, y: 0, scale: 1, duration: 0.34, ease: 'back.out(1.7)', immediateRender: false },
    t
  );
}

function camShake(t) {
  tl.to('#camera-rig', { x: -10, duration: 0.05, ease: 'none' }, t);
  tl.to('#camera-rig', { x: 10, duration: 0.05, ease: 'none' }, t + 0.05);
  tl.to('#camera-rig', { x: -6, duration: 0.05, ease: 'none' }, t + 0.10);
  tl.to('#camera-rig', { x: 0, duration: 0.06, ease: 'power2.out' }, t + 0.15);
}

function camPunch(t) {
  tl.to('#camera-rig', { scale: 1.032, duration: 0.18, ease: 'power2.out' }, t);
  tl.to('#camera-rig', { scale: 1.0, duration: 0.28, ease: 'power2.inOut' }, t + 0.20);
}

// Varied Director Scene Transitions
let curScene = null;
function enterScene(id, t, mode = 'rise') {
  if (curScene) {
    tl.to('#' + curScene, { opacity: 0, duration: 0.22, ease: 'power2.in' }, t - 0.06);
  }
  const el = '#' + id;
  if (mode === 'instant') {
    tl.set(el, { opacity: 1, x: 0, y: 0, scale: 1 }, t);
  } else if (mode === 'punch') {
    tl.fromTo(el, { opacity: 0, scale: 1.10 }, { opacity: 1, scale: 1, duration: 0.30, ease: 'power3.out', immediateRender: false }, t);
  } else if (mode === 'whip-left') {
    tl.fromTo(el, { opacity: 0, x: 180 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, t);
  } else if (mode === 'drop') {
    tl.fromTo(el, { opacity: 0, y: -90 }, { opacity: 1, y: 0, duration: 0.34, ease: 'power3.out', immediateRender: false }, t);
  } else {
    tl.fromTo(el, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.30, ease: 'power2.out', immediateRender: false }, t);
  }
  curScene = id;
}

// Live Subtitles Engine
const subWrap = document.getElementById('sub-wrap');
let prevSub = null;
function setSub(html, t) {
  if (prevSub) {
    tl.to(prevSub, { opacity: 0, y: -8, duration: 0.14, ease: 'power1.in' }, Math.max(0, t - 0.04));
  }
  const d = document.createElement('div');
  d.className = 'sub-item';
  d.innerHTML = html;
  subWrap.appendChild(d);
  tl.fromTo(d, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.18, ease: 'power2.out', immediateRender: false }, t);
  prevSub = d;
}

// ==================== SCENE 1: STUDIO POSTER HOOK (0.00 -> 11.96s) ====================
enterScene('s1', 0, 'instant');
setSub('سر امتحان می‌خوای بپرسی سارا الان داره <span class="fa-hi">چی</span> بازی می‌کنه', 0.05);
setSub('کدومش <span class="fa-hi">درسته؟</span>', 3.45);
tl.to('#hk-opt-a', { backgroundColor: '#FEF9C3', scale: 1.04, duration: 0.22 }, 4.45);
setSub('<span class="en-inline">What she is playing?</span> یا <span class="en-inline">What is she play?</span>', 4.45);
tl.to('#hk-opt-a', { scale: 1.0, duration: 0.18 }, 5.65);
tl.to('#hk-opt-b', { backgroundColor: '#FEF9C3', scale: 1.04, duration: 0.22 }, 5.75);

setSub('اگه هر کدوم رو انتخاب کردی، <span class="fa-hi">هر دوتاش غلطه!</span>', 7.25);
tl.to(['#hk-opt-a', '#hk-opt-b'], { backgroundColor: '#FEE2E2', scale: 1.0, duration: 0.20 }, 7.28);
strikePen('#hk-pen-a', 7.32, 0.26);
strikePen('#hk-pen-b', 7.48, 0.26);
camShake(7.45);
tl.to('#s1 .sticker-img', { scale: 1.08, rotation: -4, duration: 0.22, yoyo: true, repeat: 1, ease: 'power2.out' }, 7.46);
tl.fromTo('#hk-both-wrong',
  { opacity: 0, scale: 2.0, rotation: -14 },
  { opacity: 1, scale: 1, rotation: -3, duration: 0.30, ease: 'back.out(1.7)', immediateRender: false },
  7.58
);
tl.fromTo('#s1-boom', { opacity: 0, scale: 0.2, rotation: -22 }, { opacity: 1, scale: 1, rotation: 10, duration: 0.34, ease: 'back.out(2.1)', immediateRender: false }, 7.62);
setSub('بیا ببین <span class="fa-hi">چرا</span> و درستش چیه', 10.20);
tl.call(() => { document.getElementById('hk-callout-txt').textContent = 'بیا ببین چرا و درستش چیه!'; }, null, 10.22);
beatPulse('#hk-callout', 10.24);

// ==================== SCENE 2: RECALL SPOTLIGHT + WH INSERTION (11.96 -> 41.50s) ====================
enterScene('s2', 11.96, 'rise');
setSub('اول یادت بیاد چطور سوال <span class="en-inline">Yes / No</span> می‌ساختیم', 12.05);

setSub('اول <span class="fa-hi">فعل کمکی</span> یعنی <span class="en-inline">am / is / are</span>', 15.55);
tl.to(['#s2-col-subj', '#s2-col-ing', '#s2-col-q'], { opacity: 0.28, duration: 0.22 }, 15.55);
tl.to('#s2-col-be', { scale: 1.10, y: -6, duration: 0.24, ease: 'back.out(1.6)' }, 15.55);

setSub('بعدش <span class="fa-hi">فاعل</span> میاد', 18.45);
tl.to('#s2-col-be', { opacity: 0.28, scale: 1, y: 0, duration: 0.22 }, 18.45);
tl.to('#s2-col-subj', { opacity: 1, scale: 1.10, y: -6, duration: 0.24, ease: 'back.out(1.6)' }, 18.45);

setSub('و آخرش <span class="fa-hi">فعلِ ing دار</span>؛ مثل <span class="en-inline">Is she playing?</span>', 20.85);
tl.to('#s2-col-subj', { opacity: 0.28, scale: 1, y: 0, duration: 0.22 }, 20.85);
tl.to('#s2-col-ing', { opacity: 1, scale: 1.10, y: -6, duration: 0.24, ease: 'back.out(1.6)' }, 20.85);

tl.to(['#s2-col-be', '#s2-col-subj', '#s2-col-ing', '#s2-col-q'], { opacity: 1, scale: 1, y: 0, duration: 0.24 }, 22.85);

setSub('فقط کافیه <span class="fa-hi">کلمه پرسشی</span> رو بندازی جلوی همین سوال!', 24.75);
tl.to('#s2-tab', { backgroundColor: '#7C3AED', duration: 0.22 }, 25.00);
tl.call(() => {
  document.getElementById('s2-tab').textContent = 'سوال با کلمه پرسشی';
  document.getElementById('s2-be').textContent = 'is';
}, null, 25.10);
tl.to('#s2-col-wh', { width: 'auto', opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }, 25.10);
beatPulse('#s2-wh', 25.55);
camPunch(25.55);

setSub('می‌شه <span class="en-inline">What is she playing?</span>', 27.60);
tl.fromTo('#s2-formula-pill', { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.32, ease: 'back.out(1.5)', immediateRender: false }, 27.70);

setSub('جای فعل کمکی و فاعل عوض <span class="fa-hi">نمی‌شه</span>؛ پس اولی غلطه', 29.85);
tl.fromTo('#s2-err1', { opacity: 0, x: 50 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, 29.90);
strikePen('#s2-pen1', 30.25, 0.28);

setSub('<span class="en-inline">ing</span> فعل هم هیچ‌وقت <span class="fa-hi">حذف نمی‌شه</span>؛ پس دومی هم غلطه', 35.25);
tl.fromTo('#s2-err2', { opacity: 0, x: 50 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, 35.30);
strikePen('#s2-pen2', 35.65, 0.28);

// ==================== SCENE 3A: WHAT EXAMPLE (41.50 -> 72.00s) — V2 Word-by-Word ====================
enterScene('s3a', 41.50, 'whip-left');
tl.set('#s3a-qrow .wblock', { opacity: 0, y: 18, scale: 0.85 }, 0);
setSub('بریم سراغ کلمه‌های پرسشی <span class="fa-hi">کتاب درسی</span> و ساختن جوابشون', 41.60);

setSub('اولیش <span class="en-inline">What</span> یعنی <span class="fa-hi">چی</span>؛ توی جواب دنبال <span class="fa-hi">چیز یا کار</span> می‌گرده', 46.39);
tl.fromTo('#s3a-map', { opacity: 0, scale: 0.84 }, { opacity: 1, scale: 1, duration: 0.32, ease: 'back.out(1.6)', immediateRender: false }, 46.45);

setSub('<span class="en-inline">What is she playing?</span> الان داره چی بازی می‌کنه؟', 51.93);
tl.to('#s3a-qrow .wblock', { opacity: 1, y: 0, scale: 1, duration: 0.22, stagger: 0.12, ease: 'back.out(1.6)' }, 51.98);

setSub('حالا جوابش رو <span class="fa-hi">کلمه به کلمه</span> با ترتیب درست می‌سازیم', 55.90);
tl.to('#s3a-tab', { backgroundColor: '#16A34A', duration: 0.22 }, 56.00);
tl.call(() => { document.getElementById('s3a-tab').textContent = 'ساختن جواب کلمه به کلمه'; }, null, 56.05);

// Word 1: She (۱. فاعل)
setSub('۱. اول <span class="fa-hi">فاعل</span> از توی سوال: <span class="en-inline">She</span>', 59.35);
beatPulse('#s3a-qrow .wb-subj', 59.35);
popAnsCol('#s3a-a1', 59.40);

// Word 2: is (۲. فعل کمکی)
setSub('۲. بعد <span class="fa-hi">فعل کمکی</span>: <span class="en-inline">is</span>', 61.45);
beatPulse('#s3a-qrow .wb-be', 61.45);
popAnsCol('#s3a-a2', 61.50);

// Word 3: playing (۳. فعلِ ing‌دار)
setSub('۳. بعد <span class="fa-hi">فعلِ ing دار</span>: <span class="en-inline">playing</span>', 63.65);
beatPulse('#s3a-qrow .wb-ing', 63.65);
popAnsCol('#s3a-a3', 63.70);

// Word 4: tennis. (۴. چیز / کار) + Wh bridge
setSub('۴. آخرش جواب <span class="en-inline">What</span> (چیز یا کار&#x200F;): <span class="en-inline">tennis.</span>', 67.30);
beatPulse('#s3a-qrow .wb-wh', 67.30);
tl.fromTo('#s3a-bridge', { opacity: 0, scale: 0.72 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.8)', immediateRender: false }, 67.25);
popAnsCol('#s3a-a4', 67.40);

// Full read
setSub('جواب کامل: <span class="en-inline">She is playing tennis.</span>', 68.80);
tl.fromTo('#s3a-bub', { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.7)', immediateRender: false }, 68.90);

// ==================== SCENE 3B: WHERE EXAMPLE (72.00 -> 96.85s) — V2 Word-by-Word ====================
enterScene('s3b', 72.00, 'whip-left');
tl.set('#s3b-qrow .wblock', { opacity: 0, y: 18, scale: 0.85 }, 0);
setSub('دومی <span class="en-inline">Where</span> یعنی <span class="fa-hi">کجا</span>؛ توی جواب ازت <span class="fa-hi">مکان</span> می‌خواد', 72.08);
tl.fromTo('#s3b-map', { opacity: 0, scale: 0.84 }, { opacity: 1, scale: 1, duration: 0.32, ease: 'back.out(1.6)', immediateRender: false }, 72.15);

setSub('<span class="en-inline">Where are they going?</span> اونا الان دارن کجا می‌رن؟', 76.32);
tl.to('#s3b-qrow .wblock', { opacity: 1, y: 0, scale: 1, duration: 0.22, stagger: 0.12, ease: 'back.out(1.6)' }, 76.38);

setSub('جوابش رو <span class="fa-hi">کلمه به کلمه</span> با همون ترتیب می‌سازیم', 79.60);
tl.to('#s3b-tab', { backgroundColor: '#16A34A', duration: 0.22 }, 79.65);
tl.call(() => { document.getElementById('s3b-tab').textContent = 'ساختن جواب کلمه به کلمه'; }, null, 79.70);

// Word 1: They
setSub('۱. اول <span class="fa-hi">فاعل</span>: <span class="en-inline">They</span>', 81.75);
beatPulse('#s3b-qrow .wb-subj', 81.75);
popAnsCol('#s3b-a1', 81.80);

// Word 2: are
setSub('۲. بعد <span class="fa-hi">فعل کمکی</span>: <span class="en-inline">are</span>', 83.55);
beatPulse('#s3b-qrow .wb-be', 83.55);
popAnsCol('#s3b-a2', 83.60);

// Word 3: going
setSub('۳. بعد <span class="fa-hi">فعلِ ing دار</span>: <span class="en-inline">going</span>', 85.05);
beatPulse('#s3b-qrow .wb-ing', 85.05);
popAnsCol('#s3b-a3', 85.10);

// Word 4: to Shiraz. (مکان)
setSub('۴. آخرش جواب <span class="en-inline">Where</span> یعنی <span class="fa-hi">مکان</span>: <span class="en-inline">to Shiraz.</span>', 87.10);
beatPulse('#s3b-qrow .wb-wh', 87.10);
tl.fromTo('#s3b-bridge', { opacity: 0, scale: 0.72 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.8)', immediateRender: false }, 87.05);
popAnsCol('#s3b-a4', 87.20);

// Full read
setSub('جواب کامل: <span class="en-inline">They are going to Shiraz.</span>', 88.55);
tl.fromTo('#s3b-bub', { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.7)', immediateRender: false }, 88.65);

// No Yes/No rule warning
setSub('نکته مهم: جواب سوال‌های <span class="en-inline">Wh</span> هیچ‌وقت با <span class="fa-hi">Yes / No</span> نیست!', 90.49);
tl.fromTo('#s3b-warn', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.32, ease: 'back.out(1.5)', immediateRender: false }, 91.10);
strikePen('#s3b-pen', 91.40, 0.28);
setSub('باید دقیقاً همون <span class="fa-hi">اطلاعاتی</span> رو بگی که ازت خواستن', 93.60);
beatPulse('#s3b-arow', 93.80);

// ==================== SCENE 3C: HOW EXAMPLE (96.85 -> 118.66s) — V2 Word-by-Word ====================
enterScene('s3c', 96.85, 'whip-left');
tl.set('#s3c-qrow .wblock', { opacity: 0, y: 18, scale: 0.85 }, 0);
setSub('سومی <span class="en-inline">How</span> یعنی <span class="fa-hi">چطوری</span>؛ توی جواب دنبال <span class="fa-hi">روش یا وسیله</span> می‌گرده', 96.92);
tl.fromTo('#s3c-map', { opacity: 0, scale: 0.84 }, { opacity: 1, scale: 1, duration: 0.32, ease: 'back.out(1.6)', immediateRender: false }, 97.00);

setSub('فعل <span class="en-inline">travel</span> یعنی <span class="fa-hi">سفر کردن</span>', 102.16);
tl.fromTo('#s3c-voc', { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.6)', immediateRender: false }, 102.22);

setSub('<span class="en-inline">How is he traveling?</span> چطوری داره سفر می‌کنه؟', 104.01);
tl.to('#s3c-qrow .wblock', { opacity: 1, y: 0, scale: 1, duration: 0.22, stagger: 0.12, ease: 'back.out(1.6)' }, 104.06);

tl.to('#s3c-tab', { backgroundColor: '#16A34A', duration: 0.22 }, 107.40);
tl.call(() => { document.getElementById('s3c-tab').textContent = 'ساختن جواب کلمه به کلمه'; }, null, 107.45);

// Word 1: He
setSub('۱. اول <span class="fa-hi">فاعل</span>: <span class="en-inline">He</span>', 108.65);
beatPulse('#s3c-qrow .wb-subj', 108.65);
popAnsCol('#s3c-a1', 108.70);

// Word 2: is
setSub('۲. بعد <span class="fa-hi">فعل کمکی</span>: <span class="en-inline">is</span>', 110.05);
beatPulse('#s3c-qrow .wb-be', 110.05);
popAnsCol('#s3c-a2', 110.10);

// Word 3: traveling
setSub('۳. بعد <span class="fa-hi">فعلِ ing دار</span>: <span class="en-inline">traveling</span>', 111.15);
beatPulse('#s3c-qrow .wb-ing', 111.15);
popAnsCol('#s3c-a3', 111.20);

// Word 4: by train. (روش / وسیله)
setSub('۴. آخرش جواب <span class="en-inline">How</span> یعنی <span class="fa-hi">روش یا وسیله</span>: <span class="en-inline">by train.</span>', 113.50);
beatPulse('#s3c-qrow .wb-wh', 113.50);
tl.fromTo('#s3c-bridge', { opacity: 0, scale: 0.72 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.8)', immediateRender: false }, 113.45);
popAnsCol('#s3c-a4', 113.60);

// Full read
setSub('جواب کامل: <span class="en-inline">He is traveling by train.</span>', 115.03);
tl.fromTo('#s3c-bub', { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.7)', immediateRender: false }, 115.15);

// ==================== SCENE 4: BIG EXAM TRAP — WHO (118.66 -> 155.42s) — V2 Swap + Word-by-Word Answer ====================
enterScene('s4', 118.66, 'punch');
tl.set('#s4-row .wblock', { opacity: 0, y: 16 }, 0);
setSub('حالا تله امتحانی: <span class="en-inline">Who</span> یعنی <span class="fa-hi">چه کسی</span>؛ توی جواب ازت <span class="fa-hi">شخص</span> می‌خواد', 118.75);
tl.fromTo('#s4-map', { opacity: 0, scale: 0.84 }, { opacity: 1, scale: 1, duration: 0.30, ease: 'back.out(1.6)', immediateRender: false }, 119.00);

setSub('فعل <span class="en-inline">speak</span> یعنی <span class="fa-hi">صحبت کردن</span>', 123.30);
tl.fromTo('#s4-voc', { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.6)', immediateRender: false }, 123.36);

setSub('توی جمله <span class="en-inline">Ali is speaking to the teacher.</span>', 128.55);
tl.to(['#s4-ali', '#s4-is', '#s4-spk', '#s4-obj', '#s4-punct'], { opacity: 1, y: 0, duration: 0.22, stagger: 0.12, ease: 'back.out(1.5)' }, 128.60);

// Physical subject replacement: Ali gently floats up (NEVER red-struck!), Who lands in its seat
setSub('فاعل کنار می‌ره و <span class="en-inline">Who</span> دقیقاً می‌شینه <span class="fa-hi">جای فاعل</span>', 133.90);
tl.set(['#s4-arc', '#s4-arc-head'], { opacity: 1 }, 134.10);
tl.to('#s4-arc', { strokeDashoffset: 0, duration: 0.34, ease: 'power2.out' }, 134.10);
tl.to('#s4-arc-head', { strokeDashoffset: 0, duration: 0.16, ease: 'power2.out' }, 134.38);
tl.to('#s4-ali', { y: -48, opacity: 0.24, scale: 0.76, duration: 0.36, ease: 'power2.inOut' }, 134.10);
tl.fromTo('#s4-who', { opacity: 0, y: -46, scale: 1.25 }, { opacity: 1, y: 0, scale: 1, duration: 0.36, ease: 'back.out(1.7)', immediateRender: false }, 134.35);
tl.to('#s4-tab', { backgroundColor: '#7C3AED', color: '#FFFFFF', duration: 0.22 }, 134.40);
tl.call(() => {
  document.getElementById('s4-tab').textContent = 'سوال با Who';
  document.getElementById('s4-punct').textContent = '?';
  document.getElementById('s4-punct').style.background = '#16A34A';
}, null, 134.45);
camPunch(134.60);

setSub('می‌شه <span class="en-inline">Who is speaking to the teacher?</span>', 136.80);
beatPulse('#s4-who', 137.00);

// V2 Word-by-Word Answer Build for Who
setSub('جوابش خیلی راحته! ۱. اسم <span class="fa-hi">شخص</span> رو می‌ذاری جای <span class="en-inline">Who</span>: <span class="en-inline">Ali</span>', 140.80);
tl.to('#s4-tab', { backgroundColor: '#16A34A', color: '#FFFFFF', duration: 0.22 }, 141.00);
tl.call(() => { document.getElementById('s4-tab').textContent = 'سوال و جواب با Who'; }, null, 141.05);
tl.fromTo('#s4-bridge', { opacity: 0, scale: 0.72 }, { opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.8)', immediateRender: false }, 141.05);
popAnsCol('#s4-a1', 141.20);

setSub('۲. بقیه جمله رو عیناً <span class="fa-hi">کپی</span> می‌کنی: <span class="en-inline">is speaking to the teacher.</span>', 142.80);
tl.fromTo('#s4-a2', { opacity: 0, y: 18, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.26, ease: 'back.out(1.6)', immediateRender: false }, 143.00);
tl.fromTo('#s4-a3', { opacity: 0, y: 18, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.26, ease: 'back.out(1.6)', immediateRender: false }, 143.45);
tl.fromTo('#s4-a4', { opacity: 0, y: 18, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: 'back.out(1.6)', immediateRender: false }, 143.90);
tl.fromTo('#s4-acopy-lbl', { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.26, ease: 'power2.out', immediateRender: false }, 144.05);

// Big trap: Who + is ALWAYS
setSub('تله امتحانی: بعد از <span class="en-inline">Who</span> فعل کمکی همیشه <span class="fa-hi">is</span> میاد!', 146.00);
tl.fromTo('#s4-trap', { opacity: 0, y: 24, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: 'back.out(1.6)', immediateRender: false }, 146.50);
strikePen('#s4-pen', 146.90, 0.28);
camShake(146.80);
tl.fromTo('#s4-boom', { opacity: 0, scale: 0.2, rotation: -22 }, { opacity: 1, scale: 1, rotation: 11, duration: 0.34, ease: 'back.out(2.1)', immediateRender: false }, 146.85);
setSub('حتی اگه جواب چند نفر باشن؛ <span class="en-inline">Who are speaking</span> کاملاً غلطه', 150.20);

// ==================== SCENE 5: SAVEABLE 3-STEP CHEAT SHEET (155.42 -> 174.66s) ====================
enterScene('s5', 155.42, 'drop');
setSub('این خلاصه رو حتماً <span class="fa-hi">سیو کن</span> برای شب امتحان', 155.52);

setSub('اول: کلمه پرسشی جلوی سوالِ <span class="en-inline">Yes / No</span> و حفظ <span class="en-inline">ing</span>', 158.62);
tl.fromTo('#cs-1', { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.34, ease: 'back.out(1.4)', immediateRender: false }, 158.67);

setSub('دوم: توی سوال با <span class="en-inline">Who</span> فاعل نداریم و فعل همیشه <span class="fa-hi">is</span> میاد', 164.82);
tl.fromTo('#cs-2', { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.34, ease: 'back.out(1.4)', immediateRender: false }, 164.87);

setSub('سوم: جواب سوال‌های <span class="en-inline">Wh</span> اطلاعات کامله، نه <span class="fa-hi">Yes / No</span>', 170.02);
tl.fromTo('#cs-3', { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.34, ease: 'back.out(1.4)', immediateRender: false }, 170.07);

// ==================== SCENE 6: MERGED 3-OPTION COMMENT CHALLENGE (174.66 -> 191.47s) ====================
enterScene('s6', 174.66, 'punch');
setSub('حالا نوبت توئه! کی الان داره <span class="fa-hi">کتاب می‌خونه؟</span>', 174.77);

setSub('گزینه <span class="en-inline">A: Who are reading now?</span>', 179.62);
tl.fromTo('#qo-a', { opacity: 0, x: 48 }, { opacity: 1, x: 0, duration: 0.30, ease: 'power3.out', immediateRender: false }, 179.67);
beatPulse('#qo-a', 180.02);

setSub('گزینه <span class="en-inline">B: Who is read now?</span>', 181.92);
tl.fromTo('#qo-b', { opacity: 0, x: 48 }, { opacity: 1, x: 0, duration: 0.30, ease: 'power3.out', immediateRender: false }, 181.97);
beatPulse('#qo-b', 182.32);

setSub('یا گزینه <span class="en-inline">C: Who is reading now?</span>', 184.42);
tl.fromTo('#qo-c', { opacity: 0, x: 48 }, { opacity: 1, x: 0, duration: 0.30, ease: 'power3.out', immediateRender: false }, 184.47);
beatPulse('#qo-c', 184.82);

setSub('فقط حرف گزینه درست رو <span class="fa-hi">کامنت کن</span> و بفرست برای همکلاسیت', 186.27);
tl.fromTo('#out-chal',
  { opacity: 0, y: 24, scale: 0.90 },
  { opacity: 1, y: 0, scale: 1, duration: 0.36, ease: 'back.out(1.6)', immediateRender: false },
  186.27
);
tl.to('#out-chal', { scale: 1.03, duration: 0.65, yoyo: true, repeat: 5, ease: 'sine.inOut' }, 186.97);

// HyperFrames Contract
window.__timelines = { 'prospect9-l2-p17-wh': tl };
window.__hf = {
  duration: TOTAL,
  fps: 30,
  width: 1080,
  height: 1920,
  seek(sec) { tl.time(Math.max(0, Math.min(TOTAL, sec)), false); }
};
tl.time(0, false);
</script>
</body>
</html>
'''

os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(HTML)

# Automated Hygiene Audit
print(f"Wrote {OUT_HTML}: {len(HTML.encode('utf-8'))} bytes")
for bad in ["قسمت", "طلایی", "بی‌نقص", "جادویی", "نداره", "خط بزن"]:
    assert bad not in HTML, f"BANNED WORD FOUND: {bad}"
headlines = re.findall(r'<h1 class="headline"[^>]*>(.*?)</h1>', HTML)
for h in headlines:
    assert '\u0650' not in h, f"KASRE FOUND IN LALEZAR HEADLINE: {h}"
print("Automated Hygiene Audit: 100% PASS (0 banned words, 0 episode numbers, 0 kasre in Lalezar headlines)")
