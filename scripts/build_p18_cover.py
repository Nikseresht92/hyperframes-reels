#!/usr/bin/env python3
import os, shutil

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate"
COV = f"{BASE}/part18-cover"
os.makedirs(f"{COV}/assets/fonts", exist_ok=True)
os.makedirs(f"{COV}/assets/stickers", exist_ok=True)

for fn in os.listdir(f"{BASE}/reel-grammar9-l2-part18/assets/fonts"):
    shutil.copy2(f"{BASE}/reel-grammar9-l2-part18/assets/fonts/{fn}", f"{COV}/assets/fonts/{fn}")
shutil.copy2(f"{BASE}/reel-grammar9-l2-part18/assets/stickers/s1_hook.png", f"{COV}/assets/stickers/hero.png")

HTML = r'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>@Prospect.pro Cover — Spelling Rules for -ing</title>
<style>
@font-face { font-family:'Lalezar'; src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }
@font-face { font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }
@font-face { font-family:'Andika'; src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }

* { box-sizing:border-box; margin:0; padding:0; }
html, body {
  width:1080px; height:1920px; overflow:hidden;
  background:radial-gradient(circle at 50% 48%, #10B968 0%, #066C3E 54%, #022C1B 100%);
  font-family:'Vazirmatn',sans-serif;
}
#stage { position:relative; width:1080px; height:1920px; overflow:hidden; }
.grid-tex {
  position:absolute; inset:0; pointer-events:none; opacity:0.16;
  background-image:
    linear-gradient(to right, rgba(255,255,255,0.55) 1.5px, transparent 1.5px),
    linear-gradient(to bottom, rgba(255,255,255,0.55) 1.5px, transparent 1.5px);
  background-size:62px 62px;
  mask-image:radial-gradient(circle at 50% 52%, rgba(0,0,0,0.9) 24%, rgba(0,0,0,0.2) 76%, transparent 100%);
  -webkit-mask-image:radial-gradient(circle at 50% 52%, rgba(0,0,0,0.9) 24%, rgba(0,0,0,0.2) 76%, transparent 100%);
}
.rings { position:absolute; left:50%; top:60%; width:1120px; height:1120px; transform:translate(-50%,-50%); pointer-events:none; }
.ring-c { position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); border-radius:50%; }
.r1 { width:560px; height:560px; background:radial-gradient(circle, rgba(167,243,208,0.34) 0%, rgba(16,185,129,0.08) 65%, transparent 100%); border:5px solid rgba(255,255,255,0.22); }
.r2 { width:800px; height:800px; border:4px dashed rgba(255,230,0,0.28); }
.r3 { width:1040px; height:1040px; border:3px solid rgba(255,255,255,0.12); }

.top-bar { position:absolute; top:0; left:0; right:0; height:16px; background:linear-gradient(90deg, #00E676 0%, #FFE600 50%, #00E676 100%); }
.eyebrow-row { position:absolute; top:225px; left:0; right:0; display:flex; justify-content:center; }
.eyebrow-pill {
  display:inline-flex; align-items:center; gap:16px; padding:12px 34px;
  border-radius:999px; background:rgba(2,34,21,0.88);
  border:4px solid #FFE600;
  box-shadow:0 10px 0 rgba(2,28,18,0.75), 0 18px 34px rgba(0,0,0,0.45);
  color:#FFF; font-size:36px; font-weight:700;
}
.ep-dot { width:15px; height:15px; border-radius:50%; background:#FFE600; box-shadow:0 0 14px #FFE600; }
.ep-tag { color:#FFE600; font-weight:900; }

.headline-wrap { position:absolute; top:332px; left:24px; right:24px; display:flex; flex-direction:column; align-items:center; text-align:center; }
.line-1 {
  font-family:'Lalezar',sans-serif; font-size:138px; line-height:1.06; color:#FFFFFF; white-space:nowrap;
  -webkit-text-stroke:11px #032216; paint-order:stroke fill;
  text-shadow:0 12px 0 #032216, 0 24px 44px rgba(0,0,0,0.58);
}
.line-2 {
  margin-top:8px; font-family:'Lalezar',sans-serif; font-size:146px; line-height:1.04; color:#FFE600; white-space:nowrap;
  -webkit-text-stroke:12px #032216; paint-order:stroke fill;
  text-shadow:0 12px 0 #032216, 0 24px 48px rgba(0,0,0,0.62), 0 0 48px rgba(255,230,0,0.34);
  transform:rotate(-2deg);
}

.hook-row { position:absolute; top:696px; left:0; right:0; display:flex; justify-content:center; }
.hook-badge {
  display:inline-flex; align-items:center; gap:14px; padding:15px 38px; border-radius:26px;
  background:linear-gradient(135deg, #F43F5E 0%, #BE123C 100%);
  border:6px solid #FFFFFF;
  box-shadow:0 11px 0 #032216, 0 22px 42px rgba(0,0,0,0.52), 0 0 38px rgba(244,63,94,0.45);
  transform:rotate(-2.2deg); color:#FFFFFF; font-size:38px; font-weight:900;
}
.x-mark {
  display:inline-flex; align-items:center; justify-content:center;
  width:46px; height:46px; border-radius:50%; background:#FFE600; color:#BE123C;
  font-weight:900; font-size:32px; border:3.5px solid #032216;
}
.en-inline { direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; font-size:40px; color:#FFE600; }

.hero-sticker {
  position:absolute; top:822px; left:58%; transform:translateX(-50%);
  width:540px; height:540px; object-fit:contain;
  filter:drop-shadow(0 26px 34px rgba(0,0,0,0.52));
}
.cue-badge {
  position:absolute; top:925px; left:58px;
  background:#FFE600; color:#032216;
  font-family:'Lalezar',sans-serif; font-size:52px; line-height:1.1;
  padding:14px 30px 10px 30px; border-radius:28px;
  border:7px solid #032216;
  box-shadow:0 11px 0 #032216, 0 22px 38px rgba(0,0,0,0.45);
  transform:rotate(-7deg);
}

.en-wrap { position:absolute; top:1416px; left:0; right:0; display:flex; justify-content:center; direction:ltr; }
.en-card {
  display:inline-flex; align-items:center; justify-content:center; gap:14px;
  padding:20px 44px; border-radius:30px;
  background:#FFFFFF; border:7px solid #032216;
  box-shadow:0 13px 0 #032216, 0 26px 46px rgba(0,0,0,0.52);
  transform:rotate(1.8deg);
  font-family:'Andika',sans-serif; font-size:62px; font-weight:700; color:#0F172A; line-height:1.1;
}
.ing-pill { display:inline-block; background:#FFE600; color:#032216; padding:0 12px; margin-left:4px; border-radius:14px; border:3.5px solid #032216; }
.dbl-pill { display:inline-block; background:#7C3AED; color:#FFFFFF; padding:0 12px; border-radius:14px; border:3.5px solid #032216; }

.brand { position:absolute; bottom:105px; left:0; right:0; text-align:center; }
.brand span {
  display:inline-block; direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:38px;
  color:#FFF; background:rgba(2,28,18,0.86); padding:10px 36px; border-radius:999px;
  border:3.5px solid rgba(255,230,0,0.75); box-shadow:0 8px 20px rgba(0,0,0,0.4);
}
</style>
</head>
<body>
<div id="stage" data-composition-id="cover-p18" data-start="0" data-width="1080" data-height="1920" data-duration="1">
  <div class="grid-tex"></div>
  <div class="rings">
    <div class="ring-c r3"></div>
    <div class="ring-c r2"></div>
    <div class="ring-c r1"></div>
  </div>
  <div class="top-bar"></div>

  <div class="eyebrow-row">
    <div class="eyebrow-pill">
      <span class="ep-dot"></span>
      <span>پایه نهم • درس دوم</span>
      <span class="ep-tag">املای افعال</span>
    </div>
  </div>

  <div class="headline-wrap">
    <div class="line-1">قوانین املای</div>
    <div class="line-2">افزودن ing!</div>
  </div>

  <div class="hook-row">
    <div class="hook-badge">
      <span class="x-mark">✕</span>
      <span>چرا <span class="en-inline">writting</span> غلطه؟</span>
    </div>
  </div>

  <img class="hero-sticker" src="assets/stickers/hero.png" />
  <div class="cue-badge">۳ قانون مهم</div>

  <div class="en-wrap">
    <div class="en-card">
      <span style="display:inline-flex;align-items:center;">writ<span class="ing-pill">ing</span></span>
      <span style="color:#94A3B8;">•</span>
      <span style="display:inline-flex;align-items:center;">si<span class="dbl-pill">tt</span><span class="ing-pill">ing</span></span>
    </div>
  </div>

  <div class="brand"><span>@Prospect.pro</span></div>
</div>
<script>
  window.__timelines = { 'cover-p18': { duration: () => 1, time: () => {}, pause: () => {} } };
  window.__hf = { duration: 1, fps: 30, width: 1080, height: 1920, seek() {} };
</script>
</body>
</html>
'''

with open(f"{COV}/index.html", "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Wrote {COV}/index.html")
