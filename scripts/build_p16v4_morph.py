from pathlib import Path

OUT = Path("intermediate/reel-grammar9-l2-part16-v4/index.html")

HTML = r'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0">
<title>جواب کوتاه حال استمراری — @Prospect.pro</title>
<style>
  @font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }
  @font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }
  @font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }
  @font-face { font-family:'Lalezar';   src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }
  @font-face { font-family:'Andika';    src:url('assets/fonts/Andika-Regular.ttf') format('truetype'); font-weight:400; }
  @font-face { font-family:'Andika';    src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }

  * { box-sizing:border-box; margin:0; padding:0; }
  html, body {
    width:1080px; height:1920px; overflow:hidden; background:#0F172A;
    font-family:'Vazirmatn', sans-serif; color:#FFFFFF;
    -webkit-font-smoothing:antialiased;
  }

  #stage { position:relative; width:1080px; height:1920px; overflow:hidden; }
  #camera-rig {
    position:absolute; inset:0; width:1080px; height:1920px;
    transform-origin:540px 960px; will-change:transform;
  }

  /* Locked Progress Bar */
  #progress-track { position:absolute; top:0; left:0; right:0; height:11px; background:rgba(0,0,0,0.32); z-index:90; }
  #progress-fill  { height:100%; width:0%; background:#FACC15; border-right:3px solid #111111; }

  /* Minimal Top Watermark (top: 40px) */
  .top-watermark {
    position:absolute; top:40px; left:0; right:0; text-align:center; z-index:80;
    font-family:'Vazirmatn', sans-serif; font-size:26px; font-weight:800;
    color:rgba(255,255,255,0.85); letter-spacing:0.3px;
    text-shadow:0 2px 6px rgba(0,0,0,0.35);
    direction:rtl; unicode-bidi:isolate;
  }

  /* Minimal Bottom Accent Line */
  .bottom-bar {
    position:absolute; bottom:246px; left:0; right:0; height:6px;
    background:#FACC15; opacity:0.85; z-index:80;
    box-shadow:0 2px 8px rgba(0,0,0,0.3);
  }

  /* Synchronized Subtitle Pill (Strict Safe Zone: bottom: 285px) */
  #sub-wrap {
    position:absolute; bottom:285px; left:48px; right:48px; z-index:85;
    display:flex; justify-content:center; pointer-events:none;
  }
  .sub-item {
    display:inline-block; max-width:960px; padding:14px 32px; border-radius:22px;
    background:rgba(15,23,42,0.92); color:#FFFFFF;
    border:3px solid rgba(255,255,255,0.22);
    box-shadow:0 10px 28px rgba(0,0,0,0.48);
    font-family:'Vazirmatn', sans-serif; font-size:38px; font-weight:800;
    line-height:1.45; text-align:center;
    direction:rtl; unicode-bidi:isolate;
  }
  .sub-item .fa-hi { color:#FACC15; font-weight:900; }
  .sub-item .en-inline {
    font-family:'Andika', sans-serif; font-weight:700; color:#38BDF8;
    direction:ltr; unicode-bidi:isolate; display:inline-block;
  }

  /* Scenes & Contrasting Radial Palettes */
  .scene {
    position:absolute; inset:0; width:1080px; height:1920px;
    opacity:0; visibility:hidden; overflow:hidden;
  }
  .bg-crimson {
    background:
      radial-gradient(circle at 50% 68%, rgba(250,204,21,0.22) 0%, transparent 42%),
      radial-gradient(circle at 52% 30%, #FF3B6B 0%, #D91448 40%, #7A0930 76%, #2B0418 100%);
  }
  .hook-paper-card {
    background:
      repeating-linear-gradient(to bottom, transparent 0px, transparent 34px, rgba(59,130,246,0.08) 34px, rgba(59,130,246,0.08) 36px),
      #FFFDF7;
    color:#111111;
    border:6px solid #111111; border-radius:32px;
    box-shadow:0 12px 0 #111111, 0 24px 48px rgba(0,0,0,0.45);
    transform:rotate(-0.9deg);
  }
  .hk-vs-badge {
    position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); z-index:10;
    width:56px; height:56px; border-radius:50%;
    background:linear-gradient(135deg, #FEF08A 0%, #FACC15 100%);
    color:#111111; border:4px solid #111111; box-shadow:0 5px 0 #111111;
    display:flex; align-items:center; justify-content:center;
    font-family:'Vazirmatn',sans-serif; font-size:28px; font-weight:900;
  }
  .hk-halo-inner {
    position:absolute; width:410px; height:410px; border-radius:50%;
    background:radial-gradient(circle, rgba(254,240,138,0.42) 0%, rgba(250,204,21,0.16) 55%, transparent 74%);
    border:4px solid rgba(255,255,255,0.28);
    pointer-events:none;
  }
  .bg-teal    { background:radial-gradient(circle at 50% 34%, #14B8A6 0%, #0F766E 58%, #134E4A 100%); }
  .bg-blue    { background:radial-gradient(circle at 50% 34%, #3B82F6 0%, #1D4ED8 58%, #1E3A8A 100%); }
  .bg-purple  { background:radial-gradient(circle at 50% 34%, #9333EA 0%, #6D28D9 58%, #3B0764 100%); }
  .bg-navy    { background:radial-gradient(circle at 50% 34%, #1E293B 0%, #0F172A 62%, #020617 100%); }
  .bg-indigo  { background:radial-gradient(circle at 50% 34%, #6366F1 0%, #4338CA 58%, #1E1B4B 100%); }
  .bg-orange  { background:radial-gradient(circle at 50% 34%, #F97316 0%, #EA580C 58%, #9A3412 100%); }
  .bg-amber   { background:radial-gradient(circle at 50% 34%, #F59E0B 0%, #D97706 58%, #78350F 100%); }
  .bg-green   { background:radial-gradient(circle at 50% 34%, #22C55E 0%, #15803D 58%, #14532D 100%); }

  /* Textures (Strictly Rotated — .tex-rays ONLY for Quiz) */
  .tex-vignette { position:absolute; inset:0; pointer-events:none; z-index:2; background:radial-gradient(circle at 50% 45%, transparent 50%, rgba(0,0,0,0.44) 100%); }
  .tex-dots     { position:absolute; inset:-96px; will-change:transform; pointer-events:none; z-index:1; opacity:0.14; background-image:radial-gradient(#FFFFFF 3.5px, transparent 3.5px); background-size:44px 44px; }
  .tex-grid     { position:absolute; inset:-96px; will-change:transform; pointer-events:none; z-index:1; opacity:0.13; background-image:linear-gradient(rgba(255,255,255,0.65) 1.5px, transparent 1.5px), linear-gradient(90deg, rgba(255,255,255,0.65) 1.5px, transparent 1.5px); background-size:64px 64px; }
  .tex-halftone { position:absolute; inset:-96px; will-change:transform; pointer-events:none; z-index:1; opacity:0.16; background-image:radial-gradient(circle, rgba(255,255,255,0.9) 4px, transparent 4.5px); background-size:52px 52px; }
  .tex-bands    { position:absolute; inset:-400px; pointer-events:none; z-index:1; opacity:0.12; background:repeating-linear-gradient(-28deg, #FFFFFF 0px, #FFFFFF 28px, transparent 28px, transparent 110px); }
  .tex-rays     { position:absolute; top:50%; left:50%; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; pointer-events:none; z-index:1; opacity:0.18; background:repeating-conic-gradient(from 0deg, #FFFFFF 0deg 10deg, transparent 10deg 22deg); }
  .tex-ripples  { position:absolute; inset:0; pointer-events:none; z-index:1; display:flex; align-items:center; justify-content:center; }
  .tex-ripples .rc { position:absolute; border-radius:50%; border:5px solid rgba(255,255,255,0.14); }
  .tex-ripples .rc-dash { position:absolute; border-radius:50%; border:5px dashed rgba(255,255,255,0.18); }

  /* Hazard Tape (Hook & Red Trap) */
  .hazard-tape {
    position:absolute; left:-40px; right:-40px; height:24px; z-index:20;
    background:repeating-linear-gradient(-45deg, #FACC15 0px, #FACC15 24px, #111111 24px, #111111 48px);
    border-top:4px solid #111111; border-bottom:4px solid #111111;
    box-shadow:0 4px 12px rgba(0,0,0,0.4);
  }

  /* Header Stack */
  .kicker {
    position:absolute; top:102px; left:50%; transform:translateX(-50%); z-index:25;
    background:#FACC15; color:#111111; border:5px solid #111111;
    padding:9px 32px; border-radius:999px;
    font-size:34px; font-weight:900; white-space:nowrap;
    box-shadow:0 7px 0 #111111;
  }
  .headline {
    position:absolute; top:180px; left:40px; right:40px; text-align:center; z-index:25;
    font-family:'Lalezar', sans-serif; font-size:80px; line-height:1.12; color:#FFFFFF;
    text-shadow:0 7px 0 #111111, 0 12px 24px rgba(0,0,0,0.45);
  }

  /* Locked Comic Cards */
  .card {
    background:#FFFFFF; color:#111111;
    border:5px solid #111111; border-radius:30px;
    box-shadow:0 8px 0 #111111, 0 16px 32px rgba(0,0,0,0.28);
  }
  .cream-box {
    background:#FEF9C3; color:#111111;
    border:5px solid #111111; border-radius:26px;
    box-shadow:0 8px 0 #111111;
    font-size:38px; font-weight:900; text-align:center;
  }

  /* Strict LTR Containers & Word Blocks */
  .ltr { direction:ltr; unicode-bidi:isolate; font-family:'Andika', sans-serif; font-weight:700; }
  .ltr-row {
    direction:ltr; unicode-bidi:isolate;
    display:inline-flex; flex-direction:row; align-items:center; justify-content:center;
    gap:14px; flex-wrap:nowrap;
  }
  .wblock {
    position:relative; display:inline-flex; align-items:center; justify-content:center;
    padding:12px 24px; border-radius:20px;
    border:5px solid #111111; box-shadow:0 6px 0 #111111;
    font-family:'Andika', sans-serif; font-size:52px; font-weight:700; line-height:1.15;
    white-space:nowrap; direction:ltr; unicode-bidi:isolate;
  }
  .wblock.sm { font-size:44px; padding:10px 20px; border-radius:18px; }
  .wb-subj { background:#111827; color:#FFFFFF; }
  .wb-be   { background:#38BDF8; color:#111111; }
  .wb-im   { background:#0284C7; color:#FFFFFF; }
  .wb-neg  { background:#7C3AED; color:#FFFFFF; }
  .wb-ing  { background:#FACC15; color:#111111; }
  .wb-bad  { background:#EF4444; color:#FFFFFF; }
  .wb-ok   { background:#16A34A; color:#FFFFFF; }
  .wb-q    { background:#16A34A; color:#FFFFFF; }
  .wb-obj  { background:#F1F5F9; color:#111111; }

  .ing-hi {
    background:#FFFFFF; color:#111111; border:3.5px solid #111111;
    border-radius:12px; padding:0 9px; margin-left:4px; display:inline-block;
  }

  /* Animated Diagonal Strike SVG */
  .pen-strike {
    position:absolute; inset:-10px; width:calc(100% + 20px); height:calc(100% + 20px);
    pointer-events:none; overflow:visible; z-index:12;
  }
  .pen-path {
    fill:none; stroke:#EF4444; stroke-width:10; stroke-linecap:round;
    filter:drop-shadow(0 3px 0 #111111);
  }
  .pen-path.on-red {
    stroke:#FACC15; stroke-width:8; stroke-linecap:round;
    filter:drop-shadow(0 3px 0 #111111);
  }

  /* Strict LTR Mapping Pill */
  .map-pill {
    display:inline-flex; flex-direction:row; align-items:center; justify-content:center; gap:14px;
    direction:ltr; unicode-bidi:isolate;
    background:#FEF9C3; color:#111111; border:5px solid #111111;
    box-shadow:0 7px 0 #111111; border-radius:999px;
    padding:10px 30px; font-size:36px; font-weight:900; white-space:nowrap;
  }
  .map-pill .arr { color:#DC2626; font-size:38px; font-weight:900; }
  .map-pill .fa-note {
    font-family:'Vazirmatn',sans-serif; font-size:27px; font-weight:900;
    color:#1E293B; direction:rtl; unicode-bidi:isolate;
  }

  /* RTL Persian Hint Pill */
  .rtl-hint {
    display:inline-flex; align-items:center; justify-content:center; gap:10px;
    direction:rtl; unicode-bidi:isolate;
    background:#111827; color:#FFFFFF; border:4px solid #FACC15;
    box-shadow:0 7px 0 #111111; border-radius:999px;
    padding:10px 30px; font-size:34px; font-weight:900; white-space:nowrap;
  }
  .rtl-hint .en-inline {
    font-family:'Andika',sans-serif; font-weight:700; color:#38BDF8;
    direction:ltr; unicode-bidi:isolate; display:inline-block;
  }

  /* Safe Content Stack (Vertically balanced between headline & subtitles, y <= 1485px) */
  .content-band {
    position:absolute; top:300px; left:48px; right:48px; height:1185px;
    display:flex; flex-direction:column; align-items:center; justify-content:space-evenly;
    z-index:15;
  }

  /* === SINGLE-STAGE KINETIC MORPH CARD === */
  .morph-card {
    position:relative; width:984px; padding:26px 24px 30px;
    display:flex; flex-direction:column; align-items:center; gap:14px;
    overflow:visible;
  }
  .q-ref-strip {
    display:inline-flex; align-items:center; justify-content:center; gap:12px;
    background:#F1F5F9; color:#334155; border:3px solid #CBD5E1;
    border-radius:999px; padding:6px 24px;
    font-size:32px; font-weight:800; opacity:0;
    direction:rtl; unicode-bidi:isolate;
  }
  .q-ref-strip .q-en {
    font-family:'Andika',sans-serif; font-weight:700; color:#0F172A;
    direction:ltr; unicode-bidi:isolate;
  }
  .morph-track {
    position:relative; width:936px; height:190px;
    direction:ltr; unicode-bidi:isolate;
    overflow:visible;
  }
  /* Absolute-positioned morph tokens inside .morph-track */
  .mtok {
    position:absolute; top:48px; left:0;
    height:106px; padding:0 26px;
    display:inline-flex; align-items:center; justify-content:center;
    border-radius:22px; border:5px solid #111111; box-shadow:0 7px 0 #111111;
    font-family:'Andika',sans-serif; font-size:52px; font-weight:700; line-height:1.1;
    white-space:nowrap; direction:ltr; unicode-bidi:isolate;
    transform-origin:center center; will-change:transform, opacity;
  }
  .mtok.compact { font-size:44px; padding:0 20px; height:98px; top:52px; }
  /* Dual-face text inside a morphing token (100% deterministic scrubbing) */
  .face-wrap { position:relative; display:inline-flex; align-items:center; justify-content:center; }
  .face-a, .face-b { display:inline-flex; align-items:center; justify-content:center; white-space:nowrap; }
  .face-b { position:absolute; inset:0; opacity:0; }

  /* Live SVG curved swap arcs floating inside .morph-track */
  .morph-svg {
    position:absolute; inset:0; width:936px; height:190px;
    overflow:visible; pointer-events:none; z-index:20;
  }

  /* Compact step labels under the 3 final tokens */
  .morph-labels {
    position:relative; width:936px; height:44px;
    direction:ltr; unicode-bidi:isolate; opacity:0;
  }
  .mlbl {
    position:absolute; top:0; transform:translateX(-50%);
    font-family:'Vazirmatn',sans-serif; font-size:32px; font-weight:900;
    color:#1E293B; white-space:nowrap; direction:rtl; unicode-bidi:isolate;
  }

  /* Dynamic Notebook Status Tab on Top Edge of Morph Card */
  .card-tab {
    position:absolute; top:-26px; right:30px; z-index:25;
    display:inline-flex; align-items:center; justify-content:center;
    padding:6px 24px; border-radius:16px;
    background:#0F766E; color:#FFFFFF;
    border:4px solid #111111; box-shadow:0 5px 0 #111111;
    font-family:'Vazirmatn',sans-serif; font-size:32px; font-weight:900;
    direction:rtl; unicode-bidi:isolate; white-space:nowrap;
  }
  .card-tab.blue { background:#1D4ED8; min-width:296px; }
  .card-tab .tab-b, .card-tab .tab-c { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; opacity:0; }

  /* Comic Impact Pop Sparks (Brief 0.35s Flash on Morph/Landing) */
  .impact-spark {
    position:absolute; width:130px; height:130px; pointer-events:none; z-index:30;
    transform:translate(-50%, -50%) scale(0.4); opacity:0;
  }

  /* Ambient Corner 4-Point Comic Sparkles */
  .amb-spark {
    position:absolute; pointer-events:none; z-index:4; opacity:0.24;
  }

  /* Comic Speech Bubble under Stickers (Replaces Duplicate Dark Pill) */
  .speech-bubble {
    position:relative; display:inline-flex; align-items:center; justify-content:center; gap:10px;
    background:#FFFFFF; color:#111111;
    border:5px solid #111111; box-shadow:0 7px 0 #111111;
    border-radius:26px; padding:10px 30px;
    font-family:'Vazirmatn',sans-serif; font-size:34px; font-weight:900;
    direction:rtl; unicode-bidi:isolate; white-space:nowrap;
  }
  .speech-bubble::before {
    content:''; position:absolute; top:-22px; left:50%; transform:translateX(-50%);
    border-left:16px solid transparent; border-right:16px solid transparent;
    border-bottom:22px solid #111111;
  }
  .speech-bubble::after {
    content:''; position:absolute; top:-14px; left:50%; transform:translateX(-50%);
    border-left:11px solid transparent; border-right:11px solid transparent;
    border-bottom:16px solid #FFFFFF;
  }
  .speech-bubble .en-b {
    font-family:'Andika',sans-serif; font-weight:700; color:#1D4ED8;
    direction:ltr; unicode-bidi:isolate; display:inline-block;
  }

  /* Stickers */
  .sticker-box {
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px;
  }
  .sticker-stage {
    position:relative; display:flex; align-items:center; justify-content:center;
  }
  .sticker-shadow {
    position:absolute; bottom:6px; width:260px; height:32px; border-radius:50%;
    background:radial-gradient(ellipse at center, rgba(0,0,0,0.42) 0%, rgba(0,0,0,0) 72%);
    pointer-events:none; z-index:0;
  }
  .sticker-stage .sticker-img { position:relative; z-index:2; }
  .sticker-img {
    width:420px; height:420px; object-fit:contain;
    filter:drop-shadow(0 16px 24px rgba(0,0,0,0.42));
  }
  .sticker-img.hero { width:448px; height:448px; }
  .sticker-img.quiz { width:370px; height:370px; }
  .sticker-img.compact-st { width:295px; height:295px; }
  .duo-header {
    width:984px; display:flex; flex-direction:row; align-items:center; justify-content:center; gap:28px;
  }
  .duo-side {
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px;
  }

  /* Scene 1 Hook specifics */
  .callout-bubble {
    background:#FACC15; color:#111111; border:5px solid #111111;
    box-shadow:0 8px 0 #111111; border-radius:26px;
    padding:14px 30px; font-size:36px; font-weight:900;
    transform:rotate(1.4deg);
  }
  .stamp-bad {
    position:absolute; top:-22px; left:24px;
    background:#EF4444; color:#FFFFFF; border:4px solid #111111;
    padding:4px 18px; border-radius:12px; font-size:32px; font-weight:900;
    transform:rotate(-5deg); box-shadow:0 5px 0 #111111;
  }
  .spotlight-halo {
    position:absolute; width:470px; height:470px; border-radius:50%;
    border:6px dashed rgba(250,204,21,0.55);
    background:radial-gradient(circle, rgba(250,204,21,0.22) 0%, rgba(250,204,21,0) 70%);
    pointer-events:none;
  }

  /* Quiz specifics */
  .q-opt {
    width:100%; display:flex; align-items:center; justify-content:flex-start; gap:32px;
    padding:18px 28px; border-radius:24px;
    background:#FFFFFF; border:5px solid #111111; box-shadow:0 8px 0 #111111;
    direction:ltr; unicode-bidi:isolate;
  }
  .q-letter {
    width:62px; height:62px; border-radius:16px;
    background:#111827; color:#FACC15; border:4px solid #111111;
    display:flex; align-items:center; justify-content:center;
    font-family:'Andika',sans-serif; font-size:36px; font-weight:700;
  }
  .q-txt { font-family:'Andika',sans-serif; font-size:48px; font-weight:700; color:#111111; }
  .q-opt.correct { background:#16A34A; border-color:#111111; }
  .q-opt.correct .q-letter { background:#FFFFFF; color:#16A34A; }
  .q-opt.correct .q-txt { color:#FFFFFF; }
  .q-opt.dim .q-letter, .q-opt.dim .q-txt { opacity:0.42; }
  .q-why {
    margin-left:auto; padding:6px 18px; border-radius:14px;
    background:#EF4444; color:#FFFFFF; border:3.5px solid #111111;
    box-shadow:0 4px 0 #111111;
    font-family:'Vazirmatn',sans-serif; font-size:28px; font-weight:900;
    direction:rtl; unicode-bidi:isolate; white-space:nowrap;
    opacity:0; transform:scale(0.7);
  }
  .timer-track {
    width:320px; height:22px; border-radius:999px;
    background:rgba(17,24,39,0.55); border:4px solid #111111; overflow:hidden;
  }
  .timer-bar { height:100%; width:100%; background:#FACC15; transform-origin:right center; }
  .cd-num {
    width:128px; height:128px; border-radius:50%;
    background:#FACC15; color:#111111; border:6px solid #111111;
    box-shadow:0 10px 0 #111111;
    display:flex; align-items:center; justify-content:center;
    font-family:'Lalezar',sans-serif; font-size:78px;
  }
  .confetti-layer { position:absolute; inset:0; pointer-events:none; z-index:45; }
  .cf { position:absolute; width:22px; height:22px; border-radius:6px; border:3px solid #111111; opacity:0; }

  /* Outro Cheat Sheet & Comment Challenge */
  .cheat-row {
    width:100%; display:flex; align-items:center; gap:18px;
    padding:16px 22px; border-radius:20px;
    background:#F8FAFC; border:4px solid #111111;
  }
  .cheat-num {
    width:56px; height:56px; border-radius:16px; flex-shrink:0;
    background:#16A34A; color:#FFFFFF; border:4px solid #111111;
    display:flex; align-items:center; justify-content:center;
    font-size:34px; font-weight:900;
  }
  .cheat-txt { font-size:34px; font-weight:900; color:#111111; line-height:1.4; }
  .cheat-txt .en-inline {
    font-family:'Andika',sans-serif; font-weight:700; color:#1D4ED8;
    direction:ltr; unicode-bidi:isolate; display:inline-block;
  }
  .challenge-box {
    width:100%; padding:24px 28px; border-radius:28px;
    background:#111827; color:#FFFFFF; border:5px solid #FACC15;
    box-shadow:0 10px 0 #111111;
    display:flex; flex-direction:column; align-items:center; gap:14px;
  }
  .ch-en {
    font-family:'Andika',sans-serif; font-size:48px; font-weight:700;
    direction:ltr; unicode-bidi:isolate; color:#FFFFFF;
  }
  .ch-blank {
    display:inline-block; min-width:150px; border-bottom:6px solid #FACC15;
    color:#FACC15; text-align:center;
  }
</style>
</head>
<body>
<div id="stage" data-composition-id="reel-part16-v4" data-duration="176.53" data-width="1080" data-height="1920">
  <div id="progress-track"><div id="progress-fill"></div></div>
  <div class="top-watermark">@Prospect.pro • پایه نهم</div>
  <div class="bottom-bar"></div>

  <!-- Shared SVG Marker Definitions -->
  <svg style="position:absolute;width:0;height:0;overflow:hidden;" aria-hidden="true">
    <defs>
      <marker id="arr-gold" markerWidth="18" markerHeight="18" refX="10" refY="9" orient="auto" markerUnits="userSpaceOnUse">
        <path d="M2,2 L15,9 L2,16 Z" fill="#FACC15" stroke="#111111" stroke-width="2"/>
      </marker>
      <marker id="arr-blue" markerWidth="18" markerHeight="18" refX="10" refY="9" orient="auto" markerUnits="userSpaceOnUse">
        <path d="M2,2 L15,9 L2,16 Z" fill="#38BDF8" stroke="#111111" stroke-width="2"/>
      </marker>
    </defs>
  </svg>

  <div id="camera-rig">

    <!-- SCENE 1: STUDIO POSTER DOUBLE-TRAP HOOK (0.00 -> 11.16) -->
    <section class="scene bg-crimson" id="sc-hook">
      <div class="tex-halftone" style="opacity:0.16;"></div>
      <!-- Bespoke Layered Studio SVG Art Backdrop -->
      <svg style="position:absolute;inset:0;width:1080px;height:1920px;pointer-events:none;z-index:1;" viewBox="0 0 1080 1920" aria-hidden="true">
        <defs>
          <radialGradient id="hk-bloom-top" cx="50%" cy="22%" r="48%">
            <stop offset="0%" stop-color="#FFE600" stop-opacity="0.28"/>
            <stop offset="60%" stop-color="#FF3B6B" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#FF3B6B" stop-opacity="0"/>
          </radialGradient>
          <radialGradient id="hk-bloom-bot" cx="50%" cy="68%" r="40%">
            <stop offset="0%" stop-color="#FACC15" stop-opacity="0.34"/>
            <stop offset="100%" stop-color="#FACC15" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="1080" height="1920" fill="url(#hk-bloom-top)"/>
        <rect width="1080" height="1920" fill="url(#hk-bloom-bot)"/>
        <!-- Subtle comic speed beams -->
        <g opacity="0.11" fill="#FFFFFF">
          <polygon points="0,320 1080,140 1080,220 0,400"/>
          <polygon points="0,1260 1080,1080 1080,1150 0,1330"/>
        </g>
        <!-- Editorial watermark ? / ! -->
        <text x="86" y="420" fill="#FFFFFF" opacity="0.09" font-family="Andika, sans-serif" font-weight="700" font-size="220" transform="rotate(-14 86 420)">?</text>
        <text x="890" y="1380" fill="#FFE600" opacity="0.11" font-family="Andika, sans-serif" font-weight="700" font-size="240" transform="rotate(14 890 1380)">!</text>
        <text x="90" y="1360" fill="#FFFFFF" opacity="0.08" font-family="Andika, sans-serif" font-weight="700" font-size="180" transform="rotate(-12 90 1360)">?</text>
        <!-- Crisp comic 4-point sparkles -->
        <g fill="#FFE600" opacity="0.72">
          <path d="M150 960 L158 984 L182 992 L158 1000 L150 1024 L142 1000 L118 992 L142 984 Z"/>
          <path d="M926 920 L933 940 L953 947 L933 954 L926 974 L919 954 L899 947 L919 940 Z"/>
          <path d="M210 1240 L215 1255 L230 1260 L215 1265 L210 1280 L205 1265 L190 1260 L205 1255 Z"/>
        </g>
      </svg>
      <div class="tex-vignette"></div>
      <div class="hazard-tape" style="top:14px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>

      <div class="kicker" style="background:linear-gradient(135deg,#FEF08A 0%,#FACC15 100%);">
        <span style="display:inline-flex;align-items:center;gap:10px;">
          <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
          تله امتحانی پایه نهم
        </span>
      </div>
      <h1 class="headline" style="font-size:84px;">کدوم جواب کوتاه <span style="color:#FFE600;">درسته؟</span></h1>

      <div class="content-band">
        <div class="hook-paper-card" style="position:relative; width:100%; padding:38px 24px 42px; display:flex; flex-direction:column; align-items:center; gap:26px;">
          <div style="position:absolute; top:-22px; right:30px; background:#0F172A; color:#FFE600; border:4px solid #111111; box-shadow:0 5px 0 #111111; border-radius:14px; padding:4px 22px; font-size:28px; font-weight:900;">سوال برگه امتحان</div>
          <div class="ltr-row">
            <span class="wblock wb-be">Is</span>
            <span class="wblock wb-subj">Ali</span>
            <span class="wblock wb-ing">study<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q">?</span>
          </div>

          <div style="position:relative; width:100%; display:flex; flex-direction:row; align-items:center; justify-content:center; gap:26px; direction:ltr;">
            <div id="hk-opt-a" style="position:relative; flex:1; padding:18px 16px; border-radius:22px; background:#FFFFFF; border:5px solid #111111; box-shadow:0 7px 0 #111111; display:flex; align-items:center; justify-content:center; gap:12px;">
              <span style="width:48px;height:48px;border-radius:13px;background:#38BDF8;color:#0F172A;border:3.5px solid #111111;display:inline-flex;align-items:center;justify-content:center;font-family:'Andika',sans-serif;font-size:32px;font-weight:700;">A</span>
              <span class="ltr" style="font-size:44px;color:#111111;">Yes, he's.</span>
              <svg class="pen-strike" viewBox="0 0 360 90"><path id="hk-pen-a" class="pen-path" style="stroke-width:6.5;opacity:0.92;" d="M 18 76 L 342 14"/></svg>
            </div>

            <div class="hk-vs-badge">یا</div>

            <div id="hk-opt-b" style="position:relative; flex:1; padding:18px 16px; border-radius:22px; background:#FFFFFF; border:5px solid #111111; box-shadow:0 7px 0 #111111; display:flex; align-items:center; justify-content:center; gap:12px;">
              <span style="width:48px;height:48px;border-radius:13px;background:#FACC15;color:#111111;border:3.5px solid #111111;display:inline-flex;align-items:center;justify-content:center;font-family:'Andika',sans-serif;font-size:32px;font-weight:700;">B</span>
              <span class="ltr" style="font-size:44px;color:#111111;">Yes, Ali is.</span>
              <svg class="pen-strike" viewBox="0 0 360 90"><path id="hk-pen-b" class="pen-path" style="stroke-width:6.5;opacity:0.92;" d="M 18 76 L 342 14"/></svg>
            </div>
          </div>

          <div id="hk-both-wrong" style="position:absolute; bottom:-30px; left:50%; transform:translateX(-50%) rotate(-3deg); background:linear-gradient(135deg,#F43F5E 0%,#DC2626 100%); color:#FFFFFF; border:5px solid #111111; box-shadow:0 9px 0 #111111; border-radius:22px; padding:10px 40px; font-size:42px; font-weight:900; white-space:nowrap; opacity:0; z-index:25;">
            هر دوتاش غلطه!
          </div>
        </div>

        <div class="callout-bubble" id="hk-callout" style="background:linear-gradient(135deg,#FEF08A 0%,#FACC15 100%); display:inline-flex; align-items:center; gap:12px;">
          <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
          <span id="hk-callout-txt">سریع یکی رو انتخاب کن...</span>
        </div>

        <div style="position:relative; display:flex; align-items:center; justify-content:center;">
          <div class="spotlight-halo" id="hk-halo" style="width:485px;height:485px;border-color:rgba(254,240,138,0.68);"></div>
          <div class="hk-halo-inner"></div>
          <img class="sticker-img hero live-st" src="assets/stickers/hook_boy.png" alt="دانش‌آموز متعجب">
        </div>
      </div>
    </section>

    <!-- SCENE 2: UNIFIED SINGLE-SENTENCE MORPH (Statement -> Question, 11.91 -> 36.25) -->
    <section class="scene bg-teal" id="sc-recall">
      <div class="tex-grid"></div>
      <div class="tex-vignette"></div>

      <div class="kicker" id="rc-kicker">قدم اول • یادآوری حال استمراری</div>
      <h1 class="headline" id="rc-title">اول جمله خبری رو ببین</h1>

      <div class="content-band">
        <div class="card morph-card">
          <div class="card-tab" id="rc-tab">
            <span class="tab-a" id="rc-tab-a">جمله خبری</span>
            <span class="tab-b" id="rc-tab-b">جمله سوالی</span>
          </div>
          <div class="q-ref-strip" id="rc-ref">جمله خبری: <span class="q-en">Ali is studying.</span></div>
          <div class="morph-track" id="rc-track">
            <svg class="impact-spark" id="rc-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="rc-svg">
              <path id="rc-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="rc-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-subj" id="rc-ali">Ali</div>
            <div class="mtok wb-be" id="rc-is">
              <span class="face-wrap"><span class="face-a" id="rc-is-a">is</span><span class="face-b" id="rc-is-b">Is</span></span>
            </div>
            <div class="mtok wb-ing" id="rc-ing">study<span class="ing-hi">ing</span></div>
            <div class="mtok wb-obj" id="rc-punc">
              <span class="face-wrap"><span class="face-a" id="rc-p-a">.</span><span class="face-b" id="rc-p-b">?</span></span>
            </div>
          </div>
          <div class="cream-box" id="rc-meaning" style="padding:12px 32px; font-size:34px;">
            علی الان در حال درس خواندن است
          </div>
        </div>

        <!-- Bottom Area: Phase 1 Formula -> Phase 2 Callout -->
        <div style="position:relative; width:100%; height:230px; display:flex; align-items:center; justify-content:center;">
          <div class="card" id="rc-formula-card" style="position:absolute; width:100%; padding:26px 20px; display:flex; flex-direction:column; align-items:center; gap:16px; opacity:0;">
            <div style="font-size:34px; font-weight:900; color:#0F766E;">ترتیب انگلیسی (از چپ به راست):</div>
            <div class="ltr-row" style="gap:10px;">
              <span id="rf-1" class="wblock wb-subj sm" style="font-family:'Vazirmatn',sans-serif;font-weight:900;direction:rtl;unicode-bidi:isolate;">فاعل</span>
              <span id="rf-p1" class="ltr" style="font-size:44px;color:#111111;">+</span>
              <span id="rf-2" class="wblock wb-be sm">am / is / are</span>
              <span id="rf-p2" class="ltr" style="font-size:44px;color:#111111;">+</span>
              <span id="rf-3" class="wblock wb-ing sm" style="font-family:'Vazirmatn',sans-serif;font-weight:900;direction:rtl;unicode-bidi:isolate;gap:8px;">فعلِ <span class="ing-hi" style="font-family:'Andika',sans-serif;font-weight:700;margin-left:0;">ing</span> دار</span>
            </div>
          </div>

          <div class="cream-box" id="rc-q-callout" style="position:absolute; width:100%; padding:28px 32px; font-size:38px; line-height:1.45; opacity:0;">
            برای جواب کوتاه، دقیقاً همین جابه‌جایی رو برعکس می‌کنیم
          </div>
        </div>
      </div>
    </section>

    <!-- SCENE 3: CORE SINGLE-STAGE MORPH (Is Ali studying? -> Yes, he is. -> No, he isn't., 36.25 -> 67.19) -->
    <section class="scene bg-blue" id="sc-machine">
      <div class="tex-halftone"></div>
      <div class="tex-vignette"></div>

      <div class="kicker" id="m-kicker">روش جابه‌جایی • مثبت</div>
      <h1 class="headline" id="m-title">اول ضمیر، بعد فعل کمکی</h1>

      <div class="content-band">
        <div class="map-pill" id="m-map" style="opacity:0;">
          <span class="ltr">Ali</span>
          <span class="fa-note">(پسر)</span>
          <span class="arr">→</span>
          <span class="ltr" style="color:#1D4ED8;">he</span>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="m-tab">
            <span class="tab-a" id="m-tab-a">جمله سوالی</span>
            <span class="tab-b" id="m-tab-b">جواب کوتاه مثبت</span>
            <span class="tab-c" id="m-tab-c">جواب کوتاه منفی</span>
          </div>
          <div class="q-ref-strip" id="m-ref">سوال: <span class="q-en">Is Ali studying?</span></div>
          <div class="morph-track" id="m-track">
            <svg class="impact-spark" id="m-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="m-svg">
              <path id="m-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="m-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="m-yn" style="opacity:0;">
              <span class="face-wrap"><span class="face-a" id="m-yn-a">Yes,</span><span class="face-b" id="m-yn-b">No,</span></span>
            </div>
            <div class="mtok wb-be" id="m-aux">
              <span class="face-wrap">
                <span class="face-a" id="m-aux-a">Is</span>
                <span class="face-b" id="m-aux-b">is.</span>
                <span class="face-b" id="m-aux-c">isn't.</span>
              </span>
            </div>
            <div class="mtok wb-subj" id="m-subj">
              <span class="face-wrap"><span class="face-a" id="m-subj-a">Ali</span><span class="face-b" id="m-subj-b">he</span></span>
            </div>
            <div class="mtok wb-ing" id="m-rest">study<span class="ing-hi">ing</span>?</div>
            <div class="mtok wb-neg" id="m-not-fly" style="opacity:0; z-index:25;">not</div>
          </div>
          <div class="morph-labels" id="m-lbls">
            <span class="mlbl" id="m-l1">۱. بله + کاما</span>
            <span class="mlbl" id="m-l2">۲. ضمیر</span>
            <span class="mlbl" id="m-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <!-- Bottom Tip Card: Positive Warning -> Negative Tip -->
        <div style="position:relative; width:100%; height:136px; display:flex; align-items:center; justify-content:center;">
          <div class="card" id="m-warn-pos" style="position:absolute; width:100%; padding:16px 22px; background:#FEF2F2; display:flex; align-items:center; justify-content:center; gap:18px; opacity:0;">
            <span class="wblock wb-bad sm">Yes, he's.
              <svg class="pen-strike" viewBox="0 0 200 80"><path id="m-warn-pen" class="pen-path on-red" d="M 8 68 L 192 12"/></svg>
            </span>
            <div style="display:flex; flex-direction:column; align-items:flex-start; gap:2px; direction:rtl;">
              <span style="font-size:32px; font-weight:900; color:#991B1B;">تو جواب مثبت مخفف نکن!</span>
              <span style="font-size:26px; font-weight:800; color:#B91C1C;">چون کلمه‌ای بعدش نیست، <span class="ltr" style="color:#111111;">is</span> باید کامل بیاد</span>
            </div>
          </div>
          <div class="card" id="m-warn-neg" style="position:absolute; width:100%; padding:16px 22px; background:#F5F3FF; display:flex; align-items:center; justify-content:center; gap:20px; opacity:0;">
            <span class="wblock wb-neg sm">No, he isn't.</span>
            <div style="display:flex; flex-direction:column; align-items:flex-start; gap:2px; direction:rtl;">
              <span style="font-size:32px; font-weight:900; color:#4C1D95;">تو منفی مخفف مجازه</span>
              <span style="font-size:27px; font-weight:800; color:#6D28D9;">شکل کامل هم درسته: <span class="ltr" style="color:#111111;">No, he is not.</span></span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SCENE 4A: YOU SINGULAR MORPH (67.19 -> 83.80) -->
    <section class="scene bg-purple" id="sc-yous">
      <div class="tex-bands"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">استثنای مهم • فاعل you (۱ نفر)</div>
      <h1 class="headline">وقتی با you از یک نفر می‌پرسی</h1>

      <div class="content-band">
        <div class="map-pill" id="ys-map">
          <span class="ltr">you</span>
          <span class="arr">→</span>
          <span class="ltr" style="color:#1D4ED8;">I</span>
          <span style="color:#94A3B8;font-size:32px;">|</span>
          <span class="ltr">are</span>
          <span class="arr">→</span>
          <span class="ltr" style="color:#0284C7;">am</span>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="ys-tab">
            <span class="tab-a" id="ys-tab-a">سوال از تو</span>
            <span class="tab-b" id="ys-tab-b">جواب تو (مثبت)</span>
            <span class="tab-c" id="ys-tab-c">جواب تو (منفی)</span>
          </div>
          <div class="q-ref-strip" id="ys-ref">سوال از تو: <span class="q-en">Are you studying?</span></div>
          <div class="morph-track" id="ys-track">
            <svg class="impact-spark" id="ys-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="ys-svg">
              <path id="ys-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="ys-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="ys-yn" style="opacity:0;">
              <span class="face-wrap"><span class="face-a" id="ys-yn-a">Yes,</span><span class="face-b" id="ys-yn-b">No,</span></span>
            </div>
            <div class="mtok wb-be" id="ys-aux">
              <span class="face-wrap">
                <span class="face-a" id="ys-aux-a">Are</span>
                <span class="face-b" id="ys-aux-b">am.</span>
                <span class="face-b" id="ys-aux-c">not.</span>
              </span>
            </div>
            <div class="mtok wb-subj" id="ys-subj">
              <span class="face-wrap">
                <span class="face-a" id="ys-subj-a">you</span>
                <span class="face-b" id="ys-subj-b">I</span>
                <span class="face-b" id="ys-subj-c">I'm</span>
              </span>
            </div>
            <div class="mtok wb-ing" id="ys-rest">study<span class="ing-hi">ing</span>?</div>
          </div>
          <div class="morph-labels" id="ys-lbls">
            <span class="mlbl" id="ys-l1">۱. بله + کاما</span>
            <span class="mlbl" id="ys-l2">۲. ضمیر</span>
            <span class="mlbl" id="ys-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <div class="sticker-box">
          <div class="sticker-stage"><div class="sticker-shadow"></div><img class="sticker-img live-st" src="assets/stickers/boy_pointing_self.png" alt="نوجوان با اشاره به خودش"></div>
          <div class="speech-bubble" id="ys-bub">من = <span class="en-b">I</span></div>
        </div>
      </div>
    </section>

    <!-- SCENE 4B: RED TRAP (83.80 -> 90.65) -->
    <section class="scene bg-navy" id="sc-trap">
      <div class="tex-grid"></div>
      <div class="tex-vignette"></div>
      <div class="hazard-tape" style="top:14px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>

      <div class="kicker">تله خطرناک امتحان</div>
      <h1 class="headline">این کلمه اصلاً وجود ندارد</h1>

      <div class="content-band">
        <div class="card" style="width:100%; padding:48px 30px; display:flex; flex-direction:column; align-items:center; gap:30px;">
          <span class="wblock wb-bad" id="tr-wrong" style="font-size:86px; padding:18px 44px;">I amn't
            <svg class="pen-strike" viewBox="0 0 320 120"><path id="tr-pen" class="pen-path on-red" d="M 10 105 L 310 15"/></svg>
          </span>
          <div style="font-size:38px; font-weight:900; color:#991B1B; text-align:center;">
            در حالت مخفف فقط این شکل درسته:
          </div>
          <div class="ltr-row" id="tr-right" style="opacity:0; gap:16px;">
            <span class="wblock wb-ok" style="font-size:56px;">No,</span>
            <span class="wblock wb-im" style="font-size:56px;">I'm</span>
            <span class="wblock wb-neg" style="font-size:56px;">not.</span>
          </div>
          <div id="tr-full-note" style="opacity:0; background:#F1F5F9; color:#1E293B; border:4px solid #111111; border-radius:999px; padding:10px 28px; font-size:32px; font-weight:900; direction:rtl;">
            شکل کامل هم کاملاً درسته: <span class="ltr" style="color:#15803D;">No, I am not.</span>
          </div>
        </div>

        <div class="sticker-box">
          <div class="sticker-stage"><div class="sticker-shadow"></div><img class="sticker-img quiz live-st" src="assets/stickers/stop_trap_teen.png" alt="هشدار توقف برای تله امتحانی"></div>
          <div class="speech-bubble">اصلاً نگو <span class="en-b" style="color:#DC2626;">I amn't</span>!</div>
        </div>
      </div>
    </section>

    <!-- SCENE 4C: YOU PLURAL MORPH (90.65 -> 103.84) -->
    <section class="scene bg-indigo" id="sc-youp">
      <div class="tex-halftone"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">استثنای مهم • فاعل you (چند نفر)</div>
      <h1 class="headline">وقتی با you از چند نفر می‌پرسی</h1>

      <div class="content-band">
        <div class="map-pill" id="yp-map">
          <span class="ltr">you</span>
          <span class="fa-note">(چند نفر)</span>
          <span class="arr">→</span>
          <span class="ltr" style="color:#1D4ED8;">we</span>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="yp-tab">
            <span class="tab-a" id="yp-tab-a">سوال از شما</span>
            <span class="tab-b" id="yp-tab-b">جواب شما (مثبت)</span>
            <span class="tab-c" id="yp-tab-c">جواب شما (منفی)</span>
          </div>
          <div class="q-ref-strip" id="yp-ref">سوال از شما: <span class="q-en">Are you watching TV?</span></div>
          <div class="morph-track" id="yp-track">
            <svg class="impact-spark" id="yp-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="yp-svg">
              <path id="yp-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="yp-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="yp-yn" style="opacity:0;">
              <span class="face-wrap"><span class="face-a" id="yp-yn-a">Yes,</span><span class="face-b" id="yp-yn-b">No,</span></span>
            </div>
            <div class="mtok wb-be" id="yp-aux">
              <span class="face-wrap">
                <span class="face-a" id="yp-aux-a">Are</span>
                <span class="face-b" id="yp-aux-b">are.</span>
                <span class="face-b" id="yp-aux-c">aren't.</span>
              </span>
            </div>
            <div class="mtok wb-subj" id="yp-subj">
              <span class="face-wrap"><span class="face-a" id="yp-subj-a">you</span><span class="face-b" id="yp-subj-b">we</span></span>
            </div>
            <div id="yp-rest" style="position:absolute; top:52px; left:0; display:inline-flex; align-items:center; gap:8px; height:98px;">
              <span class="wblock wb-ing sm" style="height:98px;box-shadow:0 7px 0 #111111;">watch<span class="ing-hi">ing</span></span>
              <span class="wblock wb-obj sm" style="height:98px;box-shadow:0 7px 0 #111111;">TV?</span>
            </div>
            <div class="mtok wb-neg" id="yp-not-fly" style="opacity:0; z-index:25;">not</div>
          </div>
          <div class="morph-labels" id="yp-lbls">
            <span class="mlbl" id="yp-l1">۱. بله + کاما</span>
            <span class="mlbl" id="yp-l2">۲. ضمیر</span>
            <span class="mlbl" id="yp-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <div class="sticker-box">
          <div class="sticker-stage"><div class="sticker-shadow"></div><img class="sticker-img live-st" src="assets/stickers/two_friends_we.png" alt="دو دوست"></div>
          <div class="speech-bubble" id="yp-bub">ما = <span class="en-b">we</span></div>
        </div>
      </div>
    </section>

    <!-- SCENE 5A: YOUR MOTHER -> SHE MORPH (103.84 -> 119.10) -->
    <section class="scene bg-orange" id="sc-she">
      <div class="tex-bands"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">مثال ۱ • اسم مفرد</div>
      <h1 class="headline">وقتی فاعل یک خانم باشه</h1>

      <div class="content-band">
        <div class="duo-header">
          <div class="sticker-stage"><div class="sticker-shadow" style="width:200px;"></div><img class="sticker-img compact-st live-st" src="assets/stickers/mother_cooking.png" alt="مادر در حال آشپزی"></div>
          <div class="duo-side">
            <div class="map-pill" id="sh-map">
              <span class="ltr">your mother</span>
              <span class="arr">→</span>
              <span class="ltr" style="color:#1D4ED8;">she</span>
            </div>
            <div class="speech-bubble" id="sh-bub">مامان = <span class="en-b">she</span></div>
          </div>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="sh-tab">
            <span class="tab-a" id="sh-tab-a">جمله سوالی</span>
            <span class="tab-b" id="sh-tab-b">جواب کوتاه مثبت</span>
            <span class="tab-c" id="sh-tab-c">جواب کوتاه منفی</span>
          </div>
          <div class="q-ref-strip" id="sh-ref">سوال: <span class="q-en">Is your mother cooking dinner?</span></div>
          <div class="morph-track" id="sh-track">
            <svg class="impact-spark" id="sh-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="sh-svg">
              <path id="sh-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="sh-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="sh-yn" style="opacity:0;">Yes,</div>
            <div class="mtok wb-be compact" id="sh-aux">
              <span class="face-wrap"><span class="face-a" id="sh-aux-a">Is</span><span class="face-b" id="sh-aux-b">is.</span></span>
            </div>
            <div class="mtok wb-subj compact" id="sh-subj">
              <span class="face-wrap"><span class="face-a" id="sh-subj-a">your mother</span><span class="face-b" id="sh-subj-b">she</span></span>
            </div>
            <div id="sh-rest" style="position:absolute; top:52px; left:0; display:inline-flex; align-items:center; gap:8px; height:98px;">
              <span class="wblock wb-ing sm" style="height:98px;box-shadow:0 7px 0 #111111;">cook<span class="ing-hi">ing</span></span>
              <span class="wblock wb-obj sm" style="height:98px;box-shadow:0 7px 0 #111111;">dinner?</span>
            </div>
          </div>
          <div class="morph-labels" id="sh-lbls">
            <span class="mlbl" id="sh-l1">۱. بله + کاما</span>
            <span class="mlbl" id="sh-l2">۲. ضمیر</span>
            <span class="mlbl" id="sh-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <div class="card" id="sh-warn-name" style="width:100%; padding:14px 20px; background:#FEF2F2; display:flex; align-items:center; justify-content:center; gap:16px; opacity:0;">
          <span class="wblock wb-bad sm" style="font-size:34px; padding:8px 16px;">Yes, your mother is.
            <svg class="pen-strike" viewBox="0 0 320 80"><path id="sh-warn-pen" class="pen-path on-red" d="M 8 68 L 312 12"/></svg>
          </span>
          <span style="font-size:30px; font-weight:900; color:#991B1B; direction:rtl;">اسم رو تکرار نکن!</span>
        </div>
      </div>
    </section>

    <!-- SCENE 5B: THE CAT -> IT MORPH (119.10 -> 127.15) -->
    <section class="scene bg-teal" id="sc-it">
      <div class="tex-dots"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">مثال ۲ • حیوان یا شیء مفرد</div>
      <h1 class="headline">مثال ۲: حیوان یا شیء مفرد</h1>

      <div class="content-band">
        <div class="map-pill" id="it-map">
          <span class="ltr">the cat</span>
          <span class="fa-note">(۱ حیوان)</span>
          <span class="arr">→</span>
          <span class="ltr" style="color:#1D4ED8;">it</span>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="it-tab">
            <span class="tab-a" id="it-tab-a">جمله سوالی</span>
            <span class="tab-b" id="it-tab-b">جواب کوتاه مثبت</span>
            <span class="tab-c" id="it-tab-c">جواب کوتاه منفی</span>
          </div>
          <div class="q-ref-strip" id="it-ref">سوال: <span class="q-en">Is the cat sleeping?</span></div>
          <div class="morph-track" id="it-track">
            <svg class="impact-spark" id="it-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="it-svg">
              <path id="it-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="it-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="it-yn" style="opacity:0;">Yes,</div>
            <div class="mtok wb-be" id="it-aux">
              <span class="face-wrap"><span class="face-a" id="it-aux-a">Is</span><span class="face-b" id="it-aux-b">is.</span></span>
            </div>
            <div class="mtok wb-subj" id="it-subj">
              <span class="face-wrap"><span class="face-a" id="it-subj-a">the cat</span><span class="face-b" id="it-subj-b">it</span></span>
            </div>
            <div class="mtok wb-ing" id="it-rest">sleep<span class="ing-hi">ing</span>?</div>
          </div>
          <div class="morph-labels" id="it-lbls">
            <span class="mlbl" id="it-l1">۱. بله + کاما</span>
            <span class="mlbl" id="it-l2">۲. ضمیر</span>
            <span class="mlbl" id="it-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <div class="sticker-box">
          <div class="sticker-stage"><div class="sticker-shadow"></div><img class="sticker-img live-st" src="assets/stickers/cat_sleeping.png" alt="گربه در حال خواب"></div>
          <div class="speech-bubble" id="it-bub">فقط ۱ گربه = <span class="en-b">it</span></div>
        </div>
      </div>
    </section>

    <!-- SCENE 5C: ALI AND REZA -> THEY MORPH (127.15 -> 138.93) -->
    <section class="scene bg-blue" id="sc-they">
      <div class="tex-halftone"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">مثال ۳ • اسم جمع</div>
      <h1 class="headline">وقتی فاعل دو نفر باشن</h1>

      <div class="content-band">
        <div class="duo-header">
          <div class="sticker-stage"><div class="sticker-shadow" style="width:200px;"></div><img class="sticker-img compact-st live-st" src="assets/stickers/two_boys_packing.png" alt="دو پسر در حال بستن چمدان"></div>
          <div class="duo-side">
            <div class="map-pill" id="th-map">
              <span class="ltr">Ali and Reza</span>
              <span class="arr">→</span>
              <span class="ltr" style="color:#1D4ED8;">they</span>
            </div>
            <div class="speech-bubble" id="th-bub">علی و رضا = <span class="en-b">they</span></div>
          </div>
        </div>

        <div class="card morph-card">
          <div class="card-tab blue" id="th-tab">
            <span class="tab-a" id="th-tab-a">جمله سوالی</span>
            <span class="tab-b" id="th-tab-b">جواب کوتاه مثبت</span>
            <span class="tab-c" id="th-tab-c">جواب کوتاه منفی</span>
          </div>
          <div class="q-ref-strip" id="th-ref">سوال: <span class="q-en">Are Ali and Reza packing?</span></div>
          <div class="morph-track" id="th-track">
            <svg class="impact-spark" id="th-spark" viewBox="0 0 120 120">
              <line x1="60" y1="6" x2="60" y2="26" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="60" y1="94" x2="60" y2="114" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="6" y1="60" x2="26" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="94" y1="60" x2="114" y2="60" stroke="#FACC15" stroke-width="8" stroke-linecap="round"/>
              <line x1="20" y1="20" x2="34" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="86" y1="86" x2="100" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="100" y1="20" x2="86" y2="34" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
              <line x1="34" y1="86" x2="20" y2="100" stroke="#38BDF8" stroke-width="6" stroke-linecap="round"/>
            </svg>
            <svg class="morph-svg" id="th-svg">
              <path id="th-arc-top" fill="none" stroke="#FACC15" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-gold)" opacity="0"/>
              <path id="th-arc-bot" fill="none" stroke="#38BDF8" stroke-width="7" stroke-dasharray="12 10" stroke-linecap="round" marker-end="url(#arr-blue)" opacity="0"/>
            </svg>
            <div class="mtok wb-ok" id="th-yn" style="opacity:0;">
              <span class="face-wrap"><span class="face-a" id="th-yn-a">Yes,</span><span class="face-b" id="th-yn-b">No,</span></span>
            </div>
            <div class="mtok wb-be compact" id="th-aux">
              <span class="face-wrap">
                <span class="face-a" id="th-aux-a">Are</span>
                <span class="face-b" id="th-aux-b">are.</span>
                <span class="face-b" id="th-aux-c">aren't.</span>
              </span>
            </div>
            <div class="mtok wb-subj compact" id="th-subj">
              <span class="face-wrap"><span class="face-a" id="th-subj-a">Ali and Reza</span><span class="face-b" id="th-subj-b">they</span></span>
            </div>
            <div class="mtok wb-ing compact" id="th-rest">pack<span class="ing-hi">ing</span>?</div>
            <div class="mtok wb-neg compact" id="th-not-fly" style="opacity:0; z-index:25;">not</div>
          </div>
          <div class="morph-labels" id="th-lbls">
            <span class="mlbl" id="th-l1">۱. بله + کاما</span>
            <span class="mlbl" id="th-l2">۲. ضمیر</span>
            <span class="mlbl" id="th-l3">۳. فعل کمکی</span>
          </div>
        </div>

        <div class="cream-box" style="padding:14px 30px; font-size:34px;">جمعِ انسان، حیوان یا شیء ← <span class="ltr" style="color:#1D4ED8;">they</span></div>
      </div>
    </section>

    <!-- SCENE 6: SAVEABLE 3-STEP CHEAT SHEET (138.93 -> 149.00) -->
    <section class="scene bg-green" id="sc-outro">
      <div class="tex-ripples">
        <div class="rc" style="width:720px;height:720px;"></div>
        <div class="rc-dash" style="width:1040px;height:1040px;"></div>
        <div class="rc" style="width:1380px;height:1380px;"></div>
      </div>
      <div class="tex-vignette"></div>

      <div class="kicker">جمع‌بندی شب امتحان</div>
      <h1 class="headline">همه‌چیز تو ۳ قدم ساده</h1>

      <div class="content-band">
        <div class="card" id="out-sheet" style="width:100%; padding:32px 26px; display:flex; flex-direction:column; gap:22px;">
          <div class="cheat-row" id="cr-1">
            <span class="cheat-num">۱</span>
            <span class="cheat-txt">در جواب کوتاه فقط به ۲ کلمه اول نیاز داریم (ادامه جمله تکرار نمیشه).</span>
          </div>
          <div class="cheat-row" id="cr-2">
            <span class="cheat-num">۲</span>
            <span class="cheat-txt">اسم رو تکرار نکن؛ اسم یا <span class="en-inline">you</span> رو تبدیل به ضمیر کن:<br><span class="en-inline" style="display:inline-block; margin-top:4px;">I / we / he / she / it / they</span></span>
          </div>
          <div class="cheat-row" id="cr-3">
            <span class="cheat-num">۳</span>
            <span class="cheat-txt">بعد <span class="en-inline">Yes/No</span> + کاما: ضمیر + فعل کمکی (<span class="en-inline">am/is/are</span>). تو <span class="en-inline">Yes</span> مخفف نکن!</span>
          </div>
        </div>

        <div class="cream-box" id="out-save-pill" style="padding:18px 34px; font-size:36px; display:inline-flex; align-items:center; gap:14px; opacity:0;">
          <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
          این صفحه رو سیو کن شب امتحان لازمت میشه
        </div>
      </div>
    </section>

    <!-- SCENE 7: FINAL 3-OPTION COMMENT CHALLENGE (Merged Practice + CTA, 149.00 -> 160.50) -->
    <section class="scene bg-amber" id="sc-quiz">
      <div class="tex-rays" id="quiz-rays"></div>
      <div class="tex-vignette"></div>

      <div class="kicker">چالش کامنت • ببینم یاد گرفتی؟</div>
      <h1 class="headline">کدوم جواب کوتاه درسته؟</h1>

      <div class="content-band">
        <div class="card" style="width:100%; padding:24px 20px; display:flex; flex-direction:column; align-items:center; gap:14px;">
          <div style="font-size:32px; font-weight:900; color:#475569;">سوال امتحانی:</div>
          <div class="ltr-row" id="qz-qrow" style="gap:10px;">
            <span class="wblock wb-be sm">Is</span>
            <span class="wblock wb-subj sm">Reza</span>
            <span class="wblock wb-ing sm">play<span class="ing-hi">ing</span></span>
            <span class="wblock wb-obj sm">football</span>
            <span class="wblock wb-q sm">?</span>
          </div>
        </div>

        <div style="width:100%; display:flex; flex-direction:column; gap:16px;">
          <div class="q-opt" id="qo-a"><span class="q-letter">A</span><span class="q-txt">Yes, he's.</span></div>
          <div class="q-opt" id="qo-b"><span class="q-letter">B</span><span class="q-txt">Yes, Reza is.</span></div>
          <div class="q-opt" id="qo-c"><span class="q-letter">C</span><span class="q-txt">Yes, he is.</span></div>
        </div>

        <div style="width:100%; display:flex; align-items:center; justify-content:center; gap:26px;">
          <img class="sticker-img quiz live-st" style="width:320px;height:320px;" src="assets/stickers/reza_football.png" alt="رضا در حال فوتبال">
          <div class="challenge-box" id="out-chal" style="width:auto; flex:1; padding:22px 24px; gap:10px;">
            <div style="background:#FACC15; color:#111111; border:4px solid #111111; padding:6px 22px; border-radius:999px; font-size:30px; font-weight:900;">
              حرف گزینه درست رو کامنت کن
            </div>
            <div style="font-family:'Andika',sans-serif; font-size:52px; font-weight:700; color:#FACC15; direction:ltr; unicode-bidi:isolate;">
              A &nbsp;/&nbsp; B &nbsp;/&nbsp; C
            </div>
            <div style="font-size:28px; font-weight:800; color:#E2E8F0;">سیو کن و بفرست برای همکلاسیت</div>
          </div>
        </div>
      </div>
    </section>

  </div>

  <!-- Live Synchronized Subtitle Pill -->
  <div id="sub-wrap"><div class="sub-item" id="sub-text">نصف بچه‌ها این <span class="fa-hi">اشتباه</span> رو می‌نویسن</div></div>
</div>

<script src="assets/js/gsap.min.js"></script>
<script>
const TOTAL = 176.53;
const tl = gsap.timeline({ paused: true });
const TRACK_W = 936;

// Measure a token's natural width while hidden/visible
function mWidth(id) {
  return document.getElementById(id).offsetWidth;
}

// Compute centered LTR left-positions for an array of widths with gap
function centeredRow(widths, gap) {
  const total = widths.reduce((a, b) => a + b, 0) + gap * (widths.length - 1);
  let x = (TRACK_W - total) / 2;
  const xs = [];
  for (const w of widths) {
    xs.push(x);
    x += w + gap;
  }
  return xs;
}

// Prep SVG path for stroke-dashoffset drawing
function prepPath(id, d) {
  const el = document.getElementById(id);
  if (!el) return 0;
  if (d) el.setAttribute('d', d);
  const len = el.getTotalLength();
  el.style.strokeDasharray = len;
  el.style.strokeDashoffset = len;
  return len;
}

function prepAllPens() {
  document.querySelectorAll('.pen-path').forEach(p => {
    const len = p.getTotalLength();
    p.style.strokeDasharray = len;
    p.style.strokeDashoffset = len;
    p.style.opacity = '0';
  });
}

function setSub(html, t) {
  tl.call(() => { document.getElementById('sub-text').innerHTML = html; }, [], t);
}

function enterScene(id, t, mode = 'rise') {
  tl.set('.scene', { autoAlpha: 0, x: 0, y: 0, scale: 1 }, t);
  if (mode === 'punch') {
    tl.fromTo(id, { autoAlpha: 0, scale: 1.12 }, { autoAlpha: 1, scale: 1, duration: 0.20, ease: 'power3.out', immediateRender: false }, t);
  } else if (mode === 'whip-left') {
    tl.fromTo(id, { autoAlpha: 0, x: 220 }, { autoAlpha: 1, x: 0, duration: 0.22, ease: 'power3.out', immediateRender: false }, t);
  } else if (mode === 'drop') {
    tl.fromTo(id, { autoAlpha: 0, y: -48, scale: 0.96 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.22, ease: 'power3.out', immediateRender: false }, t);
  } else {
    tl.fromTo(id, { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 0, duration: 0.18, ease: 'power3.out', immediateRender: false }, t);
  }
}

function beatPulse(target, t) {
  tl.to(target, { scale: 1.09, y: -6, duration: 0.18, ease: 'power2.out' }, t);
  tl.to(target, { scale: 1, y: 0, duration: 0.24, ease: 'power2.inOut' }, t + 0.38);
}

function camPunch(t) {
  tl.to('#camera-rig', { scale: 1.035, duration: 0.16, ease: 'power2.out' }, t);
  tl.to('#camera-rig', { scale: 1.0, duration: 0.24, ease: 'power2.inOut' }, t + 0.16);
}

function camShake(t) {
  tl.to('#camera-rig', { x: -10, duration: 0.05 }, t);
  tl.to('#camera-rig', { x: 10, duration: 0.05 }, t + 0.05);
  tl.to('#camera-rig', { x: -6, duration: 0.05 }, t + 0.10);
  tl.to('#camera-rig', { x: 0, duration: 0.06 }, t + 0.15);
}

function popSpark(sparkId, cx, cy, t) {
  const el = document.getElementById(sparkId);
  if (!el) return;
  tl.set(el, { left: cx, top: cy }, t);
  tl.fromTo(el,
    { opacity: 0, scale: 0.35, rotation: -18 },
    { opacity: 1, scale: 1.18, rotation: 14, duration: 0.18, ease: 'power2.out', immediateRender: false },
    t
  );
  tl.to(el, { opacity: 0, scale: 1.45, duration: 0.22, ease: 'power1.in' }, t + 0.18);
}

function strikePen(penId, t) {
  tl.set(penId, { opacity: 1 }, t);
  tl.to(penId, { strokeDashoffset: 0, duration: 0.34, ease: 'power2.out' }, t);
}

/**
 * Single-Stage Kinetic Short-Answer Morph!
 * Transforms [Aux] [Subj] [Rest] IN PLACE on ONE hero bar:
 *  1) tStrike: strike [Rest] with diagonal red pen -> collapse & fade [Rest] + reveal quiet q-ref strip
 *  2) tMorph:  flip [Subj] in place (noun/you -> pronoun) via scaleX 1->0->1; if morphAuxToo (Are->am), flip [Aux] too
 *  3) tSwap:   draw live swap arcs + physically arc [Subj] UP-LEFT & [Aux] DOWN-RIGHT (lowercase) + slide in [Yes,] from left + show 3 labels
 *  4) tNeg (optional): flip [Yes,] -> [No,] (red) and [Aux] -> negative (purple) in place
 */
function setupShortAnswerMorph(cfg) {
  const { p, tEnter, tStrike, tMorph, tSwap, tNeg, morphAuxToo, negSubjMerge } = cfg;
  const auxEl = document.getElementById(p + '-aux');
  const subjEl = document.getElementById(p + '-subj');
  const restEl = document.getElementById(p + '-rest');
  const ynEl = document.getElementById(p + '-yn');
  const mapEl = document.getElementById(p + '-map');
  const bubEl = document.getElementById(p + '-bub');
  const notFlyEl = document.getElementById(p + '-not-fly');

  // Measure initial question token widths
  const wAux = auxEl.offsetWidth;
  const wSubjInit = subjEl.offsetWidth;
  const wRest = restEl.offsetWidth;
  const wYn = Math.max(ynEl.offsetWidth, 165);

  // Initial row: [Aux] [Subj] [Rest]
  const gapInit = 16;
  const [xAux0, xSubj0, xRest0] = centeredRow([wAux, wSubjInit, wRest], gapInit);

  // Pre-hide question tokens & answer hints at t=0 (zero spoilers, true word-by-word build!)
  tl.set(auxEl,  { x: xAux0,  y: 26, opacity: 0, scale: 0.82 }, 0);
  tl.set(subjEl, { x: xSubj0, y: 26, opacity: 0, scale: 0.82 }, 0);
  tl.set(restEl, { x: xRest0, y: 26, opacity: 0, scale: 0.82 }, 0);
  tl.set(ynEl,   { x: -120,   y: 0,  opacity: 0, scale: 0.85 }, 0);
  if (mapEl) tl.set(mapEl, { opacity: 0, scale: 0.82, y: 12 }, 0);
  if (bubEl) tl.set(bubEl, { opacity: 0, scale: 0.82, y: 12 }, 0);
  if (notFlyEl) tl.set(notFlyEl, { opacity: 0, scale: 0.8 }, 0);

  // STEP 0: Build the Question WORD-BY-WORD right after scene enters!
  tl.to([auxEl, subjEl, restEl], {
    opacity: 1, y: 0, scale: 1,
    duration: 0.28, stagger: 0.20, ease: 'back.out(1.6)'
  }, tEnter + 0.25);

  // Mid row after [Rest] steps aside, then Tight row after [Subj] morphs to pronoun
  const wSubjPron = 160;
  const wAuxFinal = 175;
  const [xAuxMid, xSubjMid] = centeredRow([wAux, wSubjInit], 22);
  const [xAuxTight, xSubjTight] = centeredRow([morphAuxToo ? wAuxFinal : wAux, wSubjPron], 22);

  // Final 3-slot row: [Yes,] [Pronoun] [Aux.]
  const [xYnF, xSubjF, xAuxF] = centeredRow([wYn, wSubjPron, wAuxFinal], 26);

  // Position the 3 bottom step labels directly under the final 3 token centers
  document.getElementById(p + '-l1').style.left = (xYnF + wYn / 2) + 'px';
  document.getElementById(p + '-l2').style.left = (xSubjF + wSubjPron / 2) + 'px';
  document.getElementById(p + '-l3').style.left = (xAuxF + wAuxFinal / 2) + 'px';

  // Exact SVG swap arcs anchored to POST-MORPH centers (xSubjTight & xAuxTight) -> final centers!
  const cxSubjStart = xSubjTight + wSubjPron / 2;
  const cxAuxStart  = xAuxTight + (morphAuxToo ? wAuxFinal : wAux) / 2;
  const cxSubjF     = xSubjF + wSubjPron / 2;
  const cxAuxF      = xAuxF + wAuxFinal / 2;

  const dTop = `M ${cxSubjStart} 44 Q ${(cxSubjStart + cxSubjF) / 2} -18 ${cxSubjF} 42`;
  const dBot = `M ${cxAuxStart} 158 Q ${(cxAuxStart + cxAuxF) / 2} 214 ${cxAuxF} 160`;
  prepPath(p + '-arc-top', dTop);
  prepPath(p + '-arc-bot', dBot);

  // STEP 1: Gently dim & step aside [Rest] (not repeated in short answers), glide [Aux]+[Subj] to center
  tl.to(restEl, { opacity: 0.28, duration: 0.28, ease: 'power1.out' }, tStrike);
  tl.to(restEl, { opacity: 0, x: xRest0 + 42, scale: 0.84, duration: 0.42, ease: 'power2.in' }, tStrike + 0.48);
  tl.to('#' + p + '-ref', { opacity: 1, duration: 0.32 }, tStrike + 0.60);
  tl.to(auxEl,  { x: xAuxMid,  duration: 0.42, ease: 'power2.inOut' }, tStrike + 0.65);
  tl.to(subjEl, { x: xSubjMid, duration: 0.42, ease: 'power2.inOut' }, tStrike + 0.65);

  // STEP 2: Reveal map-pill & speech-bubble RIGHT ON MORPH (zero early spoiler!) + flip [Subj] -> pronoun
  if (mapEl) {
    tl.to(mapEl, { opacity: 1, scale: 1, y: 0, duration: 0.30, ease: 'back.out(1.8)' }, tMorph - 0.15);
  }
  if (bubEl) {
    tl.to(bubEl, { opacity: 1, scale: 1, y: 0, duration: 0.30, ease: 'back.out(1.8)' }, tMorph + 0.05);
  }
  tl.to(subjEl, { scaleX: 0.05, duration: 0.18, ease: 'power2.in' }, tMorph);
  tl.set('#' + p + '-subj-a', { opacity: 0 }, tMorph + 0.18);
  tl.set('#' + p + '-subj-b', { opacity: 1 }, tMorph + 0.18);
  tl.set(subjEl, { width: wSubjPron }, tMorph + 0.18);
  tl.to(auxEl,  { x: xAuxTight,  duration: 0.24, ease: 'power2.out' }, tMorph + 0.18);
  tl.to(subjEl, { x: xSubjTight, scaleX: 1, duration: 0.24, ease: 'back.out(1.8)' }, tMorph + 0.18);
  popSpark(p + '-spark', xSubjTight + wSubjPron / 2, 100, tMorph + 0.18);

  if (morphAuxToo) {
    tl.to(auxEl, { scaleX: 0.05, duration: 0.18, ease: 'power2.in' }, tMorph + 0.25);
    tl.set('#' + p + '-aux-a', { opacity: 0 }, tMorph + 0.43);
    tl.set('#' + p + '-aux-b', { opacity: 1 }, tMorph + 0.43);
    tl.set(auxEl, { width: wAuxFinal }, tMorph + 0.43);
    tl.to(auxEl, { scaleX: 1, duration: 0.22, ease: 'back.out(1.8)' }, tMorph + 0.43);
  }

  // STEP 3: Physical Mid-Air Swap + Live Curved Arcs + [Yes,] Slide-In
  tl.set(['#' + p + '-arc-top', '#' + p + '-arc-bot'], { opacity: 1 }, tSwap - 0.25);
  tl.to('#' + p + '-arc-top', { strokeDashoffset: 0, duration: 0.42, ease: 'power2.out' }, tSwap - 0.25);
  tl.to('#' + p + '-arc-bot', { strokeDashoffset: 0, duration: 0.42, ease: 'power2.out' }, tSwap - 0.15);

  // [Subj] arcs UP & LEFT into Slot 2
  tl.to(subjEl, { x: xSubjF, duration: 0.56, ease: 'power2.inOut' }, tSwap);
  tl.to(subjEl, { y: -46, duration: 0.28, ease: 'power2.out' }, tSwap);
  tl.to(subjEl, { y: 0,   duration: 0.28, ease: 'power2.in' }, tSwap + 0.28);

  // [Aux] arcs DOWN & RIGHT into Slot 3 (and lowercases Is->is. / Are->are.)
  tl.to(auxEl, { x: xAuxF, width: wAuxFinal, duration: 0.56, ease: 'power2.inOut' }, tSwap);
  tl.to(auxEl, { y: 46, duration: 0.28, ease: 'power2.out' }, tSwap);
  tl.to(auxEl, { y: 0,  duration: 0.28, ease: 'power2.in' }, tSwap + 0.28);
  if (!morphAuxToo) {
    tl.set('#' + p + '-aux-a', { opacity: 0 }, tSwap + 0.28);
    tl.set('#' + p + '-aux-b', { opacity: 1 }, tSwap + 0.28);
  }

  // [Yes,] slides in from left into Slot 1
  tl.fromTo(ynEl,
    { x: xYnF - 90, opacity: 0, scale: 0.78 },
    { x: xYnF, opacity: 1, scale: 1, width: wYn, duration: 0.36, ease: 'back.out(1.7)', immediateRender: false },
    tSwap + 0.34
  );

  // Fade out transient swap arcs softly & reveal 3 bottom step labels
  tl.to(['#' + p + '-arc-top', '#' + p + '-arc-bot'], { opacity: 0.35, duration: 0.3 }, tSwap + 0.65);
  tl.to('#' + p + '-lbls', { opacity: 1, duration: 0.28 }, tSwap + 0.55);
  popSpark(p + '-spark', xYnF + wYn / 2, 100, tSwap + 0.42);
  // Flip card-tab from 'جمله سوالی' (blue) -> 'جواب کوتاه مثبت' (green)
  tl.set('#' + p + '-tab-a', { opacity: 0 }, tSwap + 0.25);
  tl.set('#' + p + '-tab-b', { opacity: 1 }, tSwap + 0.25);
  tl.to('#' + p + '-tab', { backgroundColor: '#16A34A', scale: 1.06, duration: 0.16, ease: 'power2.out' }, tSwap + 0.25);
  tl.to('#' + p + '-tab', { scale: 1, duration: 0.18, ease: 'power2.inOut' }, tSwap + 0.41);

  // STEP 4 (Optional): TRUE KINETIC NEGATIVE CONSTRUCTION!
  if (tNeg) {
    // Flip Yes, -> No, first
    tl.to(ynEl, { scale: 0.82, duration: 0.14, ease: 'power2.in' }, tNeg);
    tl.set('#' + p + '-yn-a', { opacity: 0 }, tNeg + 0.14);
    tl.set('#' + p + '-yn-b', { opacity: 1 }, tNeg + 0.14);
    tl.set(ynEl, { backgroundColor: '#EF4444', color: '#FFFFFF' }, tNeg + 0.14);
    tl.to(ynEl, { scale: 1, duration: 0.24, ease: 'back.out(2)' }, tNeg + 0.14);

    if (negSubjMerge) {
      // Physical I + am fusion -> [I'm], then [not.] slides in cleanly from the right!
      tl.to(auxEl, { x: xSubjF + 48, scale: 0.85, opacity: 0.5, duration: 0.26, ease: 'power2.in' }, tNeg + 0.12);
      tl.set('#' + p + '-subj-b', { opacity: 0 }, tNeg + 0.36);
      tl.set('#' + p + '-subj-c', { opacity: 1 }, tNeg + 0.36);
      tl.set(subjEl, { backgroundColor: '#0284C7', color: '#FFFFFF' }, tNeg + 0.36);
      tl.fromTo(subjEl, { scale: 1.18 }, { scale: 1, duration: 0.28, ease: 'back.out(2)', immediateRender: false }, tNeg + 0.36);
      popSpark(p + '-spark', xSubjF + wSubjPron / 2, 100, tNeg + 0.36);

      // Slide purple [not.] in from right into Slot 3
      tl.set('#' + p + '-aux-b', { opacity: 0 }, tNeg + 0.36);
      tl.set('#' + p + '-aux-c', { opacity: 1 }, tNeg + 0.36);
      tl.set(auxEl, { backgroundColor: '#7C3AED', color: '#FFFFFF', x: xAuxF + 160, opacity: 0, scale: 0.85 }, tNeg + 0.36);
      tl.to(auxEl, { x: xAuxF, opacity: 1, scale: 1, duration: 0.34, ease: 'back.out(1.7)' }, tNeg + 0.38);
      popSpark(p + '-spark', xAuxF + wAuxFinal / 2, 100, tNeg + 0.54);
    } else if (notFlyEl) {
      // Physical [not] flies in from the right and fuses into [is.]/[are.] -> [isn't.]/[aren't.]!
      tl.fromTo(notFlyEl,
        { x: xAuxF + 210, y: 0, opacity: 0, scale: 0.85 },
        { x: xAuxF + 46, y: 0, opacity: 1, scale: 1, duration: 0.34, ease: 'power2.in', immediateRender: false },
        tNeg + 0.10
      );
      tl.to(notFlyEl, { opacity: 0, scale: 0.45, duration: 0.12 }, tNeg + 0.42);
      tl.set('#' + p + '-aux-b', { opacity: 0 }, tNeg + 0.44);
      tl.set('#' + p + '-aux-c', { opacity: 1 }, tNeg + 0.44);
      tl.set(auxEl, { backgroundColor: '#7C3AED', color: '#FFFFFF' }, tNeg + 0.44);
      tl.fromTo(auxEl, { scale: 1.18 }, { scale: 1, duration: 0.28, ease: 'back.out(2)', immediateRender: false }, tNeg + 0.44);
      popSpark(p + '-spark', xAuxF + wAuxFinal / 2, 100, tNeg + 0.44);
    }

    tl.call(() => {
      document.getElementById(p + '-l1').textContent = '۱. نه + کاما';
      if (negSubjMerge) {
        document.getElementById(p + '-l2').textContent = '۲. ضمیر + am';
        document.getElementById(p + '-l3').textContent = '۳. منفی‌ساز';
      } else {
        document.getElementById(p + '-l3').textContent = '۳. فعل کمکی منفی';
      }
    }, [], tNeg + 0.44);

    // Flip card-tab -> 'جواب کوتاه منفی' (purple)
    tl.set('#' + p + '-tab-b', { opacity: 0 }, tNeg + 0.20);
    tl.set('#' + p + '-tab-c', { opacity: 1 }, tNeg + 0.20);
    tl.to('#' + p + '-tab', { backgroundColor: '#7C3AED', duration: 0.22 }, tNeg + 0.20);
  }
}

function buildTimeline() {
  prepAllPens();

  // Progress bar + quiz sunburst slow spin
  tl.to('#progress-fill', { width: '100%', duration: TOTAL, ease: 'none' }, 0);
  tl.to('#quiz-rays', { rotation: 50, duration: 25, ease: 'none' }, 138.9);

  // Ambient Background Drift (subtle living texture across the entire video)
  tl.to('.tex-dots, .tex-grid, .tex-halftone', { x: 44, y: 44, duration: TOTAL, ease: 'none' }, 0);
  tl.to('.tex-bands', { x: 48, y: 36, duration: TOTAL, ease: 'none' }, 0);

  // Inject 3 subtle 4-point comic corner sparkles per scene + gentle finite pulse
  const starSVG = '<svg width="34" height="34" viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="#FACC15"/></svg>';
  document.querySelectorAll('.scene').forEach((sc, idx) => {
    const coords = [
      { left: '46px', top: '268px' },
      { right: '48px', top: '290px' },
      { left: '54px', bottom: '390px' }
    ];
    coords.forEach((pos, j) => {
      const sp = document.createElement('div');
      sp.className = 'amb-spark';
      sp.innerHTML = starSVG;
      Object.assign(sp.style, pos);
      sc.appendChild(sp);
      tl.to(sp, {
        scale: 1.28, opacity: 0.36, rotation: 22,
        duration: 2.2 + (j * 0.4), repeat: 32, yoyo: true, ease: 'sine.inOut'
      }, (idx + j) * 0.3);
    });
  });

  // Gentle finite idle float on all character stickers (bounded within TOTAL)
  document.querySelectorAll('.live-st').forEach((img, idx) => {
    tl.to(img, {
      y: -7, rotation: (idx % 2 === 0 ? 1.3 : -1.3),
      duration: 1.85, repeat: 46, yoyo: true, ease: 'sine.inOut'
    }, 0);
  });

  // Pre-hide quiz & outro rows
  tl.set(['#qo-a','#qo-b','#qo-c','#cr-1','#cr-2','#cr-3','#out-chal'], { opacity: 0 }, 0);

  // =========================================================================
  // SCENE 1: DOUBLE-TRAP HOOK (0.00 -> 11.16)
  // =========================================================================
  tl.set('#sc-hook', { autoAlpha: 1 }, 0);
  setSub('سر امتحان می‌پرسن: <span class="en-inline">Is Ali studying?</span>', 0.00);

  tl.fromTo('#camera-rig', { scale: 1.05 }, { scale: 1.0, duration: 0.42, ease: 'power2.out', immediateRender: false }, 0.02);
  tl.to('#hk-halo', { rotation: 40, duration: 11.2, ease: 'none' }, 0);

  // Highlight Option A and Option B as narrator reads them
  setSub('کدوم درسته؟ <span class="en-inline">Yes, he\'s.</span> یا <span class="en-inline">Yes, Ali is.</span>؟', 2.85);
  beatPulse('#hk-opt-a', 3.10);
  tl.to('#hk-opt-a', { backgroundColor: '#FEF9C3', duration: 0.2 }, 3.10);
  beatPulse('#hk-opt-b', 4.65);
  tl.to('#hk-opt-b', { backgroundColor: '#FEF9C3', duration: 0.2 }, 4.65);

  // THE TWIST at 6.63s: BOTH options get red-struck + 'هر دوتاش غلطه!' slams down!
  setSub('اگه هر کدوم رو انتخاب کردی، <span class="fa-hi">هر دوتاش غلطه!</span>', 6.55);
  tl.to(['#hk-opt-a','#hk-opt-b'], { backgroundColor: '#FEE2E2', duration: 0.2 }, 6.65);
  strikePen('#hk-pen-a', 6.68);
  strikePen('#hk-pen-b', 6.82);
  tl.fromTo('#hk-both-wrong',
    { opacity: 0, scale: 2.1, rotation: -16 },
    { opacity: 1, scale: 1, rotation: -3, duration: 0.30, ease: 'back.out(1.7)', immediateRender: false },
    6.90
  );
  camShake(6.95);
  tl.call(() => { document.getElementById('hk-callout-txt').textContent = 'بیا ببین چرا و درستش چیه!'; }, [], 8.80);
  setSub('بیا ببین <span class="fa-hi">چرا</span> و درستش چیه', 9.20);

  // =========================================================================
  // SCENE 2: UNIFIED SINGLE-SENTENCE MORPH (11.16 -> 35.56)
  // =========================================================================
  enterScene('#sc-recall', 11.16);
  setSub('اول این <span class="fa-hi">جمله خبری</span> رو ببین: <span class="en-inline">Ali is studying.</span>', 11.16);

  const wAli  = mWidth('rc-ali');
  const wIs   = mWidth('rc-is');
  const wIng  = mWidth('rc-ing');
  const wPunc = mWidth('rc-punc');
  const [xAli0, xIs0, xIng0, xPunc0] = centeredRow([wAli, wIs, wIng, wPunc], 14);
  const [xIs1, xAli1, xIng1, xPunc1] = centeredRow([wIs, wAli, wIng, wPunc], 14);

  tl.set('#rc-ali',  { x: xAli0,  y: 0 }, 0);
  tl.set('#rc-is',   { x: xIs0,   y: 0 }, 0);
  tl.set('#rc-ing',  { x: xIng0,  y: 0 }, 0);
  tl.set('#rc-punc', { x: xPunc0, y: 0 }, 0);

  const cxAli0 = xAli0 + wAli / 2, cxAli1 = xAli1 + wAli / 2;
  const cxIs0  = xIs0  + wIs  / 2, cxIs1  = xIs1  + wIs  / 2;
  prepPath('rc-arc-top', `M ${cxAli0} 44 Q ${(cxAli0 + cxAli1)/2} -18 ${cxAli1} 42`);
  prepPath('rc-arc-bot', `M ${cxIs0} 158 Q ${(cxIs0 + cxIs1)/2} 214 ${cxIs1} 160`);

  tl.fromTo(['#rc-ali','#rc-is','#rc-ing','#rc-punc'],
    { opacity: 0, y: 24, scale: 0.8 },
    { opacity: 1, y: 0, scale: 1, duration: 0.28, stagger: 0.14, ease: 'back.out(1.6)', immediateRender: false },
    11.6
  );

  // Formula card + Live Spotlight Dimming synced to audio pauses (17.10, 19.79, 22.48)
  tl.set(['#rf-1','#rf-p1','#rf-2','#rf-p2','#rf-3'], { opacity: 0, scale: 0.72, y: 16 }, 0);
  tl.fromTo('#rc-formula-card', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.30, ease: 'power3.out', immediateRender: false }, 17.10);
  setSub('ترتیب انگلیسی همیشه <span class="fa-hi">چپ به راست</span> چیده میشه', 17.10);

  // Beat 1: فاعل <-> Ali
  tl.to('#rf-1', { opacity: 1, scale: 1, y: 0, duration: 0.32, ease: 'back.out(1.8)' }, 19.1);
  tl.to('#rc-ali', { opacity: 1, y: -16, scale: 1.12, duration: 0.26, ease: 'power2.out' }, 19.1);
  tl.to(['#rc-is','#rc-ing','#rc-punc'], { opacity: 0.30, duration: 0.24 }, 19.1);

  // Beat 2: + am / is / are <-> is
  tl.to('#rc-ali', { opacity: 0.30, y: 0, scale: 1, duration: 0.24, ease: 'power2.inOut' }, 20.1);
  tl.to(['#rf-p1','#rf-2'], { opacity: 1, scale: 1, y: 0, duration: 0.32, stagger: 0.08, ease: 'back.out(1.8)' }, 20.2);
  tl.to('#rc-is', { opacity: 1, y: -16, scale: 1.12, duration: 0.26, ease: 'power2.out' }, 20.2);

  // Beat 3: + فعلِ ing دار <-> studying
  tl.to('#rc-is', { opacity: 0.30, y: 0, scale: 1, duration: 0.24, ease: 'power2.inOut' }, 22.4);
  tl.to(['#rf-p2','#rf-3'], { opacity: 1, scale: 1, y: 0, duration: 0.32, stagger: 0.08, ease: 'back.out(1.8)' }, 22.5);
  tl.to('#rc-ing', { opacity: 1, y: -16, scale: 1.12, duration: 0.26, ease: 'power2.out' }, 22.5);

  // Restore full brightness before Question Swap
  tl.to(['#rc-ali','#rc-is','#rc-ing','#rc-punc'], { opacity: 1, y: 0, scale: 1, duration: 0.24, ease: 'power2.inOut' }, 24.4);

  // Phase 2 (24.89s): Question Swap!
  tl.call(() => {
    document.getElementById('rc-kicker').textContent = 'قدم دوم • سوالی کردن';
    document.getElementById('rc-title').textContent = 'جای دو کلمه اول عوض میشه';
    document.getElementById('rc-meaning').textContent = 'آیا علی الان داره درس می‌خونه؟';
  }, [], 24.89);
  setSub('برای سوالی کردن فقط <span class="fa-hi">دو کلمه اول</span> جابه‌جا میشن', 24.89);
  tl.to('#rc-formula-card', { opacity: 0, y: -16, duration: 0.26 }, 24.89);
  tl.to('#rc-ref', { opacity: 1, duration: 0.3 }, 25.3);

  tl.set(['#rc-arc-top','#rc-arc-bot'], { opacity: 1 }, 25.8);
  tl.to('#rc-arc-top', { strokeDashoffset: 0, duration: 0.38, ease: 'power2.out' }, 25.8);
  tl.to('#rc-arc-bot', { strokeDashoffset: 0, duration: 0.38, ease: 'power2.out' }, 25.9);

  tl.to('#rc-ali', { x: xAli1, duration: 0.56, ease: 'power2.inOut' }, 26.2);
  tl.to('#rc-ali', { y: -48, duration: 0.28, ease: 'power2.out' }, 26.2);
  tl.to('#rc-ali', { y: 0,   duration: 0.28, ease: 'power2.in' }, 26.48);

  tl.to('#rc-is',  { x: xIs1, duration: 0.56, ease: 'power2.inOut' }, 26.2);
  tl.to('#rc-is',  { y: 48, duration: 0.28, ease: 'power2.out' }, 26.2);
  tl.to('#rc-is',  { y: 0,  duration: 0.28, ease: 'power2.in' }, 26.48);
  tl.set('#rc-is-a', { opacity: 0 }, 26.48);
  tl.set('#rc-is-b', { opacity: 1 }, 26.48);

  tl.to('#rc-punc', { scale: 0.2, duration: 0.14, ease: 'power2.in' }, 26.6);
  tl.set('#rc-p-a', { opacity: 0 }, 26.74);
  tl.set('#rc-p-b', { opacity: 1 }, 26.74);
  tl.set('#rc-punc', { backgroundColor: '#16A34A', color: '#FFFFFF' }, 26.74);
  tl.to('#rc-punc', { scale: 1, duration: 0.24, ease: 'back.out(2)' }, 26.74);
  popSpark('rc-spark', xPunc1 + wPunc / 2, 100, 26.74);
  tl.set('#rc-tab-a', { opacity: 0 }, 24.95);
  tl.set('#rc-tab-b', { opacity: 1 }, 24.95);
  tl.to('#rc-tab', { backgroundColor: '#D97706', duration: 0.22 }, 24.95);

  tl.fromTo('#rc-q-callout', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.34, ease: 'power3.out', immediateRender: false }, 31.8);
  beatPulse('#rc-is', 32.8);
  beatPulse('#rc-ali', 33.8);

  // =========================================================================
  // SCENE 3: CORE SINGLE-STAGE MORPH (35.56 -> 64.80)
  // =========================================================================
  enterScene('#sc-machine', 35.56);
  setSub('تو جواب کوتاه، فقط با <span class="fa-hi">۲ کلمه اول</span> کار داریم', 35.56);
  setupShortAnswerMorph({ p: 'm', tEnter: 35.56, tStrike: 38.2, tMorph: 43.2, tSwap: 45.5, tNeg: 56.2, morphAuxToo: false });
  setSub('چون <span class="en-inline">Ali</span> پسره میشه <span class="en-inline">he</span>، بعد جابه‌جا میشن', 43.2);

  setSub('جواب مثبت: <span class="en-inline">Yes, he is.</span> (بدون مخفف)', 45.8);
  camPunch(46.2);
  beatPulse('#m-yn', 47.2);
  beatPulse('#m-subj', 47.9);
  beatPulse('#m-aux', 48.6);
  tl.fromTo('#m-warn-pos', { opacity: 0, y: 22, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: 'back.out(1.8)', immediateRender: false }, 49.5);
  strikePen('#m-warn-pen', 50.0);
  camShake(50.05);
  setSub('تو جواب مثبت مخفف نکن! <span class="en-inline">is</span> باید کامل بیاد', 49.5);

  tl.call(() => {
    document.getElementById('m-kicker').textContent = 'روش جابه‌جایی • منفی';
    document.getElementById('m-title').textContent = 'در منفی، not اضافه میشه';
  }, [], 56.1);
  tl.to('#m-warn-pos', { opacity: 0, duration: 0.2 }, 56.05);
  tl.fromTo('#m-warn-neg', { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, ease: 'back.out(1.6)', immediateRender: false }, 56.3);
  setSub('منفی: <span class="en-inline">No, he isn\'t.</span> یا <span class="en-inline">No, he is not.</span>', 56.1);
  beatPulse('#m-aux', 59.5);
  beatPulse('#m-warn-neg', 61.2);

  // =========================================================================
  // SCENE 4A: YOU SINGULAR MORPH (64.80 -> 82.84)
  // =========================================================================
  enterScene('#sc-yous', 64.80);
  setSub('وقتی با <span class="en-inline">you</span> از <span class="fa-hi">یک نفر</span> می‌پرسی: <span class="en-inline">Are you studying?</span>', 64.80);
  setupShortAnswerMorph({ p: 'ys', tEnter: 64.80, tStrike: 69.8, tMorph: 72.3, tSwap: 74.8, tNeg: 78.3, morphAuxToo: true, negSubjMerge: true });
  setSub('چون سوال از توئه: <span class="en-inline">you → I</span> و <span class="en-inline">are → am</span>', 72.2);
  setSub('مثبت <span class="en-inline">Yes, I am.</span> | منفی <span class="en-inline">No, I\'m not.</span>', 78.3);

  // =========================================================================
  // SCENE 4B: RED TRAP (82.84 -> 94.32)
  // =========================================================================
  enterScene('#sc-trap', 82.84, 'punch');
  setSub('تو انگلیسی اصلاً <span class="en-inline">I amn\'t</span> نداریم!', 82.84);
  strikePen('#tr-pen', 85.4);
  camShake(85.45);
  tl.fromTo(['#tr-right', '#tr-full-note'], { opacity: 0, y: 20, scale: 0.88 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, stagger: 0.14, ease: 'back.out(1.8)', immediateRender: false }, 88.33);
  camPunch(88.38);
  setSub('درستش: <span class="en-inline">No, I\'m not.</span> یا <span class="en-inline">No, I am not.</span>', 88.33);

  // =========================================================================
  // SCENE 4C: YOU PLURAL MORPH (94.32 -> 106.17)
  // =========================================================================
  enterScene('#sc-youp', 94.32);
  setSub('وقتی با <span class="en-inline">you</span> از <span class="fa-hi">چند نفر</span> می‌پرسی: <span class="en-inline">you → we</span>', 94.32);
  setupShortAnswerMorph({ p: 'yp', tEnter: 94.32, tStrike: 97.4, tMorph: 99.1, tSwap: 101.1, tNeg: 103.8, morphAuxToo: false });
  setSub('مثبت <span class="en-inline">Yes, we are.</span> | منفی <span class="en-inline">No, we aren\'t.</span>', 103.8);

  // =========================================================================
  // SCENE 5A: YOUR MOTHER -> SHE MORPH (106.17 -> 122.64)
  // =========================================================================
  enterScene('#sc-she', 106.17, 'whip-left');
  setSub('مامانت خانمه ← <span class="en-inline">she</span>', 106.17);
  setupShortAnswerMorph({ p: 'sh', tEnter: 106.17, tStrike: 111.5, tMorph: 113.5, tSwap: 115.2, tNeg: null, morphAuxToo: false });
  tl.fromTo('#sh-warn-name', { opacity: 0, y: 18, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: 'back.out(1.7)', immediateRender: false }, 118.0);
  strikePen('#sh-warn-pen', 118.4);
  camShake(118.45);
  setSub('خودِ اسم رو تکرار نکن: <span class="en-inline">Yes, your mother is.</span> غلطه!', 118.0);

  // =========================================================================
  // SCENE 5B: THE CAT -> IT MORPH (122.64 -> 131.88)
  // =========================================================================
  enterScene('#sc-it', 122.64, 'whip-left');
  setSub('گربه <span class="fa-hi">یک حیوون مفرده</span> ← <span class="en-inline">it</span>', 122.64);
  setupShortAnswerMorph({ p: 'it', tEnter: 122.64, tStrike: 125.4, tMorph: 127.0, tSwap: 128.5, tNeg: null, morphAuxToo: false });

  // =========================================================================
  // SCENE 5C: ALI AND REZA -> THEY MORPH (131.88 -> 140.42)
  // =========================================================================
  enterScene('#sc-they', 131.88, 'whip-left');
  setSub('<span class="fa-hi">دو نفرن (جمع)</span> ← <span class="en-inline">they</span>', 131.88);
  setupShortAnswerMorph({ p: 'th', tEnter: 131.88, tStrike: 134.1, tMorph: 135.3, tSwap: 136.7, tNeg: 138.5, morphAuxToo: false });
  setSub('مثبت <span class="en-inline">Yes, they are.</span> | منفی <span class="en-inline">No, they aren\'t.</span>', 138.5);

  // =========================================================================
  // SCENE 6: SAVEABLE 3-STEP CHEAT SHEET (140.42 -> 160.55)
  // =========================================================================
  enterScene('#sc-outro', 140.42, 'drop');
  setSub('جمع‌بندی کل درس در <span class="fa-hi">۳ قدم ساده</span>', 140.42);
  tl.fromTo('#cr-1', { opacity: 0, x: -36 }, { opacity: 1, x: 0, duration: 0.34, ease: 'power3.out', immediateRender: false }, 143.1);
  tl.fromTo('#cr-2', { opacity: 0, x: -36 }, { opacity: 1, x: 0, duration: 0.34, ease: 'power3.out', immediateRender: false }, 147.7);
  tl.fromTo('#cr-3', { opacity: 0, x: -36 }, { opacity: 1, x: 0, duration: 0.34, ease: 'power3.out', immediateRender: false }, 151.5);
  tl.fromTo('#out-save-pill', { opacity: 0, y: 20, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.34, ease: 'back.out(1.7)', immediateRender: false }, 157.0);
  setSub('این صفحه رو <span class="fa-hi">سیو کن</span> شب امتحان به کارت میاد', 157.0);

  // =========================================================================
  // SCENE 7: FINAL 3-OPTION COMMENT CHALLENGE (160.55 -> 176.53)
  // =========================================================================
  enterScene('#sc-quiz', 160.55, 'punch');
  setSub('نوبت توئه: <span class="en-inline">Is Reza playing football?</span>', 160.55);
  tl.set('#qz-qrow .wblock', { opacity: 0, y: 18, scale: 0.82 }, 0);
  tl.to('#qz-qrow .wblock', { opacity: 1, y: 0, scale: 1, duration: 0.24, stagger: 0.14, ease: 'back.out(1.6)' }, 162.8);
  tl.fromTo('#qo-a', { opacity: 0, x: 44 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, 165.3);
  beatPulse('#qo-a', 165.7);
  tl.fromTo('#qo-b', { opacity: 0, x: 44 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, 167.4);
  beatPulse('#qo-b', 167.8);
  tl.fromTo('#qo-c', { opacity: 0, x: 44 }, { opacity: 1, x: 0, duration: 0.32, ease: 'power3.out', immediateRender: false }, 169.8);
  beatPulse('#qo-c', 170.2);
  tl.fromTo('#out-chal',
    { opacity: 0, y: 26, scale: 0.9 },
    { opacity: 1, y: 0, scale: 1, duration: 0.38, ease: 'back.out(1.7)', immediateRender: false },
    171.9
  );
  setSub('فقط حرف گزینه درست (<span class="en-inline">A</span>، <span class="en-inline">B</span> یا <span class="en-inline">C</span>) رو <span class="fa-hi">کامنت</span> کن!', 171.9);
}

// HyperFrames Engine Hook (synchronous registration for StaticGuard + exact seek)
buildTimeline();
window.__timelines = window.__timelines || {};
window.__timelines["reel-part16-v4"] = tl;
window.__hf = {
  seek(t) { tl.seek(t, false); },
  duration: TOTAL
};
</script>
</body>
</html>
'''

OUT.write_text(HTML, encoding="utf-8")
print("Wrote single-stage morphing V4 HTML:", len(HTML), "bytes")
