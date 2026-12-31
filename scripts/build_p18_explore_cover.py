#!/usr/bin/env python3
import os, shutil

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate"
COV = f"{BASE}/part18-cover-explore"
os.makedirs(f"{COV}/assets/fonts", exist_ok=True)
os.makedirs(f"{COV}/assets/stickers", exist_ok=True)

for fn in os.listdir(f"{BASE}/reel-grammar9-l2-part18-explore/assets/fonts"):
    shutil.copy2(f"{BASE}/reel-grammar9-l2-part18-explore/assets/fonts/{fn}", f"{COV}/assets/fonts/{fn}")
shutil.copy2(f"{BASE}/reel-grammar9-l2-part18-explore/assets/stickers/s1_hook.png", f"{COV}/assets/stickers/hero.png")

HTML = r'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>@Prospect.pro Explore Cover — Spelling Rules for -ing</title>
<style>
@font-face { font-family:'Lalezar'; src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }
@font-face { font-family:'Andika'; src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }

* { box-sizing:border-box; margin:0; padding:0; }
html, body {
  width:1080px; height:1920px; overflow:hidden;
  background:#090B1E;
  font-family:'Vazirmatn',sans-serif;
}
#stage {
  position:relative; width:1080px; height:1920px; overflow:hidden;
  background:
    radial-gradient(circle at 50% 42%, rgba(99,102,241,0.52) 0%, rgba(49,46,129,0.44) 36%, rgba(15,23,42,0.92) 76%, #060816 100%);
}

/* Spider-Verse comic sunburst + halftone texture */
.sunburst {
  position:absolute; left:50%; top:44%; width:2000px; height:2000px;
  transform:translate(-50%,-50%); pointer-events:none; opacity:0.14;
  background:repeating-conic-gradient(
    from 0deg,
    rgba(255,230,0,0.65) 0deg 9deg,
    transparent 9deg 18deg
  );
  mask-image:radial-gradient(circle at 50% 50%, rgba(0,0,0,0.95) 8%, rgba(0,0,0,0.3) 56%, transparent 78%);
  -webkit-mask-image:radial-gradient(circle at 50% 50%, rgba(0,0,0,0.95) 8%, rgba(0,0,0,0.3) 56%, transparent 78%);
}
.halftone {
  position:absolute; inset:0; pointer-events:none; opacity:0.22;
  background-image:radial-gradient(rgba(56,189,248,0.65) 2.2px, transparent 2.2px);
  background-size:28px 28px;
  mask-image:radial-gradient(circle at 50% 50%, transparent 25%, rgba(0,0,0,0.85) 85%);
  -webkit-mask-image:radial-gradient(circle at 50% 50%, transparent 25%, rgba(0,0,0,0.85) 85%);
}
.glow-coral {
  position:absolute; top:560px; left:-120px; width:560px; height:560px; border-radius:50%;
  background:radial-gradient(circle, rgba(244,63,94,0.38) 0%, transparent 68%);
  pointer-events:none;
}
.glow-cyan {
  position:absolute; top:860px; right:-100px; width:620px; height:620px; border-radius:50%;
  background:radial-gradient(circle, rgba(56,189,248,0.36) 0%, transparent 68%);
  pointer-events:none;
}

.top-bar {
  position:absolute; top:0; left:0; right:0; height:16px;
  background:linear-gradient(90deg, #F43F5E 0%, #FFE600 50%, #38BDF8 100%);
}

/* Evergreen top eyebrow */
.eyebrow-row { position:absolute; top:205px; left:0; right:0; display:flex; justify-content:center; }
.eyebrow-pill {
  display:inline-flex; align-items:center; gap:14px; padding:12px 34px;
  border-radius:999px; background:rgba(9,13,34,0.9);
  border:4px solid #38BDF8;
  box-shadow:0 9px 0 #040612, 0 18px 34px rgba(0,0,0,0.55);
  color:#F8FAFC; font-size:34px; font-weight:800;
}
.ep-dot { width:14px; height:14px; border-radius:50%; background:#FFE600; box-shadow:0 0 14px #FFE600; }
.ep-tag { color:#FFE600; font-weight:900; }

/* Main Hero Headline (Zero Kasre, 1:1 & 4:5 Safe) */
.headline-wrap {
  position:absolute; top:305px; left:30px; right:30px;
  display:flex; flex-direction:column; align-items:center; text-align:center;
}
.line-1 {
  display:inline-flex; align-items:center; justify-content:center; gap:20px;
  font-family:'Lalezar',sans-serif; font-size:122px; line-height:1.08; color:#FFFFFF; white-space:nowrap;
  -webkit-text-stroke:11px #060816; paint-order:stroke fill;
  text-shadow:0 12px 0 #060816, 0 24px 44px rgba(0,0,0,0.65);
}
.ing-hero {
  display:inline-block; direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:92px; line-height:1;
  color:#060816; background:#FFE600;
  padding:8px 26px 14px 26px; border-radius:26px;
  border:8px solid #060816;
  box-shadow:0 10px 0 #060816, 0 0 38px rgba(255,230,0,0.45);
  transform:rotate(-4deg);
  -webkit-text-stroke:0; text-shadow:none;
}
.line-2 {
  margin-top:8px;
  font-family:'Lalezar',sans-serif; font-size:138px; line-height:1.04; color:#FFE600; white-space:nowrap;
  -webkit-text-stroke:12px #060816; paint-order:stroke fill;
  text-shadow:0 12px 0 #060816, 0 26px 50px rgba(0,0,0,0.7), 0 0 44px rgba(255,230,0,0.32);
  transform:rotate(-1.8deg);
}

/* Double-Trap Comparison Row (Instant Scroll-Stopper) */
.trap-row {
  position:absolute; top:650px; left:48px; right:48px;
  display:flex; align-items:center; justify-content:center; gap:24px;
  direction:ltr;
}
.trap-card {
  position:relative; flex:1; max-width:440px;
  background:#FFFFFF; border:8px solid #060816; border-radius:30px;
  padding:28px 22px 26px 22px; text-align:center;
  box-shadow:0 14px 0 #060816, 0 26px 46px rgba(0,0,0,0.58);
}
.trap-card.left { transform:rotate(-3deg); }
.trap-card.right { transform:rotate(3deg); }
.trap-word {
  font-family:'Andika',sans-serif; font-weight:700; font-size:66px; color:#0F172A; line-height:1.1;
  letter-spacing:-0.5px;
}
.trap-word .err { color:#E11D48; }
.strike-line {
  position:absolute; left:30px; right:30px; top:53%; height:7px;
  background:rgba(225,29,72,0.88); border-radius:99px;
  transform:rotate(-8deg);
  box-shadow:0 4px 12px rgba(225,29,72,0.5);
}
.x-pill {
  position:absolute; top:-24px; right:-20px;
  width:62px; height:62px; border-radius:50%;
  background:#E11D48; color:#FFFFFF;
  display:flex; align-items:center; justify-content:center;
  font-family:'Vazirmatn',sans-serif; font-weight:900; font-size:36px;
  border:6px solid #060816; box-shadow:0 6px 0 #060816;
}
.vs-badge {
  flex:0 0 auto; width:82px; height:82px; border-radius:50%;
  background:#38BDF8; color:#060816;
  display:flex; align-items:center; justify-content:center;
  font-family:'Lalezar',sans-serif; font-size:48px; padding-top:4px;
  border:7px solid #060816; box-shadow:0 9px 0 #060816, 0 0 28px rgba(56,189,248,0.55);
  z-index:4;
}

/* Shock Crimson Ribbon */
.shock-row { position:absolute; top:856px; left:0; right:0; display:flex; justify-content:center; z-index:5; }
.shock-banner {
  display:inline-flex; align-items:center; gap:16px;
  padding:14px 48px 10px 48px; border-radius:26px;
  background:linear-gradient(135deg, #F43F5E 0%, #BE123C 100%);
  border:7px solid #FFFFFF;
  box-shadow:0 12px 0 #060816, 0 24px 48px rgba(0,0,0,0.6), 0 0 42px rgba(244,63,94,0.55);
  transform:rotate(-2.2deg);
  font-family:'Lalezar',sans-serif; font-size:74px; line-height:1.12; color:#FFFFFF;
  text-shadow:0 5px 0 #4C0519;
}

/* Hero Character + Concrete Time Badge */
.hero-ring {
  position:absolute; top:1010px; left:58%; transform:translateX(-50%);
  width:520px; height:520px; border-radius:50%;
  background:radial-gradient(circle, rgba(56,189,248,0.34) 0%, rgba(99,102,241,0.16) 55%, transparent 72%);
  border:5px dashed rgba(255,230,0,0.32);
  pointer-events:none;
}
.hero-sticker {
  position:absolute; top:995px; left:60%; transform:translateX(-50%);
  width:560px; height:560px; object-fit:contain;
  filter:drop-shadow(0 28px 36px rgba(0,0,0,0.65));
  z-index:4;
}
.time-badge {
  position:absolute; top:1120px; left:54px; z-index:6;
  background:#FFE600; color:#060816;
  padding:18px 34px 14px 34px; border-radius:30px;
  border:7px solid #060816;
  box-shadow:0 12px 0 #060816, 0 24px 40px rgba(0,0,0,0.55);
  transform:rotate(-7deg);
  display:flex; flex-direction:column; align-items:center; text-align:center;
}
.time-big { font-family:'Lalezar',sans-serif; font-size:66px; line-height:1; color:#060816; }
.time-sub { font-family:'Vazirmatn',sans-serif; font-weight:900; font-size:30px; color:#BE123C; margin-top:4px; }

/* Subtle Bottom Handle */
.brand { position:absolute; bottom:110px; left:0; right:0; text-align:center; z-index:6; }
.brand span {
  display:inline-block; direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:38px;
  color:#FFFFFF; background:rgba(9,13,34,0.88); padding:10px 38px; border-radius:999px;
  border:4px solid rgba(255,230,0,0.82); box-shadow:0 8px 24px rgba(0,0,0,0.5);
}
</style>
</head>
<body>
<div id="stage" data-composition-id="cover-p18-explore" data-start="0" data-width="1080" data-height="1920" data-duration="1">
  <div class="sunburst"></div>
  <div class="halftone"></div>
  <div class="glow-coral"></div>
  <div class="glow-cyan"></div>
  <div class="top-bar"></div>

  <div class="eyebrow-row">
    <div class="eyebrow-pill">
      <span class="ep-dot"></span>
      <span>پایه نهم • درس دوم</span>
      <span class="ep-tag">گرامر امتحانی</span>
    </div>
  </div>

  <div class="headline-wrap">
    <div class="line-1">
      <span>تله املای</span>
      <span class="ing-hero">-ing</span>
    </div>
    <div class="line-2">کدومش درسته؟</div>
  </div>

  <div class="trap-row">
    <div class="trap-card left">
      <div class="x-pill">✕</div>
      <div class="trap-word">writ<span class="err">e</span>ing</div>
      <div class="strike-line"></div>
    </div>
    <div class="vs-badge">یا</div>
    <div class="trap-card right">
      <div class="x-pill">✕</div>
      <div class="trap-word">wri<span class="err">tt</span>ing</div>
      <div class="strike-line"></div>
    </div>
  </div>

  <div class="shock-row">
    <div class="shock-banner">هر دوتاش غلطه!</div>
  </div>

  <div class="hero-ring"></div>
  <img class="hero-sticker" src="assets/stickers/hero.png" />

  <div class="time-badge">
    <div class="time-big">۳ قانون</div>
    <div class="time-sub">فقط در ۹۰ ثانیه</div>
  </div>

  <div class="brand"><span>@Prospect.pro</span></div>
</div>
<script>
  window.__timelines = { 'cover-p18-explore': { duration: () => 1, time: () => {}, pause: () => {} } };
  window.__hf = { duration: 1, fps: 30, width: 1080, height: 1920, seek() {} };
</script>
</body>
</html>
'''

with open(f"{COV}/index.html", "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Wrote {COV}/index.html")
