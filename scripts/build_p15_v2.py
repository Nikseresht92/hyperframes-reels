import os, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
PROJ = os.path.join(BASE, "intermediate/reel-grammar9-l2-part15")
COVER_DIR = os.path.join(BASE, "intermediate/part15-cover")
os.makedirs(PROJ, exist_ok=True)
os.makedirs(os.path.join(COVER_DIR, "assets/stickers"), exist_ok=True)

with open(os.path.join(BASE, "intermediate/audio_p15/timing.json")) as f:
    T = json.load(f)

TOTAL_DUR = T["total_dur"]  # 156.13

# Clean vector SVG icons (comic-editorial black stroke, ZERO raw OS emojis!)
SVG_WARN = '<svg width="34" height="34" viewBox="0 0 36 36" fill="none"><path d="M18 4L33 30H3L18 4Z" fill="#FACC15" stroke="#111111" stroke-width="3.5" stroke-linejoin="round"/><path d="M18 14V21" stroke="#111111" stroke-width="3.5" stroke-linecap="round"/><circle cx="18" cy="25.5" r="2" fill="#111111"/></svg>'
SVG_X = '<svg width="36" height="36" viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="15" fill="#EF4444" stroke="#111111" stroke-width="3.5"/><path d="M12.5 12.5L23.5 23.5M23.5 12.5L12.5 23.5" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/></svg>'
SVG_OK = '<svg width="36" height="36" viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="15" fill="#16A34A" stroke="#111111" stroke-width="3.5"/><path d="M11 18.5L16 23.5L25.5 13" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_LOCK = '<svg width="30" height="30" viewBox="0 0 36 36" fill="none"><rect x="7" y="16" width="22" height="16" rx="4" fill="#FACC15" stroke="#111111" stroke-width="3.5"/><path d="M12 16V11C12 7.7 14.7 5 18 5C21.3 5 24 7.7 24 11V16" stroke="#111111" stroke-width="3.5" stroke-linecap="round"/><circle cx="18" cy="24" r="2.5" fill="#111111"/></svg>'
SVG_BOLT = '<svg width="32" height="32" viewBox="0 0 36 36" fill="none"><path d="M20 3L7 20H17L15 33L29 15H19L20 3Z" fill="#FACC15" stroke="#111111" stroke-width="3.2" stroke-linejoin="round"/></svg>'
SVG_BOOKMARK = '<svg width="30" height="30" viewBox="0 0 36 36" fill="none"><path d="M9 5H27V31L18 24.5L9 31V5Z" fill="#FACC15" stroke="#111111" stroke-width="3.5" stroke-linejoin="round"/></svg>'
SVG_CHAT = '<svg width="32" height="32" viewBox="0 0 36 36" fill="none"><path d="M6 8C6 6.3 7.3 5 9 5H27C28.7 5 30 6.3 30 8V22C30 23.7 28.7 25 27 25H14L8 31V25H9C7.3 25 6 23.7 6 22V8Z" fill="#FFFFFF" stroke="#111111" stroke-width="3.5" stroke-linejoin="round"/></svg>'

# Synchronized Display Subtitles (separate from spoken TTS: displays -ing, strict LTR English)
# Tuple: (start_sec, end_sec, html_text)
SUBS = [
    # Scene 1: Hook (0.00 -> 14.68)
    (0.00, 3.35, 'می‌خوای از دوستت بپرسی «آیا الان در حالِ درس خوندنی؟»'),
    (3.45, 7.00, 'یا از یه مسافر بپرسی «آیا در حالِ بازدید از تهرانی؟»'),
    (7.15, 9.85, 'چطوری جمله‌ی حالِ استمراری رو سوالی کنیم؟'),
    (10.00, 14.68, 'هیچ کلمه‌ی جدیدی اضافه نمی‌شه؛ فقط جایِ یه کلمه عوض می‌شه.'),
    # Scene 2: Rule & Swap (14.93 -> 41.46)
    (14.93, 17.30, 'اول یه یادآوریِ کوتاه از جمله‌ی مثبت:'),
    (17.30, 19.00, '<span class="sub-en-only">Ali is studying.</span>'),
    (19.00, 21.25, 'یعنی علی الان در حالِ درس خوندنه.'),
    (21.34, 25.50, 'یادت هست تو درسِ ۱ چطوری <span class="en-inline">He is happy</span> رو سوالی می‌کردیم؟'),
    (25.75, 29.10, '<span class="en-inline">is</span> می‌اومد اولِ جمله و می‌شد: <span class="en-inline">Is he happy?</span>'),
    (29.34, 34.95, 'اینجا هم همونه؛ <span class="en-inline">is</span> رو بیار اولِ جمله و آخرش علامت سوال بذار:'),
    (35.15, 36.60, '<span class="sub-en-only">Is Ali studying?</span>'),
    (36.65, 39.15, 'یعنی آیا علی الان در حالِ درس خوندنه؟'),
    (39.20, 41.46, 'و <span class="en-inline">-ing</span> آخرِ فعل همون‌جا می‌مونه.'),
    # Scene 3: Subject Groups (41.71 -> 65.15)
    (41.71, 45.35, 'حالا ببین برای هر فاعل، کدوم کلمه میاد اولِ سوال:'),
    (45.63, 51.15, 'برای یک نفر (<span class="en-inline">he / she / it</span>&#x200F; یا سارا) سوال با <span class="en-inline">Is</span> شروع می‌شه:'),
    (51.40, 52.80, '<span class="sub-en-only">Is Sara reading?</span>'),
    (52.98, 59.75, 'برای چند نفر یا <span class="en-inline">you</span> (<span class="en-inline">we / you / they</span>&#x200F;) سوال با <span class="en-inline">Are</span> شروع می‌شه:'),
    (59.95, 61.20, '<span class="sub-en-only">Are they reading?</span>'),
    (61.35, 64.15, 'و برای <span class="en-inline">I</span>، سوال با <span class="en-inline">Am</span> شروع می‌شه:'),
    (64.25, 65.15, '<span class="sub-en-only">Am I reading?</span>'),
    # Scene 4: 3 Exam Traps (65.40 -> 91.64)
    (65.40, 69.00, 'حالا حواست به سه تا تله‌ی معروفِ امتحان باشه:'),
    (69.20, 71.85, 'یک: نگو <span class="en-inline">Does Reza reading?</span>'),
    (71.90, 75.35, 'وقتی <span class="en-inline">-ing</span> داری، اصلاً سراغِ <span class="en-inline">Do / Does</span> نرو.'),
    (75.40, 77.60, 'باید <span class="en-inline">Is</span> بیاد: <span class="en-inline">Is Reza reading?</span>'),
    (77.78, 80.50, 'دو: نگو <span class="en-inline">Ali is studying?</span> فقط با لحنِ سوالی.'),
    (80.55, 85.20, 'تو انگلیسی حتماً باید <span class="en-inline">is</span> بیاد اولِ جمله: <span class="en-inline">Is Ali studying?</span>'),
    (85.42, 87.70, 'سه: نگو <span class="en-inline">Are they read?</span>'),
    (87.75, 91.64, 'توی سوال هم <span class="en-inline">-ing</span> رو جا ننداز: <span class="en-inline">Are they reading?</span>'),
    # Scene 5: 3 Textbook Examples (91.89 -> 119.27)
    (91.89, 94.30, 'بیا سه تا مثالِ واقعی از خودِ کتاب ببینیم.'),
    (94.40, 99.95, 'آیا سارا الان در حالِ کتاب خوندنه؟ چون سارا یک نفره، می‌گیم:'),
    (100.10, 102.00, '<span class="sub-en-only">Is Sara reading a book?</span>'),
    (102.25, 104.55, '<span class="en-inline">visit</span> یعنی بازدید کردن.'),
    (104.60, 109.35, 'آیا الان در حالِ بازدید از تهرانی؟ چون فاعل <span class="en-inline">you</span> هست، می‌گیم:'),
    (109.40, 111.15, '<span class="sub-en-only">Are you visiting Tehran?</span>'),
    (111.30, 113.70, 'و <span class="en-inline">travel</span> یعنی سفر کردن.'),
    (113.75, 117.50, 'آیا اونا الان در حالِ سفر کردنن؟ چون چند نفرن، می‌گیم:'),
    (117.55, 119.27, '<span class="sub-en-only">Are they traveling?</span>'),
    # Scene 6: Quiz (119.52 -> 144.47)
    (119.52, 122.55, '<span class="fa-hi">نوبتِ توئه!</span> <span class="en-inline">book</span> اینجا یعنی رزرو کردن.'),
    (122.70, 126.40, '«آیا سارا الان در حالِ رزروِ آنلاینه؟» کدوم درسته؟'),
    (126.50, 129.00, 'یک: <span class="en-inline">Does Sara booking online?</span>'),
    (129.25, 131.50, 'دو: <span class="en-inline">Is Sara booking online?</span>'),
    (131.60, 134.45, 'دو ثانیه وقت داری...'),
    (134.49, 138.45, '<span class="fa-hi">آفرین</span>، شماره‌ی دو درسته: <span class="en-inline">Is Sara booking online?</span>'),
    (138.55, 144.20, 'سارا یک نفره و <span class="en-inline">-ing</span> هم داریم، پس <span class="en-inline">Is</span> میاد؛ نه <span class="en-inline">Does</span>.'),
    # Scene 7: Cheat-sheet & Challenge (144.47 -> 155.80)
    (144.47, 147.45, 'این فرمولِ سوالی کردن رو سیو کن که شبِ امتحان یادت نره.'),
    (147.61, 151.55, 'ویدیوی بعدی: جواب کوتاه با <span class="en-inline">Yes / No</span> در حالِ استمراری.'),
    (151.75, 155.60, 'حالا تو کامنت‌ها بگو اولِ این جمله، <span class="en-inline">Do</span> میاد یا <span class="en-inline">Are</span>؟'),
]

subs_html = "\n".join(
    f'    <div class="sub-item" id="sub{i}">{txt}</div>'
    for i, (_, _, txt) in enumerate(SUBS)
)
subs_js = "\n".join(
    f"  tl.to('#sub{i}', {{ opacity: 1, duration: 0.14 }}, {s:.2f});\n"
    f"  tl.to('#sub{i}', {{ opacity: 0, duration: 0.14 }}, {max(s+0.2, e-0.14):.2f});"
    for i, (s, e, _) in enumerate(SUBS)
)

# Sunburst rays SVG reusable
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

S1_BLUE_BG_SVG = """<svg class="bg-art-svg" viewBox="0 0 1080 1920" preserveAspectRatio="none">
  <defs>
    <radialGradient id="s1bGlowA" cx="22%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="s1bGlowB" cx="80%" cy="42%" r="46%">
      <stop offset="0%" stop-color="#FACC15" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#FACC15" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="s1bSheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="46%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0B1120" stop-opacity="0.42"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1920" fill="url(#s1bGlowA)"/>
  <rect width="1080" height="1920" fill="url(#s1bGlowB)"/>
  <rect width="1080" height="1920" fill="url(#s1bSheen)"/>
  <g opacity="0.08" fill="#FFFFFF">
    <polygon points="-80,340 1160,140 1160,210 -80,410"/>
    <polygon points="-80,1080 1160,880 1160,940 -80,1140"/>
    <polygon points="-80,1480 1160,1280 1160,1360 -80,1560"/>
  </g>
  <g opacity="0.15" fill="none" stroke="#FFFFFF" stroke-linecap="round">
    <circle cx="118" cy="240" r="32" stroke-width="5"/>
    <circle cx="964" cy="256" r="22" stroke-width="4" stroke-dasharray="10 10"/>
    <circle cx="132" cy="1470" r="42" stroke-width="4" stroke-dasharray="14 12"/>
    <circle cx="948" cy="1430" r="26" stroke-width="5"/>
  </g>
  <g fill="#FEF08A" opacity="0.34">
    <path d="M150 186 L157 208 L179 215 L157 222 L150 244 L143 222 L121 215 L143 208 Z"/>
    <path d="M930 330 L936 346 L952 352 L936 358 L930 374 L924 358 L908 352 L924 346 Z"/>
    <path d="M92 1420 L99 1438 L117 1445 L99 1452 L92 1470 L85 1452 L67 1445 L85 1438 Z"/>
  </g>
  <g font-family="Andika, sans-serif" font-weight="700" fill="#FFFFFF" opacity="0.085">
    <text x="58" y="610" font-size="220" transform="rotate(-14 110 560)">?</text>
    <text x="872" y="620" font-size="200" transform="rotate(14 920 560)">?</text>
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
  <g id="s2Orbit" transform="translate(540, 880)" fill="none">
    <circle r="310" stroke="#CCFBF1" stroke-opacity="0.16" stroke-width="3"/>
    <circle r="480" stroke="#5EEAD4" stroke-opacity="0.22" stroke-width="3.5" stroke-dasharray="18 16"/>
    <circle r="660" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="2.5"/>
    <circle r="840" stroke="#38BDF8" stroke-opacity="0.16" stroke-width="3" stroke-dasharray="10 18"/>
    <circle cx="480" cy="0" r="10" fill="#FACC15" fill-opacity="0.55"/>
    <circle cx="-480" cy="0" r="8" fill="#5EEAD4" fill-opacity="0.60"/>
    <circle cx="0" cy="-480" r="9" fill="#FFFFFF" fill-opacity="0.50"/>
  </g>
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
</svg>"""

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>سوالی کردن حال استمراری — @Prospect.pro</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
@font-face {{ font-family:'Lalezar'; src:url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight:400; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2'); font-weight:400; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'Vazirmatn'; src:url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight:900; }}
@font-face {{ font-family:'Andika'; src:url('assets/fonts/Andika-Regular.ttf') format('truetype'); font-weight:400; }}
@font-face {{ font-family:'Andika'; src:url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight:700; }}

* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{
  width:1080px; height:1920px; overflow:hidden;
  background:#2563EB; font-family:'Vazirmatn',sans-serif;
  -webkit-font-smoothing:antialiased;
}}
#stage {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#camera-rig {{ position:absolute; inset:0; width:1080px; height:1920px; transform-origin:540px 960px; }}
.scene {{ position:absolute; inset:0; width:1080px; height:1920px; overflow:hidden; opacity:0; }}

/* Rich editorial multi-palette radial backgrounds (upgraded studio depth) */
.bg-blue   {{ background:radial-gradient(circle at 52% 34%, #60A5FA 0%, #2563EB 48%, #1E3A8A 84%, #0F1D4A 100%); }}
.bg-teal   {{ background:radial-gradient(circle at 52% 34%, #2DD4BF 0%, #0F766E 48%, #0B4650 82%, #05262E 100%); }}
.bg-indigo {{ background:radial-gradient(circle at 50% 38%, #818CF8 0%, #4F46E5 50%, #1E1B4B 100%); }}
.bg-alert  {{ background:radial-gradient(circle at 50% 34%, #334A73 0%, #17223B 54%, #080E1C 100%); }}
.bg-purple {{ background:radial-gradient(circle at 50% 38%, #A855F7 0%, #7E22CE 50%, #3B0764 100%); }}
.bg-orange {{ background:radial-gradient(circle at 50% 38%, #FB923C 0%, #EA580C 50%, #7C2D12 100%); }}
.bg-amber  {{ background:radial-gradient(circle at 50% 38%, #FBBF24 0%, #D97706 52%, #78350F 100%); }}
.bg-green  {{ background:radial-gradient(circle at 50% 38%, #22C55E 0%, #10964F 52%, #064E29 100%); }}

/* Background textures & graphic motion accents */
.bg-art-svg {{ position:absolute; inset:0; width:1080px; height:1920px; pointer-events:none; }}
.tex-vignette {{ position:absolute; inset:0; pointer-events:none; background:radial-gradient(ellipse at 50% 44%, transparent 52%, rgba(8,12,24,0.38) 100%); }}
.tex-rays {{ position:absolute; inset:-420px; width:1920px; height:2760px; pointer-events:none; opacity:0.18; }}
.tex-ripples {{ position:absolute; inset:0; pointer-events:none; }}
.rc {{ position:absolute; left:50%; top:46%; transform:translate(-50%,-50%); border-radius:50%; border:3px solid rgba(255,255,255,0.16); }}
.rc-dash {{ border-style:dashed; border-width:3px; border-color:rgba(255,255,255,0.22); }}
.tex-bands {{ position:absolute; inset:-220px; pointer-events:none; opacity:0.13; background:repeating-linear-gradient(-28deg, #FFFFFF 0px, #FFFFFF 46px, transparent 46px, transparent 118px); }}
.tex-halftone {{ position:absolute; inset:0; pointer-events:none; opacity:0.16; background-image:radial-gradient(#FFFFFF 3.4px, transparent 3.8px); background-size:36px 36px; }}
.tex-grid {{ position:absolute; inset:0; pointer-events:none; opacity:0.14; background-image:linear-gradient(to right, rgba(255,255,255,0.48) 1.5px, transparent 1.5px), linear-gradient(to bottom, rgba(255,255,255,0.48) 1.5px, transparent 1.5px); background-size:64px 64px; }}

/* Studio Hazard caution tape stripes for Scene 4 */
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
.headline {{ position:absolute; top:180px; left:32px; right:32px; text-align:center; color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:78px; line-height:1.12; letter-spacing:0.3px; text-shadow:0 7px 0 #111111, 0 14px 26px rgba(0,0,0,0.40); }}
.card {{ background:#FFFFFF; border:6px solid #111111; border-radius:30px; box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.34); }}
.cream-box {{ background:#FEF9C3; border:5px solid #111111; border-radius:24px; box-shadow:0 8px 0 #111111; color:#111827; font-weight:900; text-align:center; }}

/* Locked Word-Token Color System (Strict LTR) */
.ltr {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; display:inline-block; }}
.ltr-row {{ direction:ltr; unicode-bidi:isolate; display:flex; align-items:center; justify-content:center; gap:12px; flex-wrap:nowrap; }}

.wblock {{
  direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700;
  display:inline-flex; align-items:center; justify-content:center;
  padding:10px 20px; border-radius:20px; border:5px solid #111111;
  box-shadow:0 8px 0 #111111; white-space:nowrap;
  transform-origin:center bottom;
}}
.wb-subj {{ background:#111827; color:#FFFFFF; }}
.wb-be   {{ background:#38BDF8; color:#0F172A; }}
.wb-ing  {{ background:#FACC15; color:#111111; }}
.wb-obj  {{ background:#F1F5F9; color:#0F172A; }}
.wb-bad  {{ background:#EF4444; color:#FFFFFF; }}
.wb-ok   {{ background:#16A34A; color:#FFFFFF; }}
.wb-q    {{ background:#16A34A; color:#FFFFFF; }}

.ing-hi {{
  background:#FFFFFF; color:#111111; border:3.5px solid #111111;
  border-radius:12px; padding:0 10px; margin-left:4px;
  display:inline-block;
}}
.sticker {{ position:absolute; object-fit:contain; filter:drop-shadow(0 18px 24px rgba(0,0,0,0.38)); pointer-events:none; }}

/* ============== SCENE 1: HOOK (Classroom) ============== */
.s1-boy {{ top:308px; left:50%; transform:translateX(-50%); width:450px; height:450px; }}
.s1-bubble {{
  position:absolute; left:48px; right:48px;
  padding:22px 28px; display:flex; align-items:center; gap:18px;
  font-size:38px; font-weight:900; color:#111827; opacity:0;
}}
.s1-qchip {{
  width:62px; height:62px; border-radius:18px; flex-shrink:0;
  background:#38BDF8; color:#0F172A; border:4px solid #111111;
  box-shadow:0 5px 0 #111111;
  font-family:'Lalezar',sans-serif; font-size:44px;
  display:flex; align-items:center; justify-content:center;
}}
.s1-tag {{
  position:absolute; top:1078px; left:50%; transform:translateX(-50%) rotate(-1.2deg);
  background:#111827; color:#FFFFFF; border:5px solid #FACC15;
  box-shadow:0 8px 0 #111111; border-radius:999px;
  padding:16px 40px; font-size:37px; font-weight:900;
  white-space:nowrap; opacity:0;
}}
.s1-teaser {{
  position:absolute; top:1214px; left:46px; right:46px;
  padding:28px 28px; font-size:38px; line-height:1.45; transform:rotate(0.8deg); opacity:0;
}}
.s1-tobe-pill {{
  display:inline-block; background:#38BDF8; color:#0F172A;
  border:4px solid #111111; box-shadow:0 4px 0 #111111;
  padding:2px 18px; border-radius:14px; margin:0 6px;
  font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate;
}}

/* ============== SCENE 2: RULE & KINETIC SWAP (Blueprint) ============== */
.s2-pos {{
  position:absolute; top:306px; left:44px; right:44px;
  padding:24px 24px 28px; text-align:center; background:#FFFDF7;
  transform:rotate(-0.8deg); opacity:0;
}}
.mini-tag {{
  display:inline-block; background:#111827; color:#FACC15;
  font-size:33px; font-weight:900; padding:8px 28px; border-radius:999px;
  border:4px solid #111111; box-shadow:0 5px 0 rgba(0,0,0,0.22);
  margin-bottom:18px;
}}
.s2-connector {{
  position:absolute; top:608px; left:50%; transform:translateX(-50%); z-index:12;
  width:80px; height:80px; border-radius:50%; background:#FACC15;
  border:5px solid #111111; box-shadow:0 8px 0 #111111;
  display:flex; align-items:center; justify-content:center; opacity:0;
}}
.s2-recall {{
  position:absolute; top:696px; left:44px; right:44px;
  padding:28px 22px 34px; text-align:center; opacity:0;
}}
.swap-stage {{
  position:relative; width:880px; height:196px; margin:8px auto 0;
  background:#FFFBEB; border:4px dashed #D97706; border-radius:24px;
  direction:ltr; unicode-bidi:isolate;
}}
.swap-arc-svg {{
  position:absolute; top:-8px; left:0; width:880px; height:146px;
  overflow:visible; pointer-events:none;
}}
.swap-tok {{
  position:absolute; top:76px; font-size:50px;
}}
.swap-dot {{
  position:absolute; top:92px; font-family:'Andika',sans-serif; font-weight:700;
  font-size:58px; color:#111827;
}}

.s2-hero {{
  position:absolute; top:696px; left:40px; right:40px;
  padding:28px 22px 34px; text-align:center; background:#FFFFFF;
  transform:rotate(0.6deg); opacity:0;
}}
.hero-stage {{
  position:relative; width:912px; height:210px; margin:8px auto 8px;
  background:#F0FDFA; border:4px dashed #0D9488; border-radius:26px;
  direction:ltr; unicode-bidi:isolate;
}}
.hero-slot {{
  position:absolute; top:78px; left:44px; width:108px; height:94px;
  border:4px dashed #38BDF8; border-radius:20px; background:rgba(56,189,248,0.12);
  pointer-events:none;
}}
.hero-tok {{
  position:absolute; top:78px; font-size:52px;
}}
.s2-hero-fa {{
  font-size:40px; font-weight:900; color:#111827; margin-top:24px; opacity:0;
}}
.s2-ing-lock {{
  display:inline-flex; align-items:center; gap:12px; margin-top:18px;
  background:#FEF9C3; border:4.5px solid #111111; box-shadow:0 6px 0 #111111;
  color:#111827; font-size:35px; font-weight:900; padding:12px 28px; border-radius:999px;
  transform:rotate(-1deg); opacity:0;
}}

/* ============== SCENE 3: SUBJECT GROUPS ============== */
.s3-wrap {{
  position:absolute; top:298px; left:46px; right:46px;
  display:flex; flex-direction:column; gap:22px;
}}
.grp-card {{
  padding:22px 26px; opacity:0; transform-origin:center center;
}}
.grp-top {{
  display:flex; align-items:center; justify-content:space-between; margin-bottom:16px;
}}
.grp-meta {{ text-align:right; }}
.grp-fa {{ font-size:37px; font-weight:900; color:#111827; }}
.grp-subjs {{ font-family:'Andika',sans-serif; font-size:34px; font-weight:700; color:#334155; margin-top:4px; direction:ltr; unicode-bidi:isolate; }}
.grp-be-badge {{ font-size:48px; padding:6px 32px; }}
.grp-ex-row {{
  background:#F8FAFC; border:4px solid #111111; border-radius:22px;
  padding:14px 18px; min-height:96px; opacity:0;
}}
.grp-tok {{ font-size:43px; padding:8px 18px; opacity:0; }}

/* ============== SCENE 4: 3 EXAM TRAPS (Midnight-Navy Blueprint) ============== */
.s4-wrap {{
  position:absolute; top:324px; left:42px; right:42px;
  display:flex; flex-direction:column; gap:20px;
}}
.trap-card {{ padding:20px 24px; opacity:0; }}
.trap-head {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:12px; }}
.trap-num {{
  background:#EF4444; color:#FFFFFF; border:4px solid #111111; box-shadow:0 5px 0 #111111;
  font-size:32px; font-weight:900; padding:6px 22px; border-radius:999px; transform:rotate(-1.5deg);
}}
.trap-why {{
  background:#FEF9C3; color:#111827; border:3.5px solid #111111;
  font-size:31px; font-weight:900; padding:6px 20px; border-radius:999px; opacity:0;
}}
.trap-row {{
  display:flex; align-items:center; justify-content:space-between;
  padding:14px 22px; border-radius:18px; border:4px solid #111111;
  font-family:'Andika',sans-serif; font-size:43px; font-weight:700;
  direction:ltr; unicode-bidi:isolate;
}}
.trap-wrong {{ background:#FEE2E2; color:#991B1B; margin-bottom:12px; }}
.trap-right {{ background:#DCFCE7; color:#14532D; opacity:0; }}

/* ============== SCENE 5: 3 TEXTBOOK EXAMPLES ============== */
.ex-sticker {{ top:298px; left:50%; transform:translateX(-50%); width:435px; height:435px; }}
.vocab-pill {{
  position:absolute; top:746px; left:50%; transform:translateX(-50%) rotate(-1.2deg);
  background:#FACC15; color:#111111; border:4.5px solid #111111; box-shadow:0 6px 0 #111111;
  padding:11px 32px; border-radius:999px; font-size:35px; font-weight:900;
  white-space:nowrap; opacity:0;
}}
.ex-fa {{
  position:absolute; top:846px; left:44px; right:44px;
  padding:24px 26px; text-align:center; font-size:42px; font-weight:900; color:#111827;
  opacity:0;
}}
.ex-hint {{
  position:absolute; top:994px; left:50%; transform:translateX(-50%) rotate(0.9deg);
  background:#111827; color:#FFFFFF; border:4px solid #38BDF8; box-shadow:0 6px 0 #111111;
  padding:11px 32px; border-radius:999px; font-size:34px; font-weight:900;
  white-space:nowrap; opacity:0;
}}
.ex-tok-card {{
  position:absolute; top:1106px; left:32px; right:32px;
  padding:28px 14px; opacity:0;
}}
.ex-tok {{ font-size:44px; padding:10px 14px; opacity:0; }}

/* ============== SCENE 6: QUIZ ============== */
.q6-sticker {{ top:282px; left:50%; transform:translateX(-50%); width:365px; height:365px; }}
.q6-vocab {{ top:660px; font-size:35px; }}
.q6-prompt {{
  position:absolute; top:764px; left:44px; right:44px;
  padding:20px 26px; text-align:center; font-size:40px; font-weight:900; color:#111827;
  opacity:0;
}}
.q6-opts {{
  position:absolute; top:898px; left:44px; right:44px;
  display:flex; flex-direction:column; gap:20px;
}}
.q6-opt {{
  display:flex; align-items:center; justify-content:space-between;
  padding:20px 24px; opacity:0;
}}
.q6-num {{
  width:62px; height:62px; border-radius:18px; flex-shrink:0;
  background:#111827; color:#FACC15; border:4px solid #111111;
  font-size:36px; font-weight:900; display:flex; align-items:center; justify-content:center;
}}
.q6-txt {{ font-family:'Andika',sans-serif; font-size:44px; font-weight:700; color:#111827; direction:ltr; unicode-bidi:isolate; }}
.q6-st {{ width:46px; height:46px; display:flex; align-items:center; justify-content:center; opacity:0; }}

.timer-wrap {{
  position:absolute; top:1194px; left:50px; right:50px;
  display:flex; align-items:center; gap:20px; opacity:0;
}}
.timer-num-box {{
  position:relative; width:84px; height:84px; border-radius:22px; flex-shrink:0;
  background:#111827; color:#FACC15; border:5px solid #111111; box-shadow:0 7px 0 #111111;
  font-size:48px; font-weight:900; display:flex; align-items:center; justify-content:center;
}}
.t-digit {{ position:absolute; opacity:0; }}
.timer-track {{
  flex:1; height:30px; border-radius:999px; background:#FFFFFF;
  border:4.5px solid #111111; box-shadow:0 6px 0 #111111; overflow:hidden;
}}
.timer-fill {{ width:100%; height:100%; background:linear-gradient(90deg, #EF4444, #FACC15); }}

.q6-explain {{
  position:absolute; top:1192px; left:44px; right:44px;
  padding:22px 26px; font-size:36px; opacity:0;
}}

.confetti-layer {{ position:absolute; inset:-40px; pointer-events:none; overflow:visible; z-index:20; }}
.conf-p {{ position:absolute; left:50%; top:76%; border:2.5px solid #111111; border-radius:5px; opacity:0; }}

/* ============== SCENE 7: CHEAT-SHEET & CHALLENGE ============== */
.s7-sheet {{
  position:absolute; top:306px; left:34px; right:34px;
  padding:28px 18px; text-align:center; opacity:0;
}}
.s7-map-row {{
  display:flex; align-items:center; justify-content:center; gap:12px;
  margin-top:22px; direction:ltr; unicode-bidi:isolate; flex-wrap:wrap;
}}
.map-pill {{
  font-family:'Andika',sans-serif; font-weight:700; font-size:33px;
  padding:10px 14px; border-radius:16px; border:4px solid #111111; box-shadow:0 5px 0 #111111;
  background:#F8FAFC; color:#111827;
}}
.map-pill strong {{ color:#0284C7; }}

.s7-save {{
  position:absolute; top:668px; left:50%; transform:translateX(-50%) rotate(-1.2deg);
  background:#111827; color:#FACC15; border:4.5px solid #FACC15; box-shadow:0 8px 0 #111111;
  padding:15px 36px; border-radius:999px; font-size:34px; font-weight:900;
  display:inline-flex; align-items:center; gap:12px; white-space:nowrap; opacity:0;
}}

.s7-next {{
  position:absolute; top:794px; left:44px; right:44px;
  padding:24px 26px; text-align:center; font-size:36px; font-weight:900; color:#111827;
  opacity:0;
}}

.s7-challenge {{
  position:absolute; top:966px; left:44px; right:44px;
  padding:30px 26px; text-align:center; transform:rotate(0.8deg); opacity:0;
}}
.s7-ch-tag {{
  display:inline-flex; align-items:center; gap:10px;
  background:#111827; color:#FFFFFF; border:4px solid #111111;
  padding:9px 28px; border-radius:999px; font-size:33px; font-weight:900; margin-bottom:18px;
}}
.s7-ch-sent {{
  font-family:'Andika',sans-serif; font-size:54px; font-weight:700; color:#111827;
  direction:ltr; unicode-bidi:isolate; margin-bottom:16px;
}}
.s7-ch-blank {{
  display:inline-block; min-width:132px; border-bottom:7px solid #16A34A; margin-right:10px;
}}
.s7-ch-ask {{ font-size:35px; font-weight:900; color:#111827; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="reel-part15" data-start="0" data-duration="{TOTAL_DUR}" data-width="1080" data-height="1920">
  <!-- Persistent Top Progress Bar -->
  <div class="progress-track"><div id="progress-fill"></div></div>

  <!-- Minimal Persistent Watermark -->
  <div class="top-watermark">
    <span class="wm-handle">@Prospect.pro</span>
    <span>•</span>
    <span>پایه نهم</span>
  </div>

  <div id="camera-rig">

    <!-- ==================== SCENE 1: HOOK (bg-blue + rays) ==================== -->
    <div class="scene bg-blue" id="scene1">
      {S1_BLUE_BG_SVG}
      <div class="tex-halftone" style="opacity:0.12;"></div>
      <div class="tex-vignette"></div>
      <div style="position:absolute;left:50%;top:535px;width:540px;height:540px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle, rgba(254,240,138,0.24) 0%, rgba(255,255,255,0.08) 48%, transparent 72%);border:4px dashed rgba(254,240,138,0.38);pointer-events:none;"></div>
      <div class="kicker">سوالِ بله / خیر در حالِ استمراری</div>
      <div class="headline">چطوری حال استمراری رو سوالی کنیم؟</div>

      <img class="sticker s1-boy" id="s1Boy" src="assets/stickers/hook_boy.png" alt="student" />

      <div class="card s1-bubble" id="s1B1" style="top:790px;transform:rotate(-0.8deg);">
        <div class="s1-qchip">؟</div>
        <div>«آیا الان در حالِ درس خوندنی؟»</div>
      </div>
      <div class="card s1-bubble" id="s1B2" style="top:932px;transform:rotate(0.7deg);">
        <div class="s1-qchip" style="background:#FACC15;">؟</div>
        <div>«آیا در حالِ بازدید از تهرانی؟»</div>
      </div>

      <div class="s1-tag" id="s1Tag">سوال با <span class="ltr" style="color:#38BDF8;margin:0 6px;">Yes / No</span></div>

      <div class="cream-box s1-teaser" id="s1Teaser">
        هیچ کلمه‌ای اضافه نمی‌شه؛ فقط <span class="s1-tobe-pill">to be</span> میاد اولِ جمله
      </div>
    </div>

    <!-- ==================== SCENE 2: RULE & KINETIC SWAP (bg-teal + ripples) ==================== -->
    <div class="scene bg-teal" id="scene2">
      <div class="tex-grid" style="opacity:0.15;"></div>
      {S2_BG_SVG}
      <div class="tex-vignette"></div>
      <div class="kicker">قانونِ اصلیِ سوالی کردن</div>
      <div class="headline">فقط جای یه کلمه عوض می‌شه</div>

      <!-- Phase 2A: Positive Recall -->
      <div class="card s2-pos" id="s2Pos">
        <div class="mini-tag">یادآوریِ جمله‌ی مثبت</div>
        <div class="ltr-row" style="font-size:44px;">
          <span class="wblock wb-subj">Ali</span>
          <span class="wblock wb-be">is</span>
          <span class="wblock wb-ing">study<span class="ing-hi">ing</span></span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:52px;color:#111827;">.</span>
        </div>
        <div style="font-size:35px;font-weight:700;color:#334155;margin-top:14px;">علی الان در حالِ درس خوندنه.</div>
      </div>

      <div class="s2-connector" id="s2Conn">
        <svg width="42" height="42" viewBox="0 0 36 36" fill="none"><path d="M18 6V28M18 28L9 19M18 28L27 19" stroke="#111111" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>

      <!-- Phase 2B: Lesson 1 Kinetic Recall -->
      <div class="card s2-recall" id="s2Recall">
        <div class="mini-tag" style="background:#FACC15;color:#111111;border:3px solid #111111;">یادآوریِ درسِ ۱</div>
        <div class="swap-stage">
          <svg class="swap-arc-svg" viewBox="0 0 840 140">
            <defs>
              <marker id="arr1" markerUnits="userSpaceOnUse" markerWidth="28" markerHeight="28" refX="21" refY="14" orient="auto">
                <path d="M 3 4 L 24 14 L 3 24 Q 10 14 3 4 Z" fill="#111111" />
              </marker>
            </defs>
            <path id="recallArc" d="M 318 68 Q 214 -14 132 60" fill="none" stroke="#111111" stroke-width="7.5" stroke-linecap="round" marker-end="url(#arr1)" stroke-dasharray="280" stroke-dashoffset="280" opacity="0" />
          </svg>
          <span class="wblock wb-subj swap-tok" id="recHe" style="left:114px;">He</span>
          <span class="wblock wb-be swap-tok" id="recIs" style="left:272px;">is</span>
          <span class="wblock wb-obj swap-tok" id="recHappy" style="left:404px;">happy</span>
          <span class="swap-dot" id="recDot" style="left:624px;">.</span>
          <span class="wblock wb-q swap-tok" id="recQ" style="left:634px;opacity:0;">?</span>
        </div>
      </div>

      <!-- Phase 2C: Hero Present Continuous Swap (with Dim-Rest-of-Sentence Trick!) -->
      <div class="card s2-hero" id="s2Hero">
        <div class="mini-tag" style="background:#38BDF8;color:#0F172A;border:3px solid #111111;">اینجا هم دقیقاً همونه</div>
        <div class="hero-stage">
          <div class="hero-slot"></div>
          <svg class="swap-arc-svg" style="width:880px;height:146px;top:-12px;" viewBox="0 0 880 146">
            <defs>
              <marker id="arr2" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="23" refY="15" orient="auto">
                <path d="M 3 4 L 25 15 L 3 26 Q 10 15 3 4 Z" fill="#111111" />
              </marker>
            </defs>
            <path id="heroArc" d="M 272 72 Q 176 -16 92 64" fill="none" stroke="#111111" stroke-width="8" stroke-linecap="round" marker-end="url(#arr2)" stroke-dasharray="310" stroke-dashoffset="310" opacity="0" />
          </svg>
          <span class="wblock wb-subj hero-tok" id="hAli" style="left:64px;">Ali</span>
          <span class="wblock wb-be hero-tok" id="hIs" style="left:214px;">is</span>
          <span class="wblock wb-ing hero-tok" id="hStudy" style="left:348px;">study<span class="ing-hi" id="hIng">ing</span></span>
          <span class="swap-dot" id="hDot" style="left:708px;top:92px;">.</span>
          <span class="wblock wb-q hero-tok" id="hQ" style="left:716px;opacity:0;">?</span>
        </div>
        <div class="s2-hero-fa" id="s2HeroFa">آیا علی الان در حالِ درس خوندنه؟</div>
        <div class="s2-ing-lock" id="s2IngLock">{SVG_LOCK} <span><span class="ltr">-ing</span> آخرِ فعل همون‌جا می‌مونه</span></div>
      </div>
    </div>

    <!-- ==================== SCENE 3: 3 SUBJECT GROUPS (bg-indigo + halftone) ==================== -->
    <div class="scene bg-indigo" id="scene3">
      <div class="tex-halftone"></div>
      <div class="tex-vignette"></div>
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
              <div class="grp-fa">برای چند نفر یا <span class="ltr" style="font-size:30px;">you</span></div>
              <div class="grp-subjs">We / You / They / Ali &amp; Reza</div>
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
              <div class="grp-fa">فقط برای <span class="ltr" style="font-size:30px;">I</span> (من)</div>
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

    <!-- ==================== SCENE 4: 3 EXAM TRAPS (bg-hazard + caution tape) ==================== -->
    <div class="scene bg-alert" id="scene4">
      <div class="tex-grid"></div>
      <div class="tex-vignette"></div>
      <div class="hazard-tape" style="top:94px;"></div>
      <div class="hazard-tape" style="bottom:228px;"></div>
      <div class="kicker" style="top:144px;">{SVG_WARN} <span>هشدارِ امتحانی</span></div>
      <div class="headline" style="top:220px;">۳ تله معروف امتحان</div>

      <div class="s4-wrap">
        <div class="card trap-card" id="t1Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۱</div>
            <div class="trap-why" id="t1Why">با <span class="ltr">-ing</span> سراغِ <span class="ltr">Do / Does</span> نرو</div>
          </div>
          <div class="trap-row trap-wrong">
            <span><span class="pen-strike">Does<svg viewBox="0 0 120 50" preserveAspectRatio="none"><path id="penT1" d="M -4 44 Q 60 22 124 6" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round" stroke-dasharray="150" stroke-dashoffset="150"/></svg></span> Reza reading?</span>
            {SVG_X}
          </div>
          <div class="trap-row trap-right" id="t1Fix">
            <span><strong>Is</strong> Reza reading?</span>
            {SVG_OK}
          </div>
        </div>

        <div class="card trap-card" id="t2Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۲</div>
            <div class="trap-why" id="t2Why">فقط لحنِ سوالی کافی نیست</div>
          </div>
          <div class="trap-row trap-wrong">
            <span><span class="pen-strike">Ali is<svg viewBox="0 0 140 50" preserveAspectRatio="none"><path id="penT2" d="M -4 44 Q 70 22 144 6" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round" stroke-dasharray="170" stroke-dashoffset="170"/></svg></span> studying?</span>
            {SVG_X}
          </div>
          <div class="trap-row trap-right" id="t2Fix">
            <span><strong>Is Ali</strong> studying?</span>
            {SVG_OK}
          </div>
        </div>

        <div class="card trap-card" id="t3Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۳</div>
            <div class="trap-why" id="t3Why"><span class="ltr">-ing</span> رو جا ننداز</div>
          </div>
          <div class="trap-row trap-wrong">
            <span>Are they <span class="pen-strike">read<svg viewBox="0 0 110 50" preserveAspectRatio="none"><path id="penT3" d="M -4 44 Q 55 22 114 6" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/></svg></span>?</span>
            {SVG_X}
          </div>
          <div class="trap-row trap-right" id="t3Fix">
            <span>Are they read<span class="ing-hi" style="background:#FACC15;">ing</span>?</span>
            {SVG_OK}
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5A: SARA READING (bg-purple + bands) ==================== -->
    <div class="scene bg-purple" id="scene5A">
      <div class="tex-bands"></div>
      <div class="tex-vignette"></div>
      <div class="kicker">مثالِ کتابِ درسی • ۱ از ۳</div>
      <div class="headline">سوال با یک نفر (مفرد)</div>

      <img class="sticker ex-sticker" src="assets/stickers/sara_reading.png" alt="Sara reading" />
      <div class="card ex-fa" id="e5aFa" style="top:768px;">«آیا سارا الان در حالِ کتاب خوندنه؟»</div>
      <div class="ex-hint" id="e5aHint" style="top:918px;">سارا (یک نفر) ← <span class="ltr" style="color:#38BDF8;">Is</span></div>
      <div class="card ex-tok-card" id="e5aBox" style="top:1036px;">
        <div class="ltr-row">
          <span class="wblock wb-be ex-tok" id="e5a1">Is</span>
          <span class="wblock wb-subj ex-tok" id="e5a2">Sara</span>
          <span class="wblock wb-ing ex-tok" id="e5a3">read<span class="ing-hi">ing</span></span>
          <span class="wblock wb-obj ex-tok" id="e5a4">a book</span>
          <span class="wblock wb-q ex-tok" id="e5a5">?</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5B: VISITING TEHRAN (bg-orange + rays) ==================== -->
    <div class="scene bg-orange" id="scene5B">
      <div class="tex-halftone" style="opacity:0.15;"></div>
      <div class="tex-vignette"></div>
      <div class="kicker">مثالِ کتابِ درسی • ۲ از ۳</div>
      <div class="headline">سوال با <span class="ltr" style="color:#FACC15;-webkit-text-stroke:3px #111111;paint-order:stroke fill;text-shadow:0 6px 0 #111111;">you</span></div>

      <img class="sticker ex-sticker" src="assets/stickers/tehran_tourist.png" alt="Visiting Tehran" />
      <div class="vocab-pill" id="e5bVoc">لغتِ کتاب: <span class="ltr">visit</span> = بازدید کردن</div>
      <div class="card ex-fa" id="e5bFa">«آیا الان در حالِ بازدید از تهرانی؟»</div>
      <div class="ex-hint" id="e5bHint">فاعل <span class="ltr" style="color:#38BDF8;">you</span> ← <span class="ltr" style="color:#38BDF8;">Are</span></div>
      <div class="card ex-tok-card" id="e5bBox">
        <div class="ltr-row">
          <span class="wblock wb-be ex-tok" id="e5b1">Are</span>
          <span class="wblock wb-subj ex-tok" id="e5b2">you</span>
          <span class="wblock wb-ing ex-tok" id="e5b3">visit<span class="ing-hi">ing</span></span>
          <span class="wblock wb-obj ex-tok" id="e5b4">Tehran</span>
          <span class="wblock wb-q ex-tok" id="e5b5">?</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5C: TRAVELING BOYS (bg-teal + halftone) ==================== -->
    <div class="scene bg-teal" id="scene5C">
      <div class="tex-grid" style="opacity:0.14;"></div>
      <div class="tex-vignette"></div>
      <div class="kicker">مثالِ کتابِ درسی • ۳ از ۳</div>
      <div class="headline">سوال با چند نفر (جمع)</div>

      <img class="sticker ex-sticker" src="assets/stickers/traveling_boys.png" alt="Traveling" />
      <div class="vocab-pill" id="e5cVoc">لغتِ کتاب: <span class="ltr">travel</span> = سفر کردن</div>
      <div class="card ex-fa" id="e5cFa">«آیا اونا الان در حالِ سفر کردنن؟»</div>
      <div class="ex-hint" id="e5cHint">چند نفر (<span class="ltr" style="color:#38BDF8;">they</span>&#x200F;) ← <span class="ltr" style="color:#38BDF8;">Are</span></div>
      <div class="card ex-tok-card" id="e5cBox">
        <div class="ltr-row">
          <span class="wblock wb-be ex-tok" id="e5c1">Are</span>
          <span class="wblock wb-subj ex-tok" id="e5c2">they</span>
          <span class="wblock wb-ing ex-tok" id="e5c3">travel<span class="ing-hi">ing</span></span>
          <span class="wblock wb-q ex-tok" id="e5c4">?</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: INTERACTIVE QUIZ (bg-amber + rays) ==================== -->
    <div class="scene bg-amber" id="scene6">
      {RAYS_SVG}
      <div class="tex-vignette"></div>
      <div class="kicker">{SVG_BOLT} <span>آزمونِ ۲ ثانیه‌ای</span></div>
      <div class="headline">کدوم جمله درسته؟</div>

      <img class="sticker q6-sticker" src="assets/stickers/sara_booking.png" alt="Sara booking online" />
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

    <!-- ==================== SCENE 7: CHEAT-SHEET & CHALLENGE (bg-green + ripples) ==================== -->
    <div class="scene bg-green" id="scene7">
      {RIPPLES_HTML}
      <div class="tex-vignette"></div>
      <div class="kicker">جمع‌بندیِ شبِ امتحان</div>
      <div class="headline">فرمول سوالی کردن</div>

      <div class="card s7-sheet" id="s7Sheet">
        <div class="ltr-row" style="font-size:38px;gap:8px;">
          <span class="wblock wb-be" style="padding:10px 14px;">Am / Is / Are</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:38px;">+</span>
          <span class="wblock wb-subj" style="padding:10px 14px;">Subject</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:38px;">+</span>
          <span class="wblock wb-ing" style="padding:10px 14px;">V-ing</span>
          <span style="font-family:'Andika',sans-serif;font-weight:700;font-size:38px;">+</span>
          <span class="wblock wb-q" style="padding:10px 14px;">?</span>
        </div>
        <div class="s7-map-row">
          <span class="map-pill"><strong>Am</strong> ➔ I</span>
          <span class="map-pill"><strong>Is</strong> ➔ He / She / It</span>
          <span class="map-pill"><strong>Are</strong> ➔ We / You / They</span>
        </div>
      </div>

      <div class="s7-save" id="s7Save">{SVG_BOOKMARK} <span>سیو کن که شبِ امتحان یادت نره</span></div>

      <div class="card s7-next" id="s7Next">
        ویدیوی بعدی: <strong>جواب کوتاه با <span class="ltr" style="color:#0284C7;">Yes / No</span></strong> در حالِ استمراری
      </div>

      <div class="cream-box s7-challenge" id="s7Challenge">
        <div class="s7-ch-tag">{SVG_CHAT} <span>چالشِ کامنت</span></div>
        <div class="s7-ch-sent"><span class="s7-ch-blank">&nbsp;&nbsp;&nbsp;&nbsp;</span> you watching TV?</div>
        <div class="s7-ch-ask">اولِ این جمله <span class="ltr" style="color:#EF4444;">Do</span> میاد یا <span class="ltr" style="color:#16A34A;">Are</span>؟ تو کامنت بنویس!</div>
      </div>
    </div>

  </div><!-- /camera-rig -->

  <!-- Persistent Bottom Bar & Live Subtitles -->
  <div class="bottom-bar"></div>
  <div id="sub-wrap">
{subs_html}
  </div>
</div>

<script>
const TOTAL = {TOTAL_DUR};

// Deterministic 18-particle confetti burst for Quiz reveal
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

// Global top progress bar + gentle sunburst rotation
tl.to('#progress-fill', {{ width: '100%', duration: TOTAL, ease: 'none' }}, 0);
tl.to('.tex-rays', {{ rotation: 60, duration: TOTAL, ease: 'none' }}, 0);
tl.to('#s2Orbit', {{ rotation: 22, svgOrigin: '540 880', duration: 27.0, ease: 'none' }}, 14.93);

// Live Subtitles
{subs_js}

// ==================== SCENE 1: HOOK (0.00 -> 14.93) ====================
tl.set('#scene1', {{ opacity: 1 }}, 0);
tl.from('#s1Boy', {{ scale: 0.84, y: 26, opacity: 0, duration: 0.50, ease: 'back.out(1.6)' }}, 0.05);
tl.fromTo('#s1B1', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 0.40);
tl.fromTo('#s1B2', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 3.45);
tl.fromTo('#s1Tag', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 7.21);
tl.fromTo('#s1Teaser', {{ y: 24, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 10.03);
tl.to('#scene1', {{ opacity: 0, duration: 0.28 }}, 14.65);

// ==================== SCENE 2: RULE & KINETIC SWAP (14.93 -> 41.71) ====================
tl.fromTo('#scene2', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 14.93);
tl.fromTo('#s2Conn', {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: 'back.out(2.0)' }}, 21.15);
tl.fromTo('#s2Pos', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 15.25);
tl.to('#s2Pos', {{ scale: 1.03, duration: 0.20, yoyo: true, repeat: 1 }}, 17.30);

// Phase 2B: Lesson 1 Kinetic Recall (21.34 -> 29.34)
tl.fromTo('#s2Recall', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 21.34);
// Dim 'happy' slightly during swap
tl.to('#recHappy', {{ opacity: 0.45, duration: 0.25 }}, 25.60);
tl.set('#recallArc', {{ opacity: 1 }}, 25.75);
tl.to('#recallArc', {{ strokeDashoffset: 0, duration: 0.65, ease: 'power2.out' }}, 25.75);
tl.to('#recIs', {{ x: -168, y: -48, duration: 0.36, ease: 'power2.out' }}, 25.95);
tl.to('#recIs', {{ y: 0, duration: 0.28, ease: 'bounce.out' }}, 26.31);
tl.to('#recHe', {{ x: 124, duration: 0.45, ease: 'power2.inOut' }}, 26.05);
tl.to('#recHappy', {{ opacity: 1, duration: 0.25 }}, 27.40);
tl.to('#recDot', {{ opacity: 0, duration: 0.18 }}, 27.65);
tl.fromTo('#recQ', {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(2.0)' }}, 27.85);

// Phase 2C: Hero Present Continuous Swap (29.34 -> 41.71)
tl.to('#s2Recall', {{ opacity: 0, scale: 0.94, duration: 0.28 }}, 29.34);
tl.fromTo('#s2Hero', {{ y: 28, scale: 0.95, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 29.58);

// Dim-Rest-of-Sentence Trick: dim 'studying' while 'is' arcs over 'Ali'!
tl.to('#hStudy', {{ opacity: 0.40, duration: 0.28 }}, 33.10);
tl.set('#heroArc', {{ opacity: 1 }}, 33.28);
tl.to('#heroArc', {{ strokeDashoffset: 0, duration: 0.72, ease: 'power2.out' }}, 33.28);
tl.to('#hIs', {{ x: -162, y: -64, duration: 0.42, ease: 'power2.out' }}, 33.65);
tl.to('#hAli', {{ x: 122, duration: 0.48, ease: 'power2.inOut' }}, 33.80);
tl.to('#hIs', {{ y: 0, duration: 0.32, ease: 'bounce.out' }}, 34.07);
tl.to('#hDot', {{ opacity: 0, duration: 0.18 }}, 34.85);
tl.to('#hStudy', {{ opacity: 1, duration: 0.25 }}, 35.05);
tl.fromTo('#hQ', {{ scale: 0.35, y: -28, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.40, ease: 'back.out(2.2)' }}, 35.15);

// Mid-scene camera punch on hero landing (35.25)
tl.to('#camera-rig', {{ scale: 1.035, duration: 0.14, ease: 'power2.out' }}, 35.25);
tl.to('#camera-rig', {{ scale: 1.0, duration: 0.28, ease: 'power2.inOut' }}, 35.39);

tl.fromTo('#s2HeroFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 36.66);
tl.to('#hIng', {{ scale: 1.22, duration: 0.22, yoyo: true, repeat: 1 }}, 39.22);
tl.fromTo('#s2IngLock', {{ y: 18, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 39.22);

tl.to('#scene2', {{ opacity: 0, duration: 0.28 }}, 41.43);

// ==================== SCENE 3: SUBJECT GROUPS (41.71 -> 65.40) ====================
tl.fromTo('#scene3', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 41.71);

// Card 1: Is + Word-by-Word Kinetic Tokens
tl.fromTo('#gIs', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 45.63);
tl.fromTo('#gIsRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24 }}, 51.20);
tl.fromTo(['#gi1','#gi2','#gi3','#gi4'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.26, stagger: 0.16, ease: 'back.out(1.7)' }},
  51.35
);

// Card 2: Are + Spotlight Dim Card 1 + Word-by-Word Tokens
tl.to('#gIs', {{ opacity: 0.45, scale: 0.97, duration: 0.32 }}, 52.98);
tl.fromTo('#gAre', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 52.98);
tl.fromTo('#gAreRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24 }}, 59.70);
tl.fromTo(['#ga1','#ga2','#ga3','#ga4'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.26, stagger: 0.16, ease: 'back.out(1.7)' }},
  59.85
);

// Card 3: Am + Spotlight Dim Card 2 + Word-by-Word Tokens
tl.to('#gAre', {{ opacity: 0.45, scale: 0.97, duration: 0.32 }}, 61.35);
tl.fromTo('#gAm', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 61.35);
tl.fromTo('#gAmRow', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, 63.95);
tl.fromTo(['#gm1','#gm2','#gm3','#gm4'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.14, ease: 'back.out(1.7)' }},
  64.10
);

tl.to(['#gIs','#gAre'], {{ opacity: 1, scale: 1, duration: 0.22 }}, 64.80);
tl.to('#scene3', {{ opacity: 0, duration: 0.28 }}, 65.12);

// ==================== SCENE 4: 3 EXAM TRAPS (65.40 -> 91.89) ====================
tl.fromTo('#scene4', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 65.40);

// Trap 1 (69.26) + micro-shake
tl.fromTo('#t1Card', {{ x: 42, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 69.26);
tl.to('#t1Card', {{ x: -13, duration: 0.055, yoyo: true, repeat: 3 }}, 69.50);
tl.to('#penT1', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 69.56);
tl.fromTo('#t1Why', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 71.92);
tl.fromTo('#t1Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 75.42);

// Trap 2 (77.78) + dim Trap 1 + micro-shake
tl.to('#t1Card', {{ opacity: 0.56, duration: 0.28 }}, 77.78);
tl.fromTo('#t2Card', {{ x: 42, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 77.78);
tl.to('#t2Card', {{ x: -13, duration: 0.055, yoyo: true, repeat: 3 }}, 78.02);
tl.to('#penT2', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 78.08);
tl.fromTo('#t2Why', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 79.40);
tl.fromTo('#t2Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 83.58);

// Trap 3 (85.42) + dim Trap 2 + micro-shake
tl.to('#t2Card', {{ opacity: 0.56, duration: 0.28 }}, 85.42);
tl.fromTo('#t3Card', {{ x: 42, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 85.42);
tl.to('#t3Card', {{ x: -13, duration: 0.055, yoyo: true, repeat: 3 }}, 85.66);
tl.to('#penT3', {{ strokeDashoffset: 0, duration: 0.28, ease: 'power2.out' }}, 85.72);
tl.fromTo('#t3Why', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 87.40);
tl.fromTo('#t3Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 89.60);

tl.to(['#t1Card','#t2Card'], {{ opacity: 1, duration: 0.24 }}, 91.15);
tl.to('#scene4', {{ opacity: 0, duration: 0.28 }}, 91.60);

// ==================== SCENE 5A/5B/5C: 3 TEXTBOOK EXAMPLES (91.89 -> 119.52) ====================
// 5A: Is Sara reading a book? (91.89 -> 102.23) — ZERO pre-clutter: token card enters ONLY at 100.00!
tl.fromTo('#scene5A', {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.17, ease: 'power2.out' }}, 91.89);
tl.fromTo('#e5aFa', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 94.43);
tl.fromTo('#e5aHint', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 97.99);
tl.fromTo('#e5aBox', {{ y: 22, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28 }}, 100.00);
tl.fromTo(['#e5a1','#e5a2','#e5a3','#e5a4','#e5a5'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.26, stagger: 0.14, ease: 'back.out(1.7)' }},
  100.12
);
tl.to('#scene5A', {{ opacity: 0, duration: 0.26 }}, 101.97);

// 5B: Are you visiting Tehran? (102.23 -> 111.28)
tl.to('#scene5B', {{ opacity: 1, duration: 0.26 }}, 102.23);
tl.fromTo('#e5bVoc', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 102.50);
tl.fromTo('#e5bFa', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 104.65);
tl.fromTo('#e5bHint', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 107.37);
tl.fromTo('#e5bBox', {{ y: 22, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28 }}, 109.32);
tl.fromTo(['#e5b1','#e5b2','#e5b3','#e5b4','#e5b5'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.26, stagger: 0.14, ease: 'back.out(1.7)' }},
  109.44
);
tl.to('#scene5B', {{ opacity: 0, duration: 0.26 }}, 111.02);

// 5C: Are they traveling? (111.28 -> 119.52)
tl.to('#scene5C', {{ opacity: 1, duration: 0.26 }}, 111.28);
tl.fromTo('#e5cVoc', {{ scale: 0.84, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 111.48);
tl.fromTo('#e5cFa', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 113.79);
tl.fromTo('#e5cHint', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 116.09);
tl.fromTo('#e5cBox', {{ y: 22, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28 }}, 117.48);
tl.fromTo(['#e5c1','#e5c2','#e5c3','#e5c4'],
  {{ y: 18, scale: 0.84, opacity: 0 }},
  {{ y: 0, scale: 1, opacity: 1, duration: 0.26, stagger: 0.15, ease: 'back.out(1.7)' }},
  117.60
);
tl.to('#scene5C', {{ opacity: 0, duration: 0.28 }}, 119.24);

// ==================== SCENE 6: INTERACTIVE QUIZ (119.52 -> 144.47) ====================
tl.to('#scene6', {{ opacity: 1, duration: 0.28 }}, 119.52);
tl.fromTo('#q6Voc', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 120.32);
tl.fromTo('#q6Prompt', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 122.78);
tl.fromTo('#q6Opt1', {{ x: 32, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 126.50);
tl.fromTo('#q6Opt2', {{ x: 32, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 129.25);

// Numeric Countdown 2 -> 1 + Timer Bar (132.49 -> 134.49)
tl.fromTo('#q6Timer', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20 }}, 132.30);
tl.fromTo('#td2', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'back.out(1.8)' }}, 132.49);
tl.to('#td2', {{ opacity: 0, scale: 0.7, duration: 0.14 }}, 133.35);
tl.fromTo('#td1', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'back.out(1.8)' }}, 133.49);
tl.to('#q6Fill', {{ width: '0%', duration: 2.00, ease: 'none' }}, 132.49);
tl.to('#q6Timer', {{ opacity: 0, duration: 0.16 }}, 134.40);

// Correct Answer Reveal (134.49) + Camera Punch + Confetti Burst!
tl.to('#q6Opt1', {{ opacity: 0.48, backgroundColor: '#FEE2E2', duration: 0.28 }}, 134.49);
tl.to('#q6St1', {{ opacity: 1, duration: 0.20 }}, 134.49);
tl.to('#q6Opt2', {{ backgroundColor: '#DCFCE7', scale: 1.03, duration: 0.30, ease: 'back.out(1.6)' }}, 134.49);
tl.to('#q6Num2', {{ backgroundColor: '#16A34A', color: '#FFFFFF', duration: 0.25 }}, 134.49);
tl.to('#q6St2', {{ opacity: 1, scale: 1.15, duration: 0.28, ease: 'back.out(2.0)' }}, 134.49);

tl.to('#camera-rig', {{ scale: 1.035, duration: 0.14, ease: 'power2.out' }}, 134.49);
tl.to('#camera-rig', {{ scale: 1.0, duration: 0.28, ease: 'power2.inOut' }}, 134.63);

confParticles.forEach((p, idx) => {{
  tl.fromTo(p.el,
    {{ x: 0, y: 0, scale: 0.4, rotation: 0, opacity: 1 }},
    {{ x: p.dx, y: p.dy, scale: 1.15, rotation: p.rot, opacity: 0, duration: 1.15, ease: 'power2.out', immediateRender: false }},
    134.50 + (idx % 3) * 0.02
  );
}});

tl.fromTo('#q6Explain', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 138.55);
tl.to('#scene6', {{ opacity: 0, duration: 0.28 }}, 144.20);

// ==================== SCENE 7: CHEAT-SHEET & CHALLENGE (144.47 -> 156.13) ====================
tl.to('#scene7', {{ opacity: 1, duration: 0.28 }}, 144.47);
tl.fromTo('#s7Sheet', {{ scale: 0.94, y: 20, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 144.60);
tl.fromTo('#s7Save', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(1.6)' }}, 145.20);
tl.to('#s7Save', {{ scale: 1.05, duration: 0.26, yoyo: true, repeat: 1 }}, 146.00);
tl.fromTo('#s7Next', {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 147.61);
tl.fromTo('#s7Challenge', {{ y: 24, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 151.75);

function updateDynamicText(t) {{
  const recIs = document.getElementById('recIs');
  const recHe = document.getElementById('recHe');
  const hIs = document.getElementById('hIs');
  if (recIs && recHe) {{
    recIs.textContent = t >= 26.20 ? 'Is' : 'is';
    recHe.textContent = t >= 26.20 ? 'he' : 'He';
  }}
  if (hIs) {{
    hIs.textContent = t >= 33.95 ? 'Is' : 'is';
  }}
}}

tl.eventCallback('onUpdate', () => {{ updateDynamicText(tl.time()); }});

window.__timelines = {{ 'reel-part15': tl }};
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

with open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

# ==================== AUTHENTIC PART 14 EMERALD COVER ARCHITECTURE ====================
import shutil
shutil.copy2(os.path.join(PROJ, "assets/stickers/hook_boy.png"), os.path.join(COVER_DIR, "assets/stickers/hook_boy.png"))

cover_html = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>Reels Cover — سوالی کردن حال استمراری</title>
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
.rings {
  position:absolute; left:50%; top:60%; width:1120px; height:1120px;
  transform:translate(-50%,-50%); pointer-events:none;
}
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

.headline-wrap {
  position:absolute; top:332px; left:24px; right:24px;
  display:flex; flex-direction:column; align-items:center; text-align:center;
}
.line-1 {
  font-family:'Lalezar',sans-serif; font-size:138px; line-height:1.06; color:#FFFFFF;
  white-space:nowrap;
  -webkit-text-stroke:11px #032216; paint-order:stroke fill;
  text-shadow:0 12px 0 #032216, 0 24px 44px rgba(0,0,0,0.58);
}
.line-2 {
  margin-top:8px;
  font-family:'Lalezar',sans-serif; font-size:150px; line-height:1.04; color:#FFE600;
  white-space:nowrap;
  -webkit-text-stroke:12px #032216; paint-order:stroke fill;
  text-shadow:0 12px 0 #032216, 0 24px 48px rgba(0,0,0,0.62), 0 0 48px rgba(255,230,0,0.34);
  transform:rotate(-2deg);
}

.hook-row { position:absolute; top:696px; left:0; right:0; display:flex; justify-content:center; }
.hook-badge {
  display:inline-flex; align-items:center; gap:14px;
  padding:15px 38px; border-radius:26px;
  background:linear-gradient(135deg, #F43F5E 0%, #BE123C 100%);
  border:6px solid #FFFFFF;
  box-shadow:0 11px 0 #032216, 0 22px 42px rgba(0,0,0,0.52), 0 0 38px rgba(244,63,94,0.45);
  transform:rotate(-2.2deg);
  color:#FFFFFF; font-size:40px; font-weight:900;
}
.x-mark {
  display:inline-flex; align-items:center; justify-content:center;
  width:46px; height:46px; border-radius:50%; background:#FFE600; color:#BE123C;
  font-weight:900; font-size:32px; border:3.5px solid #032216;
}
.en-inline { direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; font-size:40px; color:#FFE600; }

.hero-boy {
  position:absolute; top:822px; left:58%; transform:translateX(-50%);
  width:550px; height:550px; object-fit:contain;
  filter:drop-shadow(0 26px 34px rgba(0,0,0,0.52));
}
.cue-badge {
  position:absolute; top:920px; left:58px;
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
  font-family:'Andika',sans-serif; font-size:66px; font-weight:700; color:#0F172A; line-height:1.1;
}
.be-pill {
  display:inline-block; background:#38BDF8; color:#0F172A;
  padding:0 20px; border-radius:16px; border:3.5px solid #032216;
}
.ing-pill {
  display:inline-block; background:#FFE600; color:#032216;
  padding:0 10px; margin-left:4px; border-radius:14px; border:3.5px solid #032216;
}
.q-pill {
  display:inline-block; background:#16A34A; color:#FFFFFF;
  padding:0 18px; border-radius:16px; border:3.5px solid #032216;
}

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
<div id="stage" data-composition-id="cover-p15" data-start="0" data-width="1080" data-height="1920" data-duration="1">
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
      <span class="ep-tag">سوالی کردن</span>
    </div>
  </div>

  <div class="headline-wrap">
    <div class="line-1">سوالی حال استمراری</div>
    <div class="line-2">فقط با یه جابه‌جایی!</div>
  </div>

  <div class="hook-row">
    <div class="hook-badge">
      <span class="x-mark">✕</span>
      <span>چرا <span class="en-inline">Does Reza reading</span> غلطه؟</span>
    </div>
  </div>

  <img class="hero-boy" src="assets/stickers/hook_boy.png" />
  <div class="cue-badge">فقط <span class="en-inline" style="color:#032216;font-size:46px;">is</span> میاد اول!</div>

  <div class="en-wrap">
    <div class="en-card">
      <span class="be-pill">Is</span>
      <span>Ali</span>
      <span style="display:inline-flex;align-items:center;">study<span class="ing-pill">ing</span></span>
      <span class="q-pill">?</span>
    </div>
  </div>

  <div class="brand"><span>@Prospect.pro</span></div>
</div>
<script>
  window.__timelines = { 'cover-p15': { duration: () => 1, time: () => {}, pause: () => {} } };
  window.__hf = { duration: 1, fps: 30, width: 1080, height: 1920, seek() {} };
</script>
</body>
</html>
"""

with open(os.path.join(COVER_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(cover_html)

print("Built authentic @Prospect.pro Part 15 HTML + Part 14-matched Emerald Cover!")
