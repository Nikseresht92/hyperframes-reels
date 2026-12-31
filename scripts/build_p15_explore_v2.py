import os, json, shutil

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
PROJ_V1 = os.path.join(BASE, "intermediate/reel-grammar9-l2-part15")
PROJ_V2 = os.path.join(BASE, "intermediate/reel-grammar9-l2-part15-v2")
os.makedirs(PROJ_V2, exist_ok=True)
if not os.path.exists(os.path.join(PROJ_V2, "assets")):
    shutil.copytree(os.path.join(PROJ_V1, "assets"), os.path.join(PROJ_V2, "assets"))

with open(os.path.join(BASE, "intermediate/audio_p15_v2/timing.json")) as f:
    T = json.load(f)

TOTAL_DUR = T["total_dur"]  # 96.31

SVG_WARN = '<svg width="36" height="36" viewBox="0 0 36 36" fill="none"><path d="M18 4L33 30H3L18 4Z" fill="#FACC15" stroke="#111111" stroke-width="3.5" stroke-linejoin="round"/><path d="M18 14V21" stroke="#111111" stroke-width="3.5" stroke-linecap="round"/><circle cx="18" cy="25.5" r="2" fill="#111111"/></svg>'
SVG_X = '<svg width="40" height="40" viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="15" fill="#EF4444" stroke="#111111" stroke-width="3.5"/><path d="M12.5 12.5L23.5 23.5M23.5 12.5L12.5 23.5" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/></svg>'
SVG_OK = '<svg width="40" height="40" viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="15" fill="#16A34A" stroke="#111111" stroke-width="3.5"/><path d="M11 18.5L16 23.5L25.5 13" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_LOCK = '<svg width="34" height="34" viewBox="0 0 36 36" fill="none"><rect x="7" y="16" width="22" height="16" rx="4" fill="#FACC15" stroke="#111111" stroke-width="3.5"/><path d="M12 16V11C12 7.7 14.7 5 18 5C21.3 5 24 7.7 24 11V16" stroke="#111111" stroke-width="3.5" stroke-linecap="round"/><circle cx="18" cy="24" r="2.5" fill="#111111"/></svg>'
SVG_BOLT = '<svg width="34" height="34" viewBox="0 0 36 36" fill="none"><path d="M20 3L7 20H17L15 33L29 15H19L20 3Z" fill="#FACC15" stroke="#111111" stroke-width="3.2" stroke-linejoin="round"/></svg>'
SVG_SHARE = '<svg width="34" height="34" viewBox="0 0 36 36" fill="none"><path d="M30 6L15 21" stroke="#FACC15" stroke-width="3.5" stroke-linecap="round"/><path d="M30 6L21 30L15 21L6 15L30 6Z" fill="#FACC15" stroke="#111111" stroke-width="3" stroke-linejoin="round"/></svg>'
SVG_CHAT = '<svg width="36" height="36" viewBox="0 0 36 36" fill="none"><path d="M5 9C5 6.8 6.8 5 9 5H27C29.2 5 31 6.8 31 9V22C31 24.2 29.2 26 27 26H15L8 32V26H9C6.8 26 5 24.2 5 22V9Z" fill="none" stroke="#FACC15" stroke-width="3.2" stroke-linejoin="round"/><circle cx="12.5" cy="15.5" r="2" fill="#FACC15"/><circle cx="18" cy="15.5" r="2" fill="#FACC15"/><circle cx="23.5" cy="15.5" r="2" fill="#FACC15"/></svg>'

SUBS = [
    # Scene 1: 3-second mistake-shock hook (0.00 -> 8.54)
    (0.00, 1.95, 'چرا <span class="en-inline">Does Reza reading?</span> <span class="fa-hi">غلطه؟</span>'),
    (2.05, 4.70, 'وقتی <span class="en-inline">-ing</span> داری، سراغِ <span class="en-inline">Do / Does</span> نرو.'),
    (4.82, 6.75, 'تو ۱ دقیقه <span class="fa-hi">برای همیشه</span> یاد بگیر'),
    (6.82, 8.54, 'حالِ استمراری رو <span class="fa-hi">سوالی</span> کنی.'),
    # Scene 2: Rule & Hero Swap (8.77 -> 22.15)
    (8.77, 11.65, 'قانونش <span class="fa-hi">خیلی ساده‌ست</span>؛ جمله‌ی مثبت رو ببین:'),
    (11.75, 13.45, '<span class="sub-en-only">Ali is studying.</span>'),
    (13.60, 16.20, 'فقط <span class="en-inline">is</span> رو بیار اولِ جمله'),
    (16.28, 18.70, 'و آخرش <span class="fa-hi">علامت سوال</span> بذار:'),
    (18.85, 20.25, '<span class="sub-en-only">Is Ali studying?</span>'),
    (20.35, 22.15, 'و <span class="en-inline">-ing</span> <span class="fa-hi">سرِ جاش</span> می‌مونه.'),
    # Scene 3: 3 Subject Groups (22.37 -> 38.92)
    (22.37, 24.90, 'حالا کدوم کلمه میاد اولِ سوال؟'),
    (25.05, 27.30, 'برای یک نفر (<span class="en-inline">he / she / it</span>&#x200F;)'),
    (27.38, 29.45, 'یا سارا، <span class="en-inline">Is</span> میاد:'),
    (29.55, 30.90, '<span class="sub-en-only">Is Sara reading?</span>'),
    (31.02, 33.05, 'برای چند نفر یا <span class="en-inline">you</span>:'),
    (33.12, 35.05, '(<span class="en-inline">we / you / they</span>&#x200F;) <span class="en-inline">Are</span> میاد:'),
    (35.15, 36.05, '<span class="sub-en-only">Are they reading?</span>'),
    (36.15, 37.75, 'و برای <span class="en-inline">I</span>، <span class="en-inline">Am</span> میاد:'),
    (37.82, 38.92, '<span class="sub-en-only">Am I reading?</span>'),
    # Scene 4: 2 Rapid Traps (39.14 -> 52.10)
    (39.14, 41.55, 'حواست به <span class="fa-hi">دو تله‌ی</span> دیگه‌ی امتحان هم باشه:'),
    (41.65, 43.95, 'نگو <span class="en-inline">Ali is studying?</span>'),
    (44.02, 46.05, 'حتماً <span class="en-inline">is</span> بیاد اولِ جمله:'),
    (46.15, 47.55, '<span class="sub-en-only">Is Ali studying?</span>'),
    (47.65, 49.25, 'نگو <span class="en-inline">Are they read?</span>'),
    (49.32, 50.65, '<span class="en-inline">-ing</span> رو <span class="fa-hi">جا ننداز</span>:'),
    (50.72, 52.10, '<span class="sub-en-only">Are they reading?</span>'),
    # Scene 5: 2 Textbook Examples (52.34 -> 63.85)
    (52.34, 56.25, 'مثال کتاب: آیا سارا الان در حالِ کتاب خوندنه؟'),
    (56.35, 58.30, '<span class="sub-en-only">Is Sara reading a book?</span>'),
    (58.50, 60.35, '<span class="en-inline">visit</span> = بازدید کردن.'),
    (60.42, 62.40, 'آیا الان در حالِ بازدید از تهرانی؟'),
    (62.48, 63.85, '<span class="sub-en-only">Are you visiting Tehran?</span>'),
    # Scene 6: Quiz (64.07 -> 87.60)
    (64.07, 67.15, '<span class="fa-hi">نوبتِ توئه!</span> <span class="en-inline">book</span> یعنی رزرو کردن.'),
    (67.25, 71.55, '«آیا سارا الان در حالِ رزروِ آنلاینه؟» کدوم درسته؟'),
    (71.65, 74.35, 'یک: <span class="en-inline">Does Sara booking online?</span>'),
    (74.45, 76.85, 'دو: <span class="en-inline">Is Sara booking online?</span>'),
    (76.95, 79.75, 'دو ثانیه وقت داری...'),
    (79.82, 81.90, '<span class="fa-hi">آفرین</span>، شماره‌ی دو درسته:'),
    (81.98, 83.85, '<span class="sub-en-only">Is Sara booking online?</span>'),
    (83.95, 85.85, 'سارا یک نفره و <span class="en-inline">-ing</span> داریم،'),
    (85.92, 87.60, 'پس <span class="en-inline">Is</span> میاد؛ نه <span class="en-inline">Does</span>.'),
    # Scene 7: Cheat-sheet + Share + Challenge (87.83 -> 95.80)
    (87.83, 89.55, 'این فرمول رو <span class="fa-hi">سیو کن</span>'),
    (89.62, 91.20, 'و <span class="fa-hi">بفرست</span> برای دوستت که اینجا سوتی می‌ده.'),
    (91.32, 93.75, 'تو کامنت بنویس اولِ جمله <span class="en-inline">Do</span> میاد یا <span class="en-inline">Are</span>؟'),
    (93.82, 95.60, 'ببینم کی <span class="fa-hi">درست می‌گه!</span>'),
]

subs_html = "\n".join(f'    <div class="sub-item" id="sub{i}">{txt}</div>' for i, (_, _, txt) in enumerate(SUBS))
subs_js = "\n".join(
    f"  tl.to('#sub{i}', {{ opacity: 1, duration: 0.12 }}, {s:.2f});\n"
    f"  tl.to('#sub{i}', {{ opacity: 0, duration: 0.12 }}, {max(s+0.18, e-0.12):.2f});"
    for i, (s, e, _) in enumerate(SUBS)
)

RAYS_SVG = """<svg class="tex-rays" viewBox="0 0 1000 1000" preserveAspectRatio="none">
  <g transform="translate(500,500)" fill="#FFFFFF">
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(0)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(30)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(60)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(90)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(120)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(150)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(180)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(210)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(240)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(270)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(300)"/>
    <polygon points="0,0 -48,-700 48,-700" transform="rotate(330)"/>
  </g>
</svg>"""

RIPPLES_HTML = """<div class="tex-ripples">
  <div class="rc" style="width:420px;height:420px;"></div>
  <div class="rc rc-dash" style="width:760px;height:760px;"></div>
  <div class="rc" style="width:1100px;height:1100px;"></div>
  <div class="rc rc-dash" style="width:1440px;height:1440px;"></div>
</div>"""

S1_BG_SVG = """<svg class="bg-art-svg" id="s1BgArt" viewBox="0 0 1080 1920" preserveAspectRatio="none">
  <defs>
    <radialGradient id="s1GlowA" cx="22%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#FB923C" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#FB923C" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="s1GlowB" cx="80%" cy="44%" r="44%">
      <stop offset="0%" stop-color="#FACC15" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FACC15" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="s1Sheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="45%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0F172A" stop-opacity="0.38"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1920" fill="url(#s1GlowA)"/>
  <rect width="1080" height="1920" fill="url(#s1GlowB)"/>
  <rect width="1080" height="1920" fill="url(#s1Sheen)"/>
  <!-- Diagonal comic speed bands (subtle) -->
  <g opacity="0.09" fill="#FFFFFF">
    <polygon points="-80,320 1160,120 1160,195 -80,395"/>
    <polygon points="-80,1040 1160,840 1160,900 -80,1100"/>
    <polygon points="-80,1480 1160,1280 1160,1360 -80,1560"/>
  </g>
  <!-- Soft floating grammar & comic geometric accents -->
  <g opacity="0.14" fill="none" stroke="#FFFFFF" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="115" cy="245" r="34" stroke-width="5"/>
    <circle cx="965" cy="255" r="22" stroke-width="4" stroke-dasharray="10 10"/>
    <circle cx="135" cy="1465" r="46" stroke-width="4" stroke-dasharray="14 12"/>
    <circle cx="950" cy="1420" r="28" stroke-width="5"/>
    <path d="M90 880 L118 908 M118 880 L90 908" stroke-width="6"/>
    <path d="M960 520 L984 544 M984 520 L960 544" stroke-width="5"/>
    <path d="M180 1560 Q260 1510 340 1560" stroke-width="4" stroke-dasharray="10 10"/>
  </g>
  <!-- 4-point Kurzgesagt sparkles -->
  <g fill="#FEF08A" opacity="0.34">
    <path d="M148 188 L156 212 L180 220 L156 228 L148 252 L140 228 L116 220 L140 212 Z"/>
    <path d="M930 330 L936 346 L952 352 L936 358 L930 374 L924 358 L908 352 L924 346 Z"/>
    <path d="M88 1060 L95 1078 L113 1085 L95 1092 L88 1110 L81 1092 L63 1085 L81 1078 Z"/>
    <path d="M975 1120 L982 1138 L1000 1145 L982 1152 L975 1170 L968 1152 L950 1145 L968 1138 Z"/>
  </g>
  <!-- Oversized faint editorial question-mark & exclamation watermarks -->
  <g font-family="Andika, sans-serif" font-weight="700" fill="#FFFFFF" opacity="0.085">
    <text x="48" y="610" font-size="230" transform="rotate(-14 110 560)">?</text>
    <text x="885" y="1385" font-size="210" transform="rotate(12 930 1320)">!</text>
  </g>
</svg>"""

S2_BG_SVG = """<svg class="bg-art-svg" id="s2BgArt" viewBox="0 0 1080 1920" preserveAspectRatio="none">
  <defs>
    <radialGradient id="s2GlowA" cx="78%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#99F6E4" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#99F6E4" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="s2GlowB" cx="20%" cy="76%" r="50%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="s2Sheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="48%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="100%" stop-color="#042F2E" stop-opacity="0.44"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1920" fill="url(#s2GlowA)"/>
  <rect width="1080" height="1920" fill="url(#s2GlowB)"/>
  <rect width="1080" height="1920" fill="url(#s2Sheen)"/>
  <!-- Concentric architectural blueprint rings -->
  <g id="s2Orbit" transform="translate(540, 880)" fill="none">
    <circle r="310" stroke="#CCFBF1" stroke-opacity="0.16" stroke-width="3"/>
    <circle r="480" stroke="#5EEAD4" stroke-opacity="0.22" stroke-width="3.5" stroke-dasharray="18 16"/>
    <circle r="660" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="2.5"/>
    <circle r="840" stroke="#38BDF8" stroke-opacity="0.16" stroke-width="3" stroke-dasharray="10 18"/>
    <!-- Orbiting geometric nodes -->
    <circle cx="480" cy="0" r="10" fill="#FACC15" fill-opacity="0.55"/>
    <circle cx="-480" cy="0" r="8" fill="#5EEAD4" fill-opacity="0.60"/>
    <circle cx="0" cy="-480" r="9" fill="#FFFFFF" fill-opacity="0.50"/>
  </g>
  <!-- Editorial corner pluses, diamonds, and sparkles -->
  <g stroke="#CCFBF1" stroke-width="4.5" stroke-linecap="round" opacity="0.28">
    <path d="M98 220 V252 M82 236 H114"/>
    <path d="M976 260 V292 M960 276 H992"/>
    <path d="M110 1440 V1472 M94 1456 H126"/>
    <path d="M956 1490 V1522 M940 1506 H972"/>
  </g>
  <g fill="#FDE047" opacity="0.34">
    <path d="M936 176 L943 196 L963 203 L943 210 L936 230 L929 210 L909 203 L929 196 Z"/>
    <path d="M132 1358 L139 1378 L159 1385 L139 1392 L132 1412 L125 1392 L105 1385 L125 1378 Z"/>
  </g>
  <!-- Soft translucent grammar swap watermarks in outer margins -->
  <g font-family="Andika, sans-serif" font-weight="700" fill="#FFFFFF" opacity="0.08">
    <text x="64" y="1560" font-size="190" transform="rotate(-12 110 1520)">?</text>
    <text x="868" y="640" font-size="160" transform="rotate(14 910 600)">⇄</text>
  </g>
</svg>"""

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>سوالی کردن حال استمراری (نسخه اکسپلور موبایل‌محور) — @Prospect.pro</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
@font-face {{ font-family:'Lalezar'; src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }}
@font-face {{ font-family:'Andika'; src:url('assets/fonts/Andika-Regular.ttf') format('truetype'); font-weight:400; }}
@font-face {{ font-family:'Andika'; src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }}

* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#7F1D1D; font-family:'Vazirmatn',sans-serif; -webkit-font-smoothing:antialiased; }}
#stage {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#camera-rig {{ position:absolute; inset:0; width:1080px; height:1920px; transform-origin:540px 960px; }}
.scene {{ position:absolute; inset:0; width:1080px; height:1920px; overflow:hidden; opacity:0; }}

.bg-hazard {{ background:radial-gradient(circle at 64% 36%, #FF3B6B 0%, #C81143 44%, #630829 82%, #2B0518 100%); }}
.bg-red    {{ background:radial-gradient(circle at 50% 34%, #334A73 0%, #17223B 54%, #080E1C 100%); }}
.tex-grid  {{ position:absolute; inset:0; pointer-events:none; opacity:0.13; background-image:linear-gradient(to right, rgba(255,255,255,0.48) 1.5px, transparent 1.5px), linear-gradient(to bottom, rgba(255,255,255,0.48) 1.5px, transparent 1.5px); background-size:64px 64px; }}
.bg-teal   {{ background:radial-gradient(circle at 52% 34%, #2DD4BF 0%, #0F766E 48%, #0B4650 82%, #05262E 100%); }}
.bg-indigo {{ background:radial-gradient(circle at 50% 38%, #818CF8 0%, #4F46E5 50%, #1E1B4B 100%); }}
.bg-purple {{ background:radial-gradient(circle at 50% 38%, #A855F7 0%, #7E22CE 50%, #3B0764 100%); }}
.bg-orange {{ background:radial-gradient(circle at 50% 38%, #FB923C 0%, #EA580C 50%, #7C2D12 100%); }}
.bg-amber  {{ background:radial-gradient(circle at 50% 38%, #FBBF24 0%, #D97706 52%, #78350F 100%); }}
.bg-green  {{ background:radial-gradient(circle at 50% 38%, #22C55E 0%, #10964F 52%, #064E29 100%); }}

.bg-art-svg {{ position:absolute; inset:0; width:1080px; height:1920px; pointer-events:none; }}
.tex-vignette {{ position:absolute; inset:0; pointer-events:none; background:radial-gradient(ellipse at 50% 44%, transparent 52%, rgba(8,12,24,0.38) 100%); }}
.tex-rays {{ position:absolute; inset:-420px; width:1920px; height:2760px; pointer-events:none; opacity:0.18; }}
.tex-ripples {{ position:absolute; inset:0; pointer-events:none; }}
.rc {{ position:absolute; left:50%; top:46%; transform:translate(-50%,-50%); border-radius:50%; border:3px solid rgba(255,255,255,0.16); }}
.rc-dash {{ border-style:dashed; border-width:3px; border-color:rgba(255,255,255,0.22); }}
.tex-bands {{ position:absolute; inset:-220px; pointer-events:none; opacity:0.13; background:repeating-linear-gradient(-28deg, #FFFFFF 0px, #FFFFFF 46px, transparent 46px, transparent 118px); }}
.tex-halftone {{ position:absolute; inset:0; pointer-events:none; opacity:0.18; background-image:radial-gradient(#FFFFFF 3.4px, transparent 3.8px); background-size:36px 36px; }}
.hazard-tape {{
  position:absolute; left:-60px; right:-60px; height:32px;
  background:repeating-linear-gradient(-45deg, #FACC15 0px, #FACC15 26px, #111827 26px, #111827 52px);
  border-top:5px solid #111111; border-bottom:5px solid #111111;
  box-shadow:0 8px 20px rgba(0,0,0,0.45);
}}

/* Minimal Persistent Chrome: Progress Bar + Subtle Borderless Watermark */
.progress-track {{ position:absolute; top:0; left:0; right:0; height:12px; background:rgba(0,0,0,0.28); z-index:90; }}
#progress-fill {{ height:100%; width:0%; background:#FACC15; }}
.top-watermark {{
  position:absolute; top:40px; left:0; right:0; z-index:85;
  display:flex; justify-content:center; align-items:center; gap:12px;
  color:rgba(255,255,255,0.62); font-size:26px; font-weight:700;
  text-shadow:0 2px 6px rgba(0,0,0,0.28); pointer-events:none;
}}
.top-watermark .wm-handle {{ font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate; }}
.bottom-bar {{ position:absolute; bottom:246px; left:-40px; right:-40px; height:12px; background:#FACC15; border-top:3.5px solid #111111; border-bottom:3.5px solid #111111; transform:rotate(-1.2deg); z-index:80; opacity:0.92; }}

/* Mobile-First Subtitles (38px Persian, 44px English-only) */
#sub-wrap {{ position:absolute; bottom:285px; left:44px; right:44px; z-index:88; display:flex; justify-content:center; pointer-events:none; }}
.sub-item {{ position:absolute; bottom:0; background:rgba(15,23,42,0.94); color:#FFFFFF; font-size:38px; font-weight:700; line-height:1.38; text-align:center; padding:14px 30px; border-radius:22px; border:3.5px solid rgba(255,255,255,0.22); box-shadow:0 10px 26px rgba(0,0,0,0.42); max-width:990px; opacity:0; }}
.sub-en-only {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; font-size:44px; color:#FACC15; display:inline-block; }}
.en-inline {{ direction:ltr; unicode-bidi:isolate; display:inline-block; font-family:'Andika',sans-serif; font-weight:700; color:#FACC15; margin:0 4px; }}
.fa-hi {{ color:#FACC15; font-weight:900; }}
.pen-strike {{ position:relative; display:inline-block; }}
.pen-strike svg {{ position:absolute; left:-8px; right:-8px; top:-6px; bottom:-6px; width:calc(100% + 16px); height:calc(100% + 12px); overflow:visible; pointer-events:none; }}

/* Freed Top Headroom + Mobile-First Headlines & Kickers */
.kicker {{ position:absolute; top:102px; left:50%; transform:translateX(-50%); background:#FACC15; color:#111111; font-size:33px; font-weight:900; padding:10px 34px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 #111111; white-space:nowrap; display:inline-flex; align-items:center; gap:10px; }}
.headline {{ position:absolute; top:180px; left:32px; right:32px; text-align:center; color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:80px; line-height:1.12; text-shadow:0 7px 0 #111111, 0 14px 26px rgba(0,0,0,0.40); }}
.card {{ background:#FFFFFF; border:6px solid #111111; border-radius:30px; box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.34); }}
.cream-box {{ background:#FEF9C3; border:5px solid #111111; border-radius:24px; box-shadow:0 8px 0 #111111; color:#111827; font-weight:900; text-align:center; }}

.ltr {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; display:inline-block; }}
.ltr-row {{ direction:ltr; unicode-bidi:isolate; display:flex; align-items:center; justify-content:center; gap:12px; flex-wrap:nowrap; }}
.wblock {{
  direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700;
  display:inline-flex; align-items:center; justify-content:center;
  padding:10px 20px; border-radius:20px; border:5px solid #111111;
  box-shadow:0 8px 0 #111111; white-space:nowrap; transform-origin:center bottom;
}}
.wb-subj {{ background:#111827; color:#FFFFFF; }}
.wb-be   {{ background:#38BDF8; color:#0F172A; }}
.wb-ing  {{ background:#FACC15; color:#111111; }}
.wb-obj  {{ background:#F1F5F9; color:#0F172A; }}
.wb-bad  {{ background:#EF4444; color:#FFFFFF; }}
.wb-q    {{ background:#16A34A; color:#FFFFFF; }}
.ing-hi  {{ background:#FFFFFF; color:#111111; border:3.5px solid #111111; border-radius:12px; padding:0 10px; margin-left:4px; display:inline-block; }}
.sticker {{ position:absolute; object-fit:contain; filter:drop-shadow(0 18px 24px rgba(0,0,0,0.38)); pointer-events:none; }}

/* Scene 1: 3-Second Mistake-Shock Hook (Comic Exam-Paper + Token Blocks) */
.s1-wrong-card {{
  position:absolute; top:348px; left:38px; right:38px;
  padding:36px 20px 30px;
  background:repeating-linear-gradient(to bottom, #FFFDF7 0px, #FFFDF7 38px, #E2E8F0 38px, #E2E8F0 40px);
  border:6px solid #111111; border-radius:30px;
  box-shadow:0 12px 0 #111111, 0 22px 38px rgba(0,0,0,0.38);
  transform:rotate(-1.3deg);
}}
.s1-stamp-bad {{
  position:absolute; top:-26px; right:28px;
  background:#EF4444; color:#FFFFFF; font-size:32px; font-weight:900;
  padding:6px 24px; border-radius:14px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111; transform:rotate(3deg);
  display:inline-flex; align-items:center; gap:8px;
}}
.s1-tok {{ font-size:46px; padding:10px 16px; }}
.s1-boy {{ top:526px; right:52px; width:455px; height:455px; }}
.s1-q-burst {{
  position:absolute; top:590px; left:48px; width:430px;
  background:#FEF9C3; border:6px solid #111111; border-radius:32px;
  box-shadow:0 10px 0 #111111, 0 18px 30px rgba(0,0,0,0.34);
  padding:24px 26px; text-align:center; transform:rotate(-3.2deg);
}}
.s1-q-burst::after {{
  content:''; position:absolute; right:-24px; top:52%; width:36px; height:36px;
  background:#FEF9C3; border-right:6px solid #111111; border-top:6px solid #111111;
  transform:translateY(-50%) rotate(45deg);
}}
.s1-q-big {{
  font-family:'Lalezar',sans-serif; font-size:66px; color:#E11D48; line-height:1.05;
  text-shadow:0 4px 0 #111111;
}}
.s1-q-sub {{ font-size:33px; font-weight:900; color:#111827; margin-top:8px; line-height:1.35; }}
.s1-rule-pill {{
  position:absolute; top:1004px; left:50%; transform:translateX(-50%) rotate(1deg);
  background:#111827; color:#FFFFFF; border:5px solid #FACC15; box-shadow:0 8px 0 #111111;
  padding:18px 42px; border-radius:999px; font-size:38px; font-weight:900; white-space:nowrap; opacity:0;
}}
.s1-fix-card {{
  position:absolute; top:1150px; left:38px; right:38px;
  padding:34px 20px 28px; background:#ECFDF5; border:6px solid #111111; border-radius:30px;
  box-shadow:0 12px 0 #111111, 0 22px 38px rgba(0,0,0,0.36);
  transform:rotate(0.9deg); opacity:0;
}}
.s1-stamp-ok {{
  position:absolute; top:-26px; right:28px;
  background:#16A34A; color:#FFFFFF; font-size:32px; font-weight:900;
  padding:6px 24px; border-radius:14px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111; transform:rotate(-2.5deg);
  display:inline-flex; align-items:center; gap:8px;
}}

/* Scene 2: Hero Swap (Editorial Blueprint Playfield + Comic Connector) */
.s2-pos {{
  position:absolute; top:318px; left:44px; right:44px;
  padding:28px 24px 32px; text-align:center; background:#FFFDF7;
  transform:rotate(-0.8deg); opacity:0;
}}
.mini-tag {{ display:inline-block; background:#111827; color:#FACC15; font-size:35px; font-weight:900; padding:8px 30px; border-radius:999px; border:4px solid #111111; box-shadow:0 5px 0 rgba(0,0,0,0.22); margin-bottom:22px; }}
.s2-connector {{
  position:absolute; top:574px; left:50%; transform:translateX(-50%); z-index:12;
  width:84px; height:84px; border-radius:50%; background:#FACC15;
  border:5px solid #111111; box-shadow:0 8px 0 #111111;
  display:flex; align-items:center; justify-content:center; opacity:0;
}}
.s2-hero {{
  position:absolute; top:668px; left:40px; right:40px;
  padding:30px 22px 36px; text-align:center; background:#FFFFFF;
  transform:rotate(0.6deg); opacity:0;
}}
.hero-stage {{
  position:relative; width:912px; height:216px; margin:8px auto 8px;
  background:#F0FDFA; border:4px dashed #0D9488; border-radius:26px;
  direction:ltr; unicode-bidi:isolate;
}}
.hero-slot {{
  position:absolute; top:82px; left:38px; width:108px; height:96px;
  border:4px dashed #38BDF8; border-radius:20px; background:rgba(56,189,248,0.12);
  pointer-events:none;
}}
.swap-arc-svg {{ position:absolute; top:-4px; left:0; width:912px; height:156px; overflow:visible; pointer-events:none; }}
.hero-tok {{ position:absolute; top:82px; font-size:54px; }}
.swap-dot {{ position:absolute; top:100px; font-family:'Andika',sans-serif; font-weight:700; font-size:60px; color:#111111; }}
.s2-hero-fa {{ font-size:41px; font-weight:900; color:#111827; margin-top:26px; opacity:0; }}
.s2-ing-lock {{ display:inline-flex; align-items:center; gap:12px; margin-top:20px; background:#FEF9C3; border:4.5px solid #111111; box-shadow:0 6px 0 #111111; color:#111827; font-size:36px; font-weight:900; padding:12px 30px; border-radius:999px; transform:rotate(-1deg); opacity:0; }}

/* Scene 3: Groups */
.s3-wrap {{ position:absolute; top:300px; left:46px; right:46px; display:flex; flex-direction:column; gap:22px; }}
.grp-card {{ padding:22px 26px; opacity:0; transform-origin:center center; }}
.grp-top {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:16px; }}
.grp-meta {{ text-align:right; }}
.grp-fa {{ font-size:38px; font-weight:900; color:#111827; }}
.grp-subjs {{ font-family:'Andika',sans-serif; font-size:35px; font-weight:700; color:#334155; margin-top:4px; direction:ltr; unicode-bidi:isolate; }}
.grp-be-badge {{ font-size:48px; padding:6px 32px; }}
.grp-ex-row {{ background:#F8FAFC; border:4px solid #111111; border-radius:22px; padding:14px 18px; min-height:96px; opacity:0; }}
.grp-tok {{ font-size:44px; padding:8px 18px; opacity:0; }}

/* Scene 4: 2 Rapid Traps */
.s4-wrap {{ position:absolute; top:404px; left:42px; right:42px; display:flex; flex-direction:column; gap:42px; }}
.trap-card {{ padding:34px 30px; opacity:0; }}
.trap-head {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:18px; }}
.trap-num {{ background:#EF4444; color:#FFFFFF; border:4px solid #111111; box-shadow:0 5px 0 #111111; font-size:35px; font-weight:900; padding:8px 26px; border-radius:999px; transform:rotate(-1.5deg); }}
.trap-why {{ background:#FEF9C3; color:#111111; border:3.5px solid #111111; font-size:35px; font-weight:900; padding:8px 24px; border-radius:999px; opacity:0; }}
.trap-row {{ display:flex; align-items:center; justify-content:space-between; padding:22px 26px; border-radius:20px; border:4px solid #111111; font-family:'Andika',sans-serif; font-size:50px; font-weight:700; direction:ltr; unicode-bidi:isolate; }}
.trap-wrong {{ background:#FEE2E2; color:#991B1B; margin-bottom:20px; }}
.trap-wrong .strike {{ text-decoration:line-through; text-decoration-thickness:5px; text-decoration-color:#EF4444; }}
.trap-right {{ background:#DCFCE7; color:#14532D; opacity:0; }}

/* Scene 5: 2 Textbook Examples */
.ex-sticker {{ top:310px; left:50%; transform:translateX(-50%); width:445px; height:445px; }}
.vocab-pill {{ position:absolute; top:776px; left:50%; transform:translateX(-50%) rotate(-1.2deg); background:#FACC15; color:#111111; border:4.5px solid #111111; box-shadow:0 6px 0 #111111; padding:13px 36px; border-radius:999px; font-size:37px; font-weight:900; white-space:nowrap; opacity:0; }}
.ex-fa {{ position:absolute; top:894px; left:44px; right:44px; padding:28px 28px; text-align:center; font-size:45px; font-weight:900; color:#111827; opacity:0; }}
.ex-tok-card {{ position:absolute; top:1084px; left:32px; right:32px; padding:34px 14px; opacity:0; }}
.ex-tok {{ font-size:46px; padding:12px 14px; opacity:0; }}

/* Scene 6: Quiz */
.q6-sticker {{ top:284px; left:50%; transform:translateX(-50%); width:370px; height:370px; }}
.q6-vocab {{ top:668px; font-size:36px; }}
.q6-prompt {{ position:absolute; top:774px; left:44px; right:44px; padding:22px 26px; text-align:center; font-size:42px; font-weight:900; color:#111827; opacity:0; }}
.q6-opts {{ position:absolute; top:912px; left:44px; right:44px; display:flex; flex-direction:column; gap:22px; }}
.q6-opt {{ display:flex; align-items:center; justify-content:space-between; padding:20px 24px; opacity:0; }}
.q6-num {{ width:62px; height:62px; border-radius:18px; flex-shrink:0; background:#111827; color:#FACC15; border:4px solid #111111; font-size:36px; font-weight:900; display:flex; align-items:center; justify-content:center; }}
.q6-txt {{ font-family:'Andika',sans-serif; font-size:45px; font-weight:700; color:#111827; direction:ltr; unicode-bidi:isolate; }}
.q6-st {{ width:46px; height:46px; display:flex; align-items:center; justify-content:center; opacity:0; }}
.timer-wrap {{ position:absolute; top:1208px; left:50px; right:50px; display:flex; align-items:center; gap:20px; opacity:0; }}
.timer-num-box {{ position:relative; width:84px; height:84px; border-radius:22px; flex-shrink:0; background:#111827; color:#FACC15; border:5px solid #111111; box-shadow:0 7px 0 #111111; font-size:48px; font-weight:900; display:flex; align-items:center; justify-content:center; }}
.t-digit {{ position:absolute; opacity:0; }}
.timer-track {{ flex:1; height:30px; border-radius:999px; background:#FFFFFF; border:4.5px solid #111111; box-shadow:0 6px 0 #111111; overflow:hidden; }}
.timer-fill {{ width:100%; height:100%; background:linear-gradient(90deg, #EF4444, #FACC15); }}
.q6-explain {{ position:absolute; top:1206px; left:44px; right:44px; padding:24px 26px; font-size:38px; opacity:0; }}
.confetti-layer {{ position:absolute; inset:-40px; pointer-events:none; overflow:visible; z-index:20; }}
.conf-p {{ position:absolute; left:50%; top:76%; border:2.5px solid #111111; border-radius:5px; opacity:0; }}

/* Scene 7: Cheat-sheet + Share + Challenge */
.s7-sheet {{ position:absolute; top:328px; left:34px; right:34px; padding:34px 18px; text-align:center; opacity:0; }}
.s7-map-row {{ display:flex; align-items:center; justify-content:center; gap:12px; margin-top:24px; direction:ltr; unicode-bidi:isolate; flex-wrap:wrap; }}
.map-pill {{ font-family:'Andika',sans-serif; font-weight:700; font-size:35px; padding:12px 20px; border-radius:18px; border:4px solid #111111; box-shadow:0 5px 0 #111111; background:#F8FAFC; color:#111827; }}
.map-pill strong {{ color:#0284C7; }}
.s7-share {{ position:absolute; top:810px; left:50%; transform:translateX(-50%) rotate(-1.2deg); background:#111827; color:#FACC15; border:4.5px solid #FACC15; box-shadow:0 8px 0 #111111; padding:18px 40px; border-radius:999px; font-size:37px; font-weight:900; display:inline-flex; align-items:center; gap:14px; white-space:nowrap; opacity:0; }}
.s7-challenge {{ position:absolute; top:946px; left:44px; right:44px; padding:36px 28px; text-align:center; transform:rotate(0.8deg); opacity:0; }}
.s7-ch-tag {{ display:inline-flex; align-items:center; gap:12px; background:#111827; color:#FFFFFF; border:4px solid #111111; padding:10px 30px; border-radius:999px; font-size:36px; font-weight:900; margin-bottom:22px; }}
.s7-ch-sent {{ font-family:'Andika',sans-serif; font-size:58px; font-weight:700; color:#111827; direction:ltr; unicode-bidi:isolate; margin-bottom:20px; }}
.s7-ch-blank {{ display:inline-block; min-width:136px; border-bottom:7px solid #16A34A; margin-right:10px; }}
.s7-ch-ask {{ font-size:38px; font-weight:900; color:#111827; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="reel-part15-v2" data-start="0" data-duration="{TOTAL_DUR}" data-width="1080" data-height="1920">
  <div class="progress-track"><div id="progress-fill"></div></div>
  <div class="top-watermark">
    <span class="wm-handle">@Prospect.pro</span>
    <span>•</span>
    <span>پایه نهم</span>
  </div>

  <div id="camera-rig">

    <!-- SCENE 1: 3-SECOND MISTAKE-SHOCK HOOK -->
    <div class="scene bg-hazard" id="scene1">
      {S1_BG_SVG}
      <div class="tex-halftone" style="opacity:0.13;"></div>
      <div class="tex-vignette"></div>
      <div style="position:absolute;right:-24px;top:750px;width:570px;height:570px;transform:translateY(-50%);border-radius:50%;background:radial-gradient(circle, rgba(254,240,138,0.28) 0%, rgba(255,255,255,0.08) 46%, transparent 72%);border:4px dashed rgba(254,240,138,0.42);box-shadow:0 0 60px rgba(250,204,21,0.16);pointer-events:none;"></div>
      <div class="hazard-tape" style="top:94px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>
      <div class="kicker" style="top:144px;">{SVG_WARN} <span>اشتباهِ رایجِ امتحان</span></div>
      <div class="headline" style="top:222px;">چرا این جمله غلطه؟</div>

      <div class="s1-wrong-card" id="s1Wrong">
        <div class="s1-stamp-bad">{SVG_X} <span>غلطِ برگه امتحان</span></div>
        <div class="ltr-row" style="gap:10px;margin-top:8px;">
          <span class="wblock wb-bad s1-tok"><span class="pen-strike">Does<svg viewBox="0 0 120 50" preserveAspectRatio="none"><path id="penS1" d="M -4 44 Q 60 22 124 6" fill="none" stroke="#FACC15" stroke-width="9" stroke-linecap="round" stroke-dasharray="150" stroke-dashoffset="150"/></svg></span></span>
          <span class="wblock wb-subj s1-tok">Reza</span>
          <span class="wblock wb-ing s1-tok">read<span class="ing-hi">ing</span></span>
          <span class="wblock wb-q s1-tok">?</span>
        </div>
      </div>

      <div class="s1-q-burst" id="s1Burst">
        <div class="s1-q-big">بیشترین سوتی</div>
        <div class="s1-q-sub">۹۰٪ بچه‌ها سر امتحان اینجا نمره از دست می‌دن</div>
      </div>
      <img class="sticker s1-boy" id="s1Boy" src="assets/stickers/hook_boy.png" alt="student" />
      <div class="s1-rule-pill" id="s1Rule">با <span class="ltr" style="color:#FACC15;">-ing</span> سراغِ <span class="ltr" style="color:#EF4444;">Do / Does</span> نرو</div>
      <div class="s1-fix-card" id="s1Fix">
        <div class="s1-stamp-ok">{SVG_OK} <span>شکلِ درست</span></div>
        <div class="ltr-row" style="gap:10px;margin-top:8px;">
          <span class="wblock wb-be s1-tok">Is</span>
          <span class="wblock wb-subj s1-tok">Reza</span>
          <span class="wblock wb-ing s1-tok">read<span class="ing-hi">ing</span></span>
          <span class="wblock wb-q s1-tok">?</span>
        </div>
      </div>
    </div>

    <!-- SCENE 2: HERO KINETIC SWAP -->
    <div class="scene bg-teal" id="scene2">
      <div class="tex-grid" style="opacity:0.15;"></div>
      {S2_BG_SVG}
      <div class="tex-vignette"></div>
      <div class="kicker">قانونِ اصلیِ سوالی کردن</div>
      <div class="headline">فقط جای یه کلمه عوض می‌شه</div>

      <div class="card s2-pos" id="s2Pos">
        <div class="mini-tag">جمله‌ی مثبت</div>
        <div class="ltr-row" style="font-size:48px;">
          <span class="wblock wb-subj">Ali</span>
          <span class="wblock wb-be">is</span>
          <span class="wblock wb-ing">study<span class="ing-hi">ing</span></span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:56px;color:#111827;">.</span>
        </div>
      </div>

      <div class="s2-connector" id="s2Conn">
        <svg width="44" height="44" viewBox="0 0 36 36" fill="none"><path d="M18 6V28M18 28L9 19M18 28L27 19" stroke="#111111" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>

      <div class="card s2-hero" id="s2Hero">
        <div class="mini-tag" style="background:#38BDF8;color:#0F172A;">فعلِ to be میاد اولِ جمله</div>
        <div class="hero-stage">
          <div class="hero-slot"></div>
          <svg class="swap-arc-svg" viewBox="0 0 912 156">
            <defs>
              <marker id="arr2" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="23" refY="15" orient="auto">
                <path d="M 3 4 L 25 15 L 3 26 Q 10 15 3 4 Z" fill="#111111" />
              </marker>
            </defs>
            <path id="heroArc" d="M 262 76 Q 168 -14 84 68" fill="none" stroke="#111111" stroke-width="8" stroke-linecap="round" marker-end="url(#arr2)" stroke-dasharray="310" stroke-dashoffset="310" opacity="0" />
          </svg>
          <span class="wblock wb-subj hero-tok" id="hAli" style="left:52px;">Ali</span>
          <span class="wblock wb-be hero-tok" id="hIs" style="left:208px;">is</span>
          <span class="wblock wb-ing hero-tok" id="hStudy" style="left:346px;">study<span class="ing-hi" id="hIng">ing</span></span>
          <span class="swap-dot" id="hDot" style="left:732px;">.</span>
          <span class="wblock wb-q hero-tok" id="hQ" style="left:740px;opacity:0;">?</span>
        </div>
        <div class="s2-hero-fa" id="s2HeroFa">آیا علی الان در حالِ درس خوندنه؟</div>
        <div class="s2-ing-lock" id="s2IngLock">{SVG_LOCK} <span><span class="ltr">-ing</span> سرِ جاش می‌مونه</span></div>
      </div>
    </div>

    <!-- SCENE 3: 3 SUBJECT GROUPS -->
    <div class="scene bg-indigo" id="scene3">
      <div class="tex-halftone"></div>
      <div class="kicker">انتخابِ فعلِ اولِ سوال</div>
      <div class="headline">کدوم کلمه میاد اول سوال؟</div>

      <div class="s3-wrap">
        <div class="card grp-card" id="gIs">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">برای یک نفر (مفرد)</div>
              <div class="grp-subjs">He / She / It / Sara</div>
            </div>
            <div class="wblock wb-be grp-be-badge">Is</div>
          </div>
          <div class="grp-ex-row ltr-row" id="gIsRow">
            <span class="wblock wb-be grp-tok" id="gi1">Is</span>
            <span class="wblock wb-subj grp-tok" id="gi2">Sara</span>
            <span class="wblock wb-ing grp-tok" id="gi3">read<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q grp-tok" id="gi4">?</span>
          </div>
        </div>

        <div class="card grp-card" id="gAre">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">برای چند نفر یا <span class="ltr" style="font-size:36px;">you</span></div>
              <div class="grp-subjs">We / You / They</div>
            </div>
            <div class="wblock wb-be grp-be-badge">Are</div>
          </div>
          <div class="grp-ex-row ltr-row" id="gAreRow">
            <span class="wblock wb-be grp-tok" id="ga1">Are</span>
            <span class="wblock wb-subj grp-tok" id="ga2">they</span>
            <span class="wblock wb-ing grp-tok" id="ga3">read<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q grp-tok" id="ga4">?</span>
          </div>
        </div>

        <div class="card grp-card" id="gAm">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">فقط برای <span class="ltr" style="font-size:36px;">I</span> (من)</div>
              <div class="grp-subjs">I</div>
            </div>
            <div class="wblock wb-be grp-be-badge">Am</div>
          </div>
          <div class="grp-ex-row ltr-row" id="gAmRow">
            <span class="wblock wb-be grp-tok" id="gm1">Am</span>
            <span class="wblock wb-subj grp-tok" id="gm2">I</span>
            <span class="wblock wb-ing grp-tok" id="gm3">read<span class="ing-hi">ing</span></span>
            <span class="wblock wb-q grp-tok" id="gm4">?</span>
          </div>
        </div>
      </div>
    </div>

    <!-- SCENE 4: 2 RAPID EXAM TRAPS -->
    <div class="scene bg-red" id="scene4">
      <div class="tex-grid"></div>
      <div class="tex-bands" style="opacity:0.06;"></div>
      <div class="hazard-tape" style="top:94px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>
      <div class="kicker" style="top:144px;">{SVG_WARN} <span>هشدارِ امتحانی</span></div>
      <div class="headline" style="top:222px;">۲ تله دیگر امتحان</div>

      <div class="s4-wrap">
        <div class="card trap-card" id="t1Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۱</div>
            <div class="trap-why" id="t1Why">فقط لحنِ سوالی کافی نیست</div>
          </div>
          <div class="trap-row trap-wrong">
            <span><span class="pen-strike">Ali is<svg viewBox="0 0 120 50" preserveAspectRatio="none"><path id="penT1" d="M 2 40 Q 60 22 118 10" fill="none" stroke="#EF4444" stroke-width="8" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/></svg></span> studying?</span>
            {SVG_X}
          </div>
          <div class="trap-row trap-right" id="t1Fix">
            <span><strong>Is Ali</strong> studying?</span>
            {SVG_OK}
          </div>
        </div>

        <div class="card trap-card" id="t2Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۲</div>
            <div class="trap-why" id="t2Why"><span class="ltr">-ing</span> رو جا ننداز</div>
          </div>
          <div class="trap-row trap-wrong">
            <span>Are they <span class="pen-strike">read<svg viewBox="0 0 120 50" preserveAspectRatio="none"><path id="penT2" d="M 2 40 Q 60 22 118 10" fill="none" stroke="#EF4444" stroke-width="8" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/></svg></span>?</span>
            {SVG_X}
          </div>
          <div class="trap-row trap-right" id="t2Fix">
            <span>Are they read<span class="ing-hi" style="background:#FACC15;">ing</span>?</span>
            {SVG_OK}
          </div>
        </div>
      </div>
    </div>

    <!-- SCENE 5A: SARA READING -->
    <div class="scene bg-purple" id="scene5A">
      <div class="tex-bands"></div>
      <div class="kicker">مثالِ کتابِ درسی • ۱ از ۲</div>
      <div class="headline">سوال با یک نفر (مفرد)</div>
      <img class="sticker ex-sticker" src="assets/stickers/sara_reading.png" alt="Sara reading" />
      <div class="card ex-fa" id="e5aFa" style="top:824px;">«آیا سارا الان در حالِ کتاب خوندنه؟»</div>
      <div class="card ex-tok-card" id="e5aBox" style="top:1032px;">
        <div class="ltr-row" style="gap:10px;">
          <span class="wblock wb-be ex-tok" id="e5a1">Is</span>
          <span class="wblock wb-subj ex-tok" id="e5a2">Sara</span>
          <span class="wblock wb-ing ex-tok" id="e5a3">read<span class="ing-hi">ing</span></span>
          <span class="wblock wb-obj ex-tok" id="e5a4">a book</span>
          <span class="wblock wb-q ex-tok" id="e5a5">?</span>
        </div>
      </div>
    </div>

    <!-- SCENE 5B: VISITING TEHRAN -->
    <div class="scene bg-orange" id="scene5B">
      {RIPPLES_HTML}
      <div class="kicker">مثالِ کتابِ درسی • ۲ از ۲</div>
      <div class="headline">سوال با <span class="ltr" style="color:#FACC15;-webkit-text-stroke:3px #111111;paint-order:stroke fill;text-shadow:0 7px 0 #111111;">you</span></div>
      <img class="sticker ex-sticker" src="assets/stickers/tehran_tourist.png" alt="Visiting Tehran" />
      <div class="vocab-pill" id="e5bVoc">لغتِ کتاب: <span class="ltr">visit</span> = بازدید کردن</div>
      <div class="card ex-fa" id="e5bFa">«آیا الان در حالِ بازدید از تهرانی؟»</div>
      <div class="card ex-tok-card" id="e5bBox">
        <div class="ltr-row" style="gap:10px;">
          <span class="wblock wb-be ex-tok" id="e5b1">Are</span>
          <span class="wblock wb-subj ex-tok" id="e5b2">you</span>
          <span class="wblock wb-ing ex-tok" id="e5b3">visit<span class="ing-hi">ing</span></span>
          <span class="wblock wb-obj ex-tok" id="e5b4">Tehran</span>
          <span class="wblock wb-q ex-tok" id="e5b5">?</span>
        </div>
      </div>
    </div>

    <!-- SCENE 6: QUIZ -->
    <div class="scene bg-amber" id="scene6">
      {RAYS_SVG}
      <div class="kicker">{SVG_BOLT} <span>آزمونِ ۲ ثانیه‌ای</span></div>
      <div class="headline">کدوم جمله درسته؟</div>
      <img class="sticker q6-sticker" src="assets/stickers/sara_booking.png" alt="Sara booking" />
      <div class="vocab-pill q6-vocab" id="q6Voc">لغتِ کتاب: <span class="ltr">book</span> = رزرو کردن</div>
      <div class="card q6-prompt" id="q6Prompt">«آیا سارا الان در حالِ رزروِ آنلاینه؟»</div>

      <div class="q6-opts">
        <div class="confetti-layer" id="confettiBox"></div>
        <div class="card q6-opt" id="q6Opt1">
          <div class="q6-num">۱</div>
          <div class="q6-txt">Does Sara booking online?</div>
          <div class="q6-st" id="q6St1">{SVG_X}</div>
        </div>
        <div class="card q6-opt" id="q6Opt2">
          <div class="q6-num" id="q6Num2">۲</div>
          <div class="q6-txt">Is Sara booking online?</div>
          <div class="q6-st" id="q6St2">{SVG_OK}</div>
        </div>
      </div>

      <div class="timer-wrap" id="q6Timer">
        <div class="timer-num-box">
          <span class="t-digit" id="td2">۲</span>
          <span class="t-digit" id="td1">۱</span>
        </div>
        <div class="timer-track"><div class="timer-fill" id="q6Fill"></div></div>
      </div>

      <div class="cream-box q6-explain" id="q6Explain">
        سارا (یک نفر) + <span class="ltr">-ing</span> ← <span class="ltr" style="color:#0284C7;">Is</span> (بدونِ <span class="ltr" style="color:#EF4444;">Does</span>&#x200F;)
      </div>
    </div>

    <!-- SCENE 7: CHEAT-SHEET + SHARE + CHALLENGE -->
    <div class="scene bg-green" id="scene7">
      {RIPPLES_HTML}
      <div class="kicker">جمع‌بندیِ شبِ امتحان</div>
      <div class="headline">فرمول سوالی کردن</div>

      <div class="card s7-sheet" id="s7Sheet">
        <div class="ltr-row" style="font-size:38px;gap:8px;">
          <span class="wblock wb-be" style="padding:10px 14px;">Am / Is / Are</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:40px;">+</span>
          <span class="wblock wb-subj" style="padding:10px 14px;">Subject</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:40px;">+</span>
          <span class="wblock wb-ing" style="padding:10px 14px;">V-ing</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:40px;">+</span>
          <span class="wblock wb-q" style="padding:10px 14px;">?</span>
        </div>
        <div class="s7-map-row">
          <span class="map-pill"><strong>Am</strong> → I</span>
          <span class="map-pill"><strong>Is</strong> → He / She / It</span>
          <span class="map-pill"><strong>Are</strong> → We / You / They</span>
        </div>
      </div>

      <div class="s7-share" id="s7Share">{SVG_SHARE} <span>سیو کن و بفرست برای دوستت</span></div>

      <div class="cream-box s7-challenge" id="s7Challenge">
        <div class="s7-ch-tag">{SVG_CHAT} <span>چالشِ کامنت</span></div>
        <div class="s7-ch-sent"><span class="s7-ch-blank">&nbsp;&nbsp;&nbsp;&nbsp;</span> you watching TV?</div>
        <div class="s7-ch-ask"><span class="ltr" style="color:#EF4444;">Do</span> میاد یا <span class="ltr" style="color:#16A34A;">Are</span>؟ ببینم کی درست می‌گه!</div>
      </div>
    </div>

  </div><!-- /camera-rig -->

  <div class="bottom-bar"></div>
  <div id="sub-wrap">
{subs_html}
  </div>
</div>

<script>
const TOTAL = {TOTAL_DUR};

const confBox = document.getElementById('confettiBox');
const confColors = ['#38BDF8','#FACC15','#16A34A','#EF4444','#A855F7','#FFFFFF'];
const confParticles = [];
for (let i = 0; i < 18; i++) {{
  const el = document.createElement('div');
  el.className = 'conf-p';
  el.style.background = confColors[i % confColors.length];
  el.style.width = (18 + (i % 3) * 6) + 'px';
  el.style.height = (12 + (i % 2) * 9) + 'px';
  confBox.appendChild(el);
  const angle = (Math.PI * 2 * i) / 18;
  const dist = 170 + (i % 4) * 58;
  confParticles.push({{ el, dx: Math.cos(angle) * dist, dy: Math.sin(angle) * dist * 0.62 - 32, rot: (i % 2 ? 1 : -1) * (140 + i * 24) }});
}}

const tl = gsap.timeline({{ paused: true }});
tl.to('#progress-fill', {{ width: '100%', duration: TOTAL, ease: 'none' }}, 0);
tl.to('.tex-rays', {{ rotation: 50, duration: TOTAL, ease: 'none' }}, 0);
tl.to('#s2Orbit', {{ rotation: 18, svgOrigin: '540 880', duration: 14.0, ease: 'none' }}, 8.77);

{subs_js}

// SCENE 1: 3-SECOND MISTAKE-SHOCK HOOK (0.00 -> 8.77)
tl.set('#scene1', {{ opacity: 1 }}, 0);
tl.from('#s1Wrong', {{ scale: 0.88, duration: 0.25, ease: 'back.out(1.8)' }}, 0);
tl.to('#s1Wrong', {{ x: -12, duration: 0.055, yoyo: true, repeat: 3 }}, 0.16);
tl.to('#penS1', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 0.22);
tl.fromTo('#s1Rule', {{ scale: 0.82, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.36, ease: 'back.out(1.6)' }}, 2.08);
tl.fromTo('#s1Fix', {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 4.86);
tl.to('#scene1', {{ opacity: 0, duration: 0.24 }}, 8.53);

// SCENE 2: HERO KINETIC SWAP (8.77 -> 22.37)
tl.fromTo('#scene2', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 8.77);
tl.fromTo('#s2Pos', {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.40, ease: 'back.out(1.4)' }}, 9.10);
tl.to('#s2Pos', {{ scale: 1.03, duration: 0.20, yoyo: true, repeat: 1 }}, 11.85);
tl.fromTo('#s2Conn', {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: 'back.out(2.0)' }}, 13.52);
tl.fromTo('#s2Hero', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.40, ease: 'back.out(1.4)' }}, 13.67);

tl.to('#hStudy', {{ opacity: 0.40, duration: 0.25 }}, 15.00);
tl.set('#heroArc', {{ opacity: 1 }}, 15.20);
tl.to('#heroArc', {{ strokeDashoffset: 0, duration: 0.72, ease: 'power2.out' }}, 15.20);
tl.to('#hIs', {{ x: -158, y: -68, duration: 0.44, ease: 'power2.out' }}, 15.55);
tl.to('#hAli', {{ x: 118, duration: 0.48, ease: 'power2.inOut' }}, 15.70);
tl.to('#hIs', {{ y: 0, duration: 0.32, ease: 'bounce.out' }}, 15.99);
tl.to('#hDot', {{ opacity: 0, duration: 0.18 }}, 18.50);
tl.to('#hStudy', {{ opacity: 1, duration: 0.22 }}, 18.70);
tl.fromTo('#hQ', {{ scale: 0.35, y: -28, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.38, ease: 'back.out(2.2)' }}, 18.85);
tl.to('#camera-rig', {{ scale: 1.035, duration: 0.13, ease: 'power2.out' }}, 18.95);
tl.to('#camera-rig', {{ scale: 1.0, duration: 0.26, ease: 'power2.inOut' }}, 19.08);

tl.fromTo('#s2HeroFa', {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.32 }}, 19.45);
tl.to('#hIng', {{ scale: 1.22, duration: 0.20, yoyo: true, repeat: 1 }}, 20.39);
tl.fromTo('#s2IngLock', {{ y: 16, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.36, ease: 'back.out(1.6)' }}, 20.39);
tl.to('#scene2', {{ opacity: 0, duration: 0.24 }}, 22.13);

// SCENE 3: SUBJECT GROUPS (22.37 -> 39.14)
tl.fromTo('#scene3', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 22.37);
tl.fromTo('#gIs', {{ y: 26, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 25.10);
tl.fromTo('#gIsRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, 29.50);
tl.fromTo(['#gi1','#gi2','#gi3','#gi4'], {{ y: 16, scale: 0.84, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.14, ease: 'back.out(1.7)' }}, 29.60);

tl.to('#gIs', {{ opacity: 0.45, scale: 0.97, duration: 0.28 }}, 31.05);
tl.fromTo('#gAre', {{ y: 26, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 31.05);
tl.fromTo('#gAreRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, 35.05);
tl.fromTo(['#ga1','#ga2','#ga3','#ga4'], {{ y: 16, scale: 0.84, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.12, ease: 'back.out(1.7)' }}, 35.15);

tl.to('#gAre', {{ opacity: 0.45, scale: 0.97, duration: 0.28 }}, 36.17);
tl.fromTo('#gAm', {{ y: 26, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.40, ease: 'back.out(1.4)' }}, 36.17);
tl.fromTo('#gAmRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20 }}, 37.75);
tl.fromTo(['#gm1','#gm2','#gm3','#gm4'], {{ y: 16, scale: 0.84, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.20, stagger: 0.12, ease: 'back.out(1.7)' }}, 37.82);

tl.to(['#gIs','#gAre'], {{ opacity: 1, scale: 1, duration: 0.20 }}, 38.65);
tl.to('#scene3', {{ opacity: 0, duration: 0.24 }}, 38.90);

// SCENE 4: 2 RAPID EXAM TRAPS (39.14 -> 52.34)
tl.fromTo('#scene4', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 39.14);
tl.fromTo('#t1Card', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.4)' }}, 41.67);
tl.to('#t1Card', {{ x: -12, duration: 0.055, yoyo: true, repeat: 3 }}, 41.90);
tl.to('#penT1', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 42.02);
tl.fromTo('#t1Why', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: 'back.out(1.5)' }}, 43.20);
tl.fromTo('#t1Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 46.15);

tl.to('#t1Card', {{ opacity: 0.56, duration: 0.26 }}, 47.69);
tl.fromTo('#t2Card', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.4)' }}, 47.69);
tl.to('#t2Card', {{ x: -12, duration: 0.055, yoyo: true, repeat: 3 }}, 47.92);
tl.to('#penT2', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 48.04);
tl.fromTo('#t2Why', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: 'back.out(1.5)' }}, 49.00);
tl.fromTo('#t2Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 50.72);
tl.to('#t1Card', {{ opacity: 1, duration: 0.20 }}, 51.75);
tl.to('#scene4', {{ opacity: 0, duration: 0.24 }}, 52.10);

// SCENE 5A & 5B: 2 TEXTBOOK EXAMPLES (52.34 -> 64.07)
tl.fromTo('#scene5A', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 52.34);
tl.fromTo('#e5aFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34 }}, 53.81);
tl.fromTo('#e5aBox', {{ y: 20, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24 }}, 56.30);
tl.fromTo(['#e5a1','#e5a2','#e5a3','#e5a4','#e5a5'], {{ y: 16, scale: 0.84, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.13, ease: 'back.out(1.7)' }}, 56.40);
tl.to('#scene5A', {{ opacity: 0, duration: 0.24 }}, 58.30);

tl.fromTo('#scene5B', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 58.54);
tl.fromTo('#e5bVoc', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: 'back.out(1.6)' }}, 58.65);
tl.fromTo('#e5bFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34 }}, 60.42);
tl.fromTo('#e5bBox', {{ y: 20, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24 }}, 62.42);
tl.fromTo(['#e5b1','#e5b2','#e5b3','#e5b4','#e5b5'], {{ y: 16, scale: 0.84, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.12, ease: 'back.out(1.7)' }}, 62.50);
tl.to('#scene5B', {{ opacity: 0, duration: 0.24 }}, 63.83);

// SCENE 6: QUIZ (64.07 -> 87.83)
tl.fromTo('#scene6', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 64.07);
tl.fromTo('#q6Voc', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.32, ease: 'back.out(1.5)' }}, 65.28);
tl.fromTo('#q6Prompt', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 67.31);
tl.fromTo('#q6Opt1', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.4)' }}, 71.70);
tl.fromTo('#q6Opt2', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.4)' }}, 74.45);

tl.fromTo('#q6Timer', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.18 }}, 77.64);
tl.fromTo('#td2', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.16, ease: 'back.out(1.8)' }}, 77.82);
tl.to('#td2', {{ opacity: 0, scale: 0.7, duration: 0.12 }}, 78.70);
tl.fromTo('#td1', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.16, ease: 'back.out(1.8)' }}, 78.82);
tl.to('#q6Fill', {{ width: '0%', duration: 2.00, ease: 'none' }}, 77.82);
tl.to('#q6Timer', {{ opacity: 0, duration: 0.16 }}, 79.74);

tl.to('#q6Opt1', {{ opacity: 0.48, backgroundColor: '#FEE2E2', duration: 0.26 }}, 79.82);
tl.to('#q6St1', {{ opacity: 1, duration: 0.18 }}, 79.82);
tl.to('#q6Opt2', {{ backgroundColor: '#DCFCE7', scale: 1.03, duration: 0.28, ease: 'back.out(1.6)' }}, 79.82);
tl.to('#q6Num2', {{ backgroundColor: '#16A34A', color: '#FFFFFF', duration: 0.22 }}, 79.82);
tl.to('#q6St2', {{ opacity: 1, scale: 1.15, duration: 0.26, ease: 'back.out(2.0)' }}, 79.82);
tl.to('#camera-rig', {{ scale: 1.035, duration: 0.13, ease: 'power2.out' }}, 79.82);
tl.to('#camera-rig', {{ scale: 1.0, duration: 0.26, ease: 'power2.inOut' }}, 79.95);

confParticles.forEach((p, idx) => {{
  tl.fromTo(p.el,
    {{ x: 0, y: 0, scale: 0.4, rotation: 0, opacity: 1 }},
    {{ x: p.dx, y: p.dy, scale: 1.15, rotation: p.rot, opacity: 0, duration: 1.15, ease: 'power2.out', immediateRender: false }},
    79.84 + (idx % 3) * 0.02
  );
}});

tl.fromTo('#q6Explain', {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 83.99);
tl.to('#scene6', {{ opacity: 0, duration: 0.24 }}, 87.58);

// SCENE 7: CHEAT-SHEET + SHARE + CHALLENGE (87.83 -> 96.31)
tl.fromTo('#scene7', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 87.83);
tl.fromTo('#s7Sheet', {{ scale: 0.94, y: 20, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.40, ease: 'back.out(1.4)' }}, 87.95);
tl.fromTo('#s7Share', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.36, ease: 'back.out(1.6)' }}, 88.45);
tl.fromTo('#s7Challenge', {{ y: 22, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.42, ease: 'back.out(1.5)' }}, 91.35);

function updateDynamicText(t) {{
  const hIs = document.getElementById('hIs');
  if (hIs) hIs.textContent = t >= 15.85 ? 'Is' : 'is';
}}
tl.eventCallback('onUpdate', () => {{ updateDynamicText(tl.time()); }});

window.__timelines = {{ 'reel-part15-v2': tl }};
window.__hf = {{
  duration: TOTAL,
  fps: 30,
  width: 1080,
  height: 1920,
  seek(t) {{
    const clamped = Math.max(0, Math.min(TOTAL, t));
    tl.time(clamped, false);
    updateDynamicText(clamped);
  }}
}};
window.__hf.seek(0);
</script>
</body>
</html>
"""

with open(os.path.join(PROJ_V2, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("Built Upgraded Mobile-First Explore V2 HTML successfully!")
