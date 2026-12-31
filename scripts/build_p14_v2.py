import os, json, shutil

BASE = "/working_dir/c_1ef4152708632837"
INTER = f"{BASE}/artifacts/file_generation/ttl=63d/intermediate"
RAW_IMG = f"{BASE}/user_uploaded_files/ttl=63d/tool_generated"
PROJ = f"{INTER}/reel-grammar9-l2-part14"
AUDIO_DIR = f"{INTER}/audio_p14"

os.makedirs(f"{PROJ}/assets/fonts", exist_ok=True)
os.makedirs(f"{PROJ}/assets/img", exist_ok=True)
os.makedirs(f"{PROJ}/assets/audio", exist_ok=True)
os.makedirs(f"{PROJ}/assets/vendor", exist_ok=True)

for f in os.listdir(f"{INTER}/reel-grammar9-l2-part12-v5/assets/fonts"):
    shutil.copy2(f"{INTER}/reel-grammar9-l2-part12-v5/assets/fonts/{f}", f"{PROJ}/assets/fonts/{f}")
shutil.copy2(f"{INTER}/part12-cover/assets/fonts/Lalezar-Regular.ttf", f"{PROJ}/assets/fonts/Lalezar-Regular.ttf")
shutil.copy2(f"{INTER}/reel-grammar9-l2-part12-v5/assets/vendor/gsap.min.js", f"{PROJ}/assets/vendor/gsap.min.js")
if os.path.exists(f"{AUDIO_DIR}/master-mix.mp3"):
    shutil.copy2(f"{AUDIO_DIR}/master-mix.mp3", f"{PROJ}/assets/audio/master-mix.mp3")

shutil.copy2(f"{RAW_IMG}/watermarked_img_9799911506469589720.png", f"{PROJ}/assets/img/sleeping_boy.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_16245279763728075030.png", f"{PROJ}/assets/img/eating_pizza.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_15879880514505000704.png", f"{PROJ}/assets/img/music_off_tv.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_11585793267900674697.png", f"{PROJ}/assets/img/alert_girl.png")
shutil.copy2(f"{INTER}/reel-grammar9-l2-part13-v2/assets/img/painting_sara.png", f"{PROJ}/assets/img/painting_sara.png")

meta = json.load(open(f"{AUDIO_DIR}/p14_meta.json"))
DUR = meta["total_dur"]
QP_S = meta["quiz_pause_start"]
QP_E = meta["quiz_pause_end"]

# Scene boundaries (exact v3 audio sync)
S1_END = 17.66
S2_END = 45.78
S3_END = 66.24
S4_END = 87.94
S5A_END = 98.26
S5B_END = 105.28
S5C_END = 112.64
S6_END = 135.00

# 100% Natural Persian subtitles (evergreen, zero episode numbers, 'در حالِ ... نیست', save CTA)
SUBS = [
    # Scene 1 (0.12..17.52)
    (0.12, 5.71, "علی الان خوابیده؛ اگه بخوایم به انگلیسی بگیم الان در حالِ درس خوندن نیست، چی می‌گیم؟", False),
    (6.23, 8.99, "یا مثلاً خودت الان در حالِ تلویزیون دیدن نیستی.", False),
    (9.52, 12.44, "چطوری جمله‌ی حالِ استمراری رو <span class='sub-hi'>منفی</span> کنیم؟", False),
    (13.00, 17.52, "خیلی ساده‌ست؛ فقط یه کلمه‌ی <span class='en-inline'>not</span> به همون جمله‌ی مثبتی که بلدی اضافه می‌کنیم.", False),

    # Scene 2 (17.80..45.63)
    (17.80, 25.68, "اول یه یادآوریِ کوتاه از ویدیوی قبل: جمله‌ی مثبتش این بود — <span class='en-inline'>Ali is studying.</span> یعنی علی در حالِ درس خوندنه.", False),
    (26.33, 30.87, "یادت هست تو درس ۱ چطوری <span class='en-inline'>am / is / are</span> رو منفی می‌کردیم؟", False),
    (32.00, 37.35, "یه <span class='en-inline'>not</span> می‌ذاشتیم بعدش؛ اینجا هم دقیقاً همونه، فقط بعد از <span class='en-inline'>is</span> یه <span class='en-inline'>not</span> می‌ذاریم:", False),
    (37.83, 39.86, "Ali is not studying.", True),
    (40.28, 45.63, "یعنی علی الان در حالِ درس خوندن نیست؛ و <span class='en-inline'>ing</span> آخرِ فعل همون‌جا می‌مونه.", False),

    # Scene 3 (45.94..66.08)
    (45.94, 50.35, "توی کتاب و حرف زدنِ روزمره، معمولاً <span class='en-inline'>to be</span> و <span class='en-inline'>not</span> رو به هم می‌چسبونیم.", False),
    (50.62, 54.04, "<span class='en-inline'>is</span> و <span class='en-inline'>not</span> می‌شن <span class='en-inline'>isn't</span>؛ یعنی حرفِ <span class='en-inline'>o</span> حذف می‌شه.", False),
    (54.53, 56.94, "<span class='en-inline'>are</span> و <span class='en-inline'>not</span> هم دقیقاً همین‌طور، می‌شن <span class='en-inline'>aren't</span>.", False),
    (57.56, 62.31, "یه استثنای مهم: <span class='en-inline'>am</span> و <span class='en-inline'>not</span> به هم نمی‌چسبن؛ <span class='en-inline'>amn't</span> نداریم!", False),
    (62.66, 66.08, "به‌جاش <span class='en-inline'>I</span> و <span class='en-inline'>am</span> به هم می‌چسبن و می‌گیم: <span class='en-inline'>I'm not</span>.", False),

    # Scene 4 (66.40..87.79)
    (66.40, 69.37, "حالا حواست به سه تا اشتباهِ خیلی رایج تو امتحان باشه!", False),
    (69.85, 75.44, "۱: نگو <span class='en-inline'>Reza doesn't playing</span>؛ وقتی <span class='en-inline'>ing</span> داری، اصلاً سراغ <span class='en-inline'>doesn't</span> نرو، باید <span class='en-inline'>isn't</span> بیاد.", False),
    (76.48, 80.69, "۲: نگو <span class='en-inline'>Reza not playing</span>؛ <span class='en-inline'>not</span> هیچ‌وقت تنها نمی‌آد، حتماً <span class='en-inline'>is</span> می‌خواد.", False),
    (81.77, 84.95, "۳: نگو <span class='en-inline'>Reza isn't play</span>؛ <span class='en-inline'>ing</span> آخرِ فعل رو جا ننداز.", False),
    (85.36, 87.79, "Reza isn't playing.", True),

    # Scene 5A (88.11..98.02)
    (88.11, 90.98, "بیا با سه تا مثالِ روزمره ببینیم چطور استفاده می‌شه.", False),
    (91.23, 96.42, "مثلاً من الان در حالِ تلویزیون دیدن نیستم؛ چون فاعل <span class='en-inline'>I</span> هست، می‌گیم:", False),
    (96.77, 98.02, "I'm not watching TV.", True),

    # Scene 5B (98.52..105.02)
    (98.52, 103.32, "یا برای علی که یه نفره؛ الان در حالِ درس خوندن نیست، خوابیده. پس می‌گیم:", False),
    (103.67, 105.02, "Ali isn't studying.", True),

    # Scene 5C (105.55..112.19)
    (105.55, 110.24, "و برای جمع‌ها: اونا الان در حالِ فوتبال بازی کردن نیستن، دارن پیتزا می‌خورن.", False),
    (110.78, 112.19, "They aren't playing football.", True),

    # Scene 6 Quiz Q (112.80..123.21)
    (112.80, 117.36, "نوبتِ توئه! «سارا الان در حالِ کتاب خوندن نیست» کدوم درسته؟", False),
    (117.81, 119.75, "۱: <span class='en-inline'>Sara doesn't reading.</span>", False),
    (120.18, 121.91, "۲: <span class='en-inline'>Sara isn't reading.</span>", False),
    (122.41, 123.21, "دو ثانیه وقت داری.", False),

    # Scene 6 Quiz A (125.21..134.64)
    (125.21, 127.26, "آفرین، <span class='sub-hi'>شماره‌ی ۲</span> درسته!", False),
    (127.68, 129.14, "Sara isn't reading.", True),
    (129.42, 134.64, "سارا یه نفره و <span class='en-inline'>ing</span> هم داریم، پس می‌شه <span class='en-inline'>isn't</span>؛ اصلاً <span class='en-inline'>doesn't</span> نمی‌خواد.", False),

    # Scene 7 Outro (135.36..150.58)
    (135.36, 140.51, "حالا دیگه هم جمله‌ی مثبت رو بلدی، هم منفی رو؛ این خلاصه رو <span class='sub-hi'>سیو کن</span> که شب امتحان یادت نره.", False),
    (140.81, 144.87, "توی ویدیوی بعدی می‌ریم سراغِ <span class='sub-hi'>سوالی کردنِ حالِ استمراری و جواب کوتاه</span>.", False),
    (145.39, 150.58, "توی کامنت‌ها یه کاری که الان در حالِ انجام دادنش نیستی رو با <span class='en-inline'>I'm not</span> برام بنویس.", False),
]

subs_js = json.dumps(SUBS, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>Part 14 v2 - Negative Present Continuous (Alive Kinetic Tokens)</title>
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
  background:#E11D48; font-family:'Vazirmatn',sans-serif;
}}
#stage {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#camera-rig {{ position:absolute; inset:0; width:1080px; height:1920px; transform-origin:540px 960px; }}
.scene {{ position:absolute; inset:0; width:1080px; height:1920px; overflow:hidden; opacity:0; }}

/* Rich editorial multi-palette backgrounds (ZERO dull flat dark-gray!) */
.bg-red    {{ background:radial-gradient(circle at 50% 40%, #FB7185 0%, #E11D48 52%, #881337 100%); }}
.bg-teal   {{ background:radial-gradient(circle at 50% 38%, #2DD4BF 0%, #0D9488 52%, #134E4A 100%); }}
.bg-blue   {{ background:radial-gradient(circle at 50% 38%, #60A5FA 0%, #2563EB 52%, #1E3A8A 100%); }}
.bg-hazard {{ background:radial-gradient(circle at 50% 36%, #E11D48 0%, #7F1D1D 44%, #2B0714 100%); }}
.bg-purple {{ background:radial-gradient(circle at 50% 40%, #A855F7 0%, #7E22CE 52%, #3B0764 100%); }}
.bg-orange {{ background:radial-gradient(circle at 50% 40%, #FB923C 0%, #EA580C 52%, #7C2D12 100%); }}
.bg-indigo {{ background:radial-gradient(circle at 50% 40%, #818CF8 0%, #4F46E5 52%, #1E1B4B 100%); }}
.bg-amber  {{ background:radial-gradient(circle at 50% 40%, #FBBF24 0%, #D97706 54%, #78350F 100%); }}
.bg-green  {{ background:radial-gradient(circle at 50% 40%, #22C55E 0%, #10964F 54%, #064E29 100%); }}

/* Background textures & graphic motion accents */
.tex-rays {{ position:absolute; inset:-420px; width:1920px; height:2760px; pointer-events:none; opacity:0.20; }}
.tex-ripples {{ position:absolute; inset:0; pointer-events:none; }}
.rc {{ position:absolute; left:50%; top:44%; transform:translate(-50%,-50%); border-radius:50%; border:7px solid rgba(255,255,255,0.16); }}
.tex-bands {{ position:absolute; inset:-220px; pointer-events:none; opacity:0.13; background:repeating-linear-gradient(-28deg, #FFFFFF 0px, #FFFFFF 46px, transparent 46px, transparent 118px); }}
.tex-halftone {{ position:absolute; inset:0; pointer-events:none; opacity:0.18; background-image:radial-gradient(#FFFFFF 3.4px, transparent 3.8px); background-size:36px 36px; }}

/* Studio Hazard caution tape stripes for Scene 4 */
.hazard-tape {{
  position:absolute; left:-60px; right:-60px; height:36px;
  background:repeating-linear-gradient(-45deg, #FACC15 0px, #FACC15 26px, #111827 26px, #111827 52px);
  border-top:5px solid #111111; border-bottom:5px solid #111111;
  box-shadow:0 8px 20px rgba(0,0,0,0.45);
}}
.glow-orb {{
  position:absolute; border-radius:50%; pointer-events:none; filter:blur(2px);
  background:radial-gradient(circle, rgba(250,204,21,0.32) 0%, rgba(250,204,21,0) 70%);
}}

/* Chrome */
.progress-track {{ position:absolute; top:0; left:0; right:0; height:12px; background:rgba(0,0,0,0.28); z-index:90; }}
#progress-fill {{ height:100%; width:0%; background:#FACC15; }}
.top-pills {{ position:absolute; top:56px; left:48px; right:48px; display:flex; justify-content:space-between; align-items:center; z-index:85; }}
.pill-dark {{ background:#111827; color:#FFFFFF; font-size:30px; font-weight:800; padding:12px 30px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 rgba(0,0,0,0.38); }}
.pill-ep {{ background:#FACC15; color:#111111; font-size:30px; font-weight:900; padding:12px 30px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 rgba(0,0,0,0.38); }}

.bottom-bar {{ position:absolute; bottom:246px; left:-40px; right:-40px; height:12px; background:#FACC15; border-top:3.5px solid #111111; border-bottom:3.5px solid #111111; transform:rotate(-1.2deg); z-index:80; opacity:0.92; }}
.brand-pill {{ position:absolute; top:60px; left:50%; transform:translateX(-50%); z-index:86; background:#111827; color:#FFFFFF; font-family:'Andika',sans-serif; font-weight:700; font-size:26px; padding:9px 24px; border-radius:999px; border:3.5px solid #111111; box-shadow:0 5px 0 rgba(0,0,0,0.34); direction:ltr; unicode-bidi:isolate; }}

/* Subtitles (Instagram Reels Safe Zone: above bottom 285px UI overlay) */
#sub-wrap {{ position:absolute; bottom:285px; left:56px; right:56px; z-index:88; display:flex; justify-content:center; pointer-events:none; }}
.sub-item {{ position:absolute; bottom:0; background:rgba(15,23,42,0.93); color:#FFFFFF; font-size:32px; font-weight:800; line-height:1.42; text-align:center; padding:13px 28px; border-radius:20px; border:3.5px solid rgba(255,255,255,0.22); box-shadow:0 10px 26px rgba(0,0,0,0.42); max-width:960px; opacity:0; }}
.sub-en-only {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; font-size:36px; color:#FACC15; display:inline-block; }}
.en-inline {{ direction:ltr; unicode-bidi:isolate; display:inline-block; font-family:'Andika',sans-serif; font-weight:700; color:#FACC15; margin:0 4px; }}
.sub-hi {{ color:#FACC15; }}

/* Typography & Comic Editorial Cards */
.kicker {{ position:absolute; top:160px; left:50%; transform:translateX(-50%); background:#FACC15; color:#111111; font-size:30px; font-weight:900; padding:10px 32px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 #111111; white-space:nowrap; }}
.headline {{ position:absolute; top:238px; left:48px; right:48px; text-align:center; color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:66px; line-height:1.15; letter-spacing:0.3px; text-shadow:0 6px 0 #111111, 0 12px 24px rgba(0,0,0,0.38); }}
.card {{ background:#FFFFFF; border:6px solid #111111; border-radius:30px; box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.32); }}
.cream-box {{ background:#FEF9C3; border:5px solid #111111; border-radius:24px; box-shadow:0 8px 0 #111111; color:#111827; font-weight:900; text-align:center; }}

/* Strict LTR English rows & Alive Kinetic Word Tokens */
.ltr-row {{ direction:ltr; unicode-bidi:isolate; display:flex; align-items:center; justify-content:center; gap:14px; flex-wrap:nowrap; }}
.en-txt {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; display:inline-block; }}

.wblock {{
  direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700;
  display:inline-flex; align-items:center; justify-content:center;
  padding:10px 24px; border-radius:20px; border:5px solid #111111;
  box-shadow:0 8px 0 #111111; white-space:nowrap;
  transform-origin:center bottom;
}}
.wb-subj {{ background:#111827; color:#FFFFFF; }}
.wb-be   {{ background:#38BDF8; color:#0F172A; }}
.wb-not  {{ background:#7C3AED; color:#FFFFFF; }}
.wb-neg  {{ background:#7C3AED; color:#FFFFFF; }}
.wb-ing  {{ background:#FACC15; color:#111111; }}
.wb-obj  {{ background:#F1F5F9; color:#0F172A; }}
.wb-bad  {{ background:#EF4444; color:#FFFFFF; }}
.wb-ok   {{ background:#16A34A; color:#FFFFFF; }}

.ing-hi {{
  background:#FFFFFF; color:#111111; border:3.5px solid #111111;
  border-radius:12px; padding:0 10px; margin-left:4px;
}}

/* Floating shadow ellipse under flying tokens (Lesson 1 kinetic feel!) */
.air-shadow {{
  position:absolute; border-radius:50%; background:rgba(15,23,42,0.28);
  filter:blur(4px); pointer-events:none;
}}

/* Shockwave impact ring */
.shock-ring {{
  position:absolute; border-radius:999px; border:7px solid #7C3AED;
  pointer-events:none; opacity:0;
}}

/* Stickers & Custom Frames */
.sticker {{ position:absolute; object-fit:contain; filter:drop-shadow(0 16px 20px rgba(0,0,0,0.34)); pointer-events:none; }}

.polaroid {{
  position:absolute; background:#FFFFFF; border:6px solid #111111; border-radius:26px;
  padding:22px 22px 74px 22px; box-shadow:0 14px 0 #111111, 0 26px 40px rgba(0,0,0,0.36);
}}
.no-stamp {{
  position:absolute; display:flex; align-items:center; justify-content:center;
  border:12px solid #DC2626; border-radius:50%; color:#DC2626;
  background:rgba(255,255,255,0.88); font-family:'Andika',sans-serif; font-weight:900;
  box-shadow:0 10px 24px rgba(0,0,0,0.35); pointer-events:none;
}}
.contrast-ribbon {{
  position:absolute; padding:12px 30px; border-radius:999px; border:5px solid #111111;
  font-size:32px; font-weight:900; box-shadow:0 8px 0 #111111; white-space:nowrap;
}}

/* Quiz */
.quiz-opt {{
  position:absolute; left:60px; right:60px; background:#FFFFFF; border:6px solid #111111;
  border-radius:26px; padding:26px 32px; box-shadow:0 10px 0 #111111;
  display:flex; align-items:center; justify-content:space-between; opacity:0;
}}
.q-num {{ width:64px; height:64px; border-radius:50%; background:#111827; color:#FFFFFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; flex-shrink:0; }}
.q-mark {{ width:54px; height:54px; border-radius:50%; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0; flex-shrink:0; border:4px solid #111111; }}
#q-timer-wrap {{
  position:absolute; top:972px; left:140px; right:140px; height:30px; border-radius:999px;
  background:rgba(0,0,0,0.38); border:4px solid #111111; overflow:hidden; opacity:0;
}}
#q-timer-bar {{ width:100%; height:100%; background:#FACC15; transform-origin:left center; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
  <div id="camera-rig">

    <!-- ==================== SCENE 1: HOOK (CRIMSON + RIPPLES) ==================== -->
    <div id="s1" class="scene bg-red" style="opacity:1;">
      <div class="tex-ripples">
        <div class="rc" id="s1-r1" style="width:420px;height:420px;"></div>
        <div class="rc" id="s1-r2" style="width:760px;height:760px;"></div>
        <div class="rc" id="s1-r3" style="width:1120px;height:1120px;"></div>
      </div>

      <div id="s1-k" class="kicker">منفی کردنِ حالِ استمراری</div>
      <div id="s1-hl" class="headline">چطوری بگی «الان انجام نمی‌ده»؟</div>

      <img id="s1-boy" class="sticker" src="assets/img/sleeping_boy.png" style="top:395px; left:46px; width:430px; height:430px;" />
      <div id="s1-b1" class="card" style="position:absolute; top:435px; right:46px; width:535px; padding:22px 24px; text-align:center;">
        <div style="font-size:36px; font-weight:900; color:#111827;">«علی الان در حالِ درس خوندن <span style="color:#E11D48;">نیست</span>»</div>
        <div style="font-size:25px; font-weight:800; color:#7C3AED; margin-top:6px;">به‌جاش الان خوابیده</div>
      </div>

      <img id="s1-tv" class="sticker" src="assets/img/music_off_tv.png" style="top:765px; right:38px; width:430px; height:430px; opacity:0;" />
      <div id="s1-b2" class="card" style="position:absolute; top:840px; left:46px; width:535px; padding:22px 24px; text-align:center; opacity:0;">
        <div style="font-size:35px; font-weight:900; color:#111827;">«من الان در حالِ تلویزیون دیدن <span style="color:#E11D48;">نیستم</span>»</div>
      </div>

      <div id="s1-q" style="position:absolute; top:688px; left:492px; width:104px; height:104px; border-radius:50%; background:#FACC15; border:6px solid #111111; box-shadow:0 8px 0 #111111; display:flex; align-items:center; justify-content:center; font-size:60px; font-weight:900; color:#111111; opacity:0;">؟</div>

      <!-- Clean 1-Word Teaser (NO misleading pseudo-formula, accurate placement cue!) -->
      <div id="s1-formula" class="card" style="position:absolute; top:1220px; left:58px; right:58px; padding:28px 26px; text-align:center; opacity:0;">
        <div style="font-size:30px; font-weight:900; color:#111827; margin-bottom:16px;">فقط یک کلمه به جمله‌ی مثبت اضافه می‌شه:</div>
        <div style="display:flex; justify-content:center; margin-bottom:18px;">
          <span id="s1-not-chip" class="wblock wb-not" style="font-size:52px; padding:10px 38px; opacity:0;">not</span>
        </div>
        <div id="s1-f-pos" style="display:inline-flex; align-items:center; justify-content:center; gap:10px; background:#EFF6FF; color:#1E3A8A; border:3.5px solid #3B82F6; border-radius:16px; padding:10px 24px; font-size:27px; font-weight:900; opacity:0;">
          <span>جاش: دقیقاً بعد از فعلِ</span>
          <span class="en-txt" style="color:#0284C7;">to be</span>
          <span>&#x200F;(<span class="en-txt" style="color:#0284C7;">am / is / are</span>&#x200F;)</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 2: GOLDEN RULE — ALIVE KINETIC DROP (TEAL + SPEED BANDS) ==================== -->
    <div id="s2" class="scene bg-teal">
      <div class="tex-bands" id="s2-bands"></div>

      <div class="kicker">یادآوری درس ۱ • دقیقاً مثلِ منفی کردنِ to be</div>
      <div class="headline">قانونِ اصلیِ منفی کردن</div>

      <!-- Fast to-be reminder pills for weaker students -->
      <div id="s2-rem" class="cream-box" style="position:absolute; top:342px; left:64px; right:64px; padding:14px 24px; display:flex; align-items:center; justify-content:center; gap:16px; font-size:30px;">
        <span>فعل‌های <span class="en-txt" style="color:#0D9488;">to be</span>:</span>
        <span class="ltr-row" style="gap:12px;">
          <span class="wblock wb-be" style="font-size:30px; padding:4px 16px; border-width:3.5px; box-shadow:0 4px 0 #111;">am</span>
          <span class="wblock wb-be" style="font-size:30px; padding:4px 16px; border-width:3.5px; box-shadow:0 4px 0 #111;">is</span>
          <span class="wblock wb-be" style="font-size:30px; padding:4px 16px; border-width:3.5px; box-shadow:0 4px 0 #111;">are</span>
        </span>
      </div>

      <!-- HERO KINETIC TRANSFORMATION STAGE -->
      <div id="s2-stage" class="card" style="position:absolute; top:458px; left:46px; right:46px; height:435px; overflow:visible;">
        <div id="s2-pos-tag" style="position:absolute; top:22px; left:50%; transform:translateX(-50%); background:#ECFDF5; color:#047857; border:3.5px solid #047857; padding:6px 26px; border-radius:999px; font-size:27px; font-weight:900;">یادآوری • جمله‌ی مثبت ✓</div>
        <div id="s2-neg-tag" style="position:absolute; top:22px; left:50%; transform:translateX(-50%); background:#7C3AED; color:#FFFFFF; border:3.5px solid #111111; padding:6px 28px; border-radius:999px; font-size:27px; font-weight:900; opacity:0;">جمله‌ی منفی ✕</div>

        <!-- Floating shadow underneath falling "not" -->
        <div id="s2-not-shadow" class="air-shadow" style="top:292px; left:402px; width:150px; height:24px; opacity:0;"></div>
        <!-- Impact shockwave ring -->
        <div id="s2-shock" class="shock-ring" style="top:184px; left:380px; width:196px; height:112px;"></div>
        <!-- Golden pulse ring around ing -->
        <div id="s2-ing-ring" class="shock-ring" style="top:192px; left:748px; width:126px; height:98px; border-color:#FACC15;"></div>

        <!-- Absolutely positioned hero tokens (animated via pure GPU x/y/scaleX/scaleY/rotation!) -->
        <div id="s2-t-ali" class="wblock wb-subj" style="position:absolute; top:195px; left:156px; font-size:58px; padding:10px 30px; opacity:0;">Ali</div>
        <div id="s2-t-is" class="wblock wb-be" style="position:absolute; top:195px; left:336px; font-size:58px; padding:10px 28px; opacity:0;">is</div>
        <div id="s2-t-not" class="wblock wb-not" style="position:absolute; top:195px; left:404px; font-size:58px; padding:10px 28px; opacity:0; z-index:5;">not</div>
        <div id="s2-t-study" class="wblock wb-ing" style="position:absolute; top:195px; left:482px; font-size:56px; padding:10px 24px; opacity:0;">study<span id="s2-ing-pill" class="ing-hi" style="display:inline-block;">ing</span>.</div>

        <div id="s2-arrow-not" style="position:absolute; top:112px; left:456px; font-size:52px; color:#7C3AED; font-weight:900; opacity:0;">↓</div>

        <div id="s2-cap-pos" style="position:absolute; bottom:26px; left:0; right:0; text-align:center; font-size:30px; font-weight:900; color:#047857;">علی الان در حالِ درس خوندنه</div>
        <div id="s2-cap-neg" style="position:absolute; bottom:26px; left:0; right:0; text-align:center; font-size:30px; font-weight:900; color:#7C3AED; opacity:0;">علی الان در حالِ درس خوندن نیست</div>
      </div>

      <!-- Bottom Visual Story & Rule Lock (ZERO dead space!) -->
      <div id="s2-bottom" style="position:absolute; top:930px; left:46px; right:46px; height:520px;">
        <div id="s2-l1-recall" class="card" style="position:absolute; top:16px; left:0; right:0; padding:24px 28px; text-align:center; background:#F0FDFA; opacity:0; overflow:visible;">
          <div style="display:inline-block; background:#0D9488; color:#FFFFFF; padding:6px 24px; border-radius:999px; font-size:26px; font-weight:900; margin-bottom:12px;">یادآوری سریع از درس ۱</div>
          <div style="position:relative; height:96px; direction:ltr;">
            <div id="s2-l1-he" class="wblock wb-subj" style="position:absolute; top:10px; left:278px; font-size:42px; padding:6px 22px; border-width:4px; box-shadow:0 5px 0 #111;">He</div>
            <div id="s2-l1-is" class="wblock wb-be" style="position:absolute; top:10px; left:388px; font-size:42px; padding:6px 22px; border-width:4px; box-shadow:0 5px 0 #111;">is</div>
            <div id="s2-l1-not" class="wblock wb-not" style="position:absolute; top:10px; left:426px; font-size:42px; padding:6px 22px; border-width:4px; box-shadow:0 5px 0 #111; opacity:0; z-index:5;">not</div>
            <div id="s2-l1-happy" class="wblock wb-obj" style="position:absolute; top:10px; left:480px; font-size:42px; padding:6px 24px; border-width:4px; box-shadow:0 5px 0 #111;">happy.</div>
          </div>
          <div id="s2-l1-sub" style="font-size:26px; font-weight:800; color:#475569; margin-top:8px; opacity:0;">در حالِ استمراری هم دقیقاً همین قانون اجرا می‌شه</div>
        </div>
        <div id="s2-ing-keep" class="cream-box" style="position:absolute; top:0; left:0; right:0; padding:22px 26px; font-size:33px; line-height:1.45; opacity:0;">
          <div style="display:flex; align-items:center; justify-content:center; gap:14px; margin-bottom:6px;">
            <span style="background:#111827; color:#FACC15; padding:4px 18px; border-radius:999px; font-size:25px;">نکته‌ی مهم</span>
            <span class="wblock wb-ing" style="font-size:30px; padding:4px 16px; border-width:3.5px; box-shadow:0 4px 0 #111;">study<span class="ing-hi" style="border-width:2.5px;">ing</span> ✓</span>
          </div>
          <span class="en-txt" style="color:#B45309;">ing</span> آخرِ فعل سرِ جاش می‌مونه و حذف نمی‌شه
        </div>

        <div id="s2-meaning" class="card" style="position:absolute; top:208px; left:0; right:0; padding:18px 24px; display:flex; align-items:center; justify-content:space-between; gap:18px; opacity:0;">
          <div style="flex:1; text-align:right;">
            <div class="en-txt" style="font-size:40px; color:#0F172A; margin-bottom:8px;">Ali <span style="color:#7C3AED;">is not</span> studying.</div>
            <div style="font-size:31px; font-weight:900; color:#0D9488;">علی الان در حالِ درس خوندن نیست</div>
            <div style="font-size:24px; font-weight:700; color:#64748B; margin-top:4px;">(به‌جاش الان خوابیده)</div>
          </div>
          <img src="assets/img/sleeping_boy.png" style="width:210px; height:210px; object-fit:contain; flex-shrink:0;" />
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 3: ALIVE LETTER-BY-LETTER CONTRACTIONS (ROYAL BLUE + HALFTONE) ==================== -->
    <div id="s3" class="scene bg-blue">
      <div class="tex-halftone"></div>
      <div class="glow-orb" style="top:260px; left:50%; transform:translateX(-50%); width:760px; height:760px;"></div>

      <div class="kicker">شکلِ کوتاه‌شده • تو کتاب و مکالمه</div>
      <div class="headline">چسبوندنِ to be و not</div>

      <!-- SCENE 3 INTRO HERO (38.35..42.45s — ZERO empty opening!) -->
      <div id="s3-intro" class="card" style="position:absolute; top:560px; left:60px; right:60px; padding:42px 30px; text-align:center; opacity:0;">
        <div style="font-size:32px; font-weight:900; color:#2563EB; margin-bottom:26px;">توی کتاب و مکالمه به هم می‌چسبن</div>
        <div class="ltr-row" style="gap:28px;">
          <span id="s3-in-be" class="wblock wb-be" style="font-size:56px; padding:12px 34px;">to be</span>
          <span id="s3-in-plus" style="width:64px; height:64px; border-radius:50%; background:#FACC15; border:4.5px solid #111111; box-shadow:0 5px 0 #111111; display:inline-flex; align-items:center; justify-content:center; flex-shrink:0;">
            <svg width="32" height="32" viewBox="0 0 32 32" fill="none"><path d="M16 5V27M5 16H27" stroke="#111111" stroke-width="5.5" stroke-linecap="round"/></svg>
          </span>
          <span id="s3-in-not" class="wblock wb-not" style="font-size:56px; padding:12px 34px;">not</span>
        </div>
        <div style="font-size:28px; font-weight:800; color:#475569; margin-top:24px;">کوتاه‌تر و روان‌تر</div>
      </div>

      <!-- CARD 1: is + not -> isn't (TRUE CENTERED LESSON-1 WORD FUSION, ZERO MISPLACED 'o'!) -->
      <div id="s3-c1" class="card" style="position:absolute; top:360px; left:48px; right:48px; height:270px; opacity:0; overflow:visible;">
        <div style="position:absolute; top:16px; right:26px; font-size:26px; font-weight:900; color:#2563EB;">برای یک نفر (<span class="en-inline" style="color:#2563EB;">He / She / It</span>&#x200F;)</div>

        <!-- Centered single-stage fusion (tokens start centered, collide, real 'o' launches straight out, golden ' snaps in, morphs to isn't!) -->
        <div style="position:absolute; top:84px; left:0; right:0; height:148px; direction:ltr;">
          <div id="s3-1-is" class="wblock wb-be" style="position:absolute; top:20px; left:248px; font-size:62px; padding:10px 34px; opacity:0;">is</div>
          <div id="s3-1-plus" style="position:absolute; top:34px; left:414px; font-size:56px; font-weight:900; color:#111827; opacity:0;">+</div>
          <div id="s3-1-not" class="wblock wb-not" style="position:absolute; top:20px; left:486px; font-size:62px; padding:10px 30px; opacity:0; overflow:visible;">
            <span>n</span><span style="position:relative; display:inline-block; width:38px; text-align:center;"><span id="s3-1-o" style="display:inline-block; color:#FACC15;">o</span><span id="s3-1-apos" style="position:absolute; left:8px; top:-8px; color:#FACC15; opacity:0;">'</span></span><span id="s3-1-t" style="display:inline-block;">t</span>
          </div>
          <!-- Final unified fused pill right in the exact center -->
          <div id="s3-1-res" class="wblock wb-neg" style="position:absolute; top:14px; left:364px; font-size:70px; padding:12px 46px; opacity:0; z-index:6;">isn<span style="color:#FACC15;">'</span>t</div>
        </div>
      </div>

      <!-- CARD 2: are + not -> aren't (TRUE CENTERED LESSON-1 WORD FUSION!) -->
      <div id="s3-c2" class="card" style="position:absolute; top:662px; left:48px; right:48px; height:270px; opacity:0; overflow:visible;">
        <div style="position:absolute; top:16px; right:26px; font-size:26px; font-weight:900; color:#2563EB;">برای چند نفر (<span class="en-inline" style="color:#2563EB;">We / They / You</span>&#x200F;)</div>

        <div style="position:absolute; top:84px; left:0; right:0; height:148px; direction:ltr;">
          <div id="s3-2-are" class="wblock wb-be" style="position:absolute; top:20px; left:210px; font-size:60px; padding:10px 30px; opacity:0;">are</div>
          <div id="s3-2-plus" style="position:absolute; top:34px; left:406px; font-size:56px; font-weight:900; color:#111827; opacity:0;">+</div>
          <div id="s3-2-not" class="wblock wb-not" style="position:absolute; top:20px; left:478px; font-size:60px; padding:10px 28px; opacity:0; overflow:visible;">
            <span>n</span><span style="position:relative; display:inline-block; width:36px; text-align:center;"><span id="s3-2-o" style="display:inline-block; color:#FACC15;">o</span><span id="s3-2-apos" style="position:absolute; left:7px; top:-8px; color:#FACC15; opacity:0;">'</span></span><span id="s3-2-t" style="display:inline-block;">t</span>
          </div>
          <div id="s3-2-res" class="wblock wb-neg" style="position:absolute; top:14px; left:342px; font-size:68px; padding:12px 42px; opacity:0; z-index:6;">aren<span style="color:#FACC15;">'</span>t</div>
        </div>
      </div>

      <!-- CARD 3: EXCEPTION — am + not MAGNETIC REPULSION -> I'm not! -->
      <div id="s3-c3" class="cream-box" style="position:absolute; top:966px; left:48px; right:48px; height:495px; padding:24px; opacity:0; overflow:visible;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
          <span style="background:#DC2626; color:#FFFFFF; padding:6px 24px; border-radius:999px; font-size:27px; border:3.5px solid #111;">استثنای مهمِ امتحان</span>
          <span style="font-size:26px; color:#7F1D1D;">am و not به هم نمی‌چسبن</span>
        </div>

        <!-- Magnetic collision row -->
        <div style="position:relative; height:150px; direction:ltr; margin-top:8px;">
          <div id="s3-3-am" class="wblock wb-be" style="position:absolute; top:24px; left:92px; font-size:52px; padding:8px 26px; opacity:0;">am</div>
          <div id="s3-3-zap" style="position:absolute; top:26px; left:262px; width:56px; height:64px; opacity:0;"><svg width="56" height="64" viewBox="0 0 56 64" fill="none"><path d="M33 4L10 34H27L21 60L46 28H29L33 4Z" fill="#FACC15" stroke="#111111" stroke-width="4.5" stroke-linejoin="round"/></svg></div>
          <div id="s3-3-not" class="wblock wb-not" style="position:absolute; top:24px; left:336px; font-size:52px; padding:8px 26px; opacity:0;">not</div>
          <div id="s3-3-bad" class="wblock wb-bad" style="position:absolute; top:22px; left:548px; font-size:48px; padding:8px 26px; text-decoration:line-through; opacity:0;">amn't ✕</div>
        </div>

        <!-- Divider -->
        <div style="height:4px; background:rgba(17,24,39,0.16); border-radius:99px; margin:8px 20px 24px;"></div>

        <!-- Correct fusion row: TRUE Lesson-1 single-stage word fusion I + am (a launches out!) -> I'm + not ✓ -->
        <div id="s3-3-botrow" style="position:relative; height:150px; direction:ltr; opacity:0;">
          <div id="s3-3-i" class="wblock wb-subj" style="position:absolute; top:18px; left:210px; font-size:58px; padding:10px 36px; z-index:4;">I</div>
          <div id="s3-3-p2" style="position:absolute; top:34px; left:348px; font-size:52px; font-weight:900; color:#111;">+</div>
          <div id="s3-3-am2" class="wblock wb-be" style="position:absolute; top:18px; left:414px; font-size:58px; padding:10px 28px; z-index:5; overflow:visible;">
            <span style="position:relative; display:inline-block; width:36px; text-align:center;"><span id="s3-3-a" style="display:inline-block; color:#0F172A;">a</span><span id="s3-3-apos" style="position:absolute; left:8px; top:-8px; color:#FACC15; opacity:0;">'</span></span><span id="s3-3-m" style="display:inline-block;">m</span>
          </div>
          <div id="s3-3-im" class="wblock wb-be" style="position:absolute; top:14px; left:262px; font-size:64px; padding:10px 36px; background:#0284C7; color:#FFFFFF; opacity:0; z-index:6;">I<span style="color:#FACC15;">'</span>m</div>
          <div id="s3-3-not2" class="wblock wb-not" style="position:absolute; top:14px; left:458px; font-size:64px; padding:10px 34px; opacity:0; z-index:6;">not ✓</div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 4: LIVE SENTENCE REPAIR STAGE (STUDIO HAZARD CRIMSON-PLUM, ZERO DULL GRAY!) ==================== -->
    <div id="s4" class="scene bg-hazard">
      <svg class="tex-rays" id="rays-4" viewBox="-500 -500 1000 1000" style="opacity:0.16;"></svg>
      <div class="hazard-tape" style="top:138px; height:24px; transform:rotate(-0.6deg);"></div>

      <div class="kicker" style="top:186px; background:#FACC15; color:#111111; display:inline-flex; align-items:center; gap:10px;"><svg width="30" height="30" viewBox="0 0 32 32" fill="none"><path d="M16 4L29 27H3L16 4Z" fill="#DC2626" stroke="#111111" stroke-width="3" stroke-linejoin="round"/><path d="M16 12V19" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round"/><circle cx="16" cy="23.2" r="1.8" fill="#FFFFFF"/></svg><span>۳ تله‌ی معروفِ امتحان</span></div>
      <div class="headline" style="top:262px;">این سه تا غلط رو همین‌جا اصلاح کن</div>

      <!-- HERO LIVE REPAIR STAGE -->
      <div id="s4-stage" class="card" style="position:absolute; top:388px; left:44px; right:44px; height:510px; overflow:visible; background:#FFFBEB;">
        <!-- Stage Intro (60.35..63.90s — ZERO blank white box!) -->
        <div id="s4-intro" style="position:absolute; inset:0; display:flex; align-items:center; justify-content:space-between; padding:26px 34px; gap:20px; opacity:0;">
          <div style="flex:1; text-align:right;">
            <div style="display:inline-block; background:#DC2626; color:#FFF; padding:6px 22px; border-radius:999px; font-size:26px; font-weight:900; margin-bottom:14px;">حواست جمع باشه</div>
            <div style="font-size:44px; font-weight:900; color:#111827; line-height:1.3;">۳ اشتباهِ پرتکرارِ امتحانِ نهم</div>
            <div style="display:flex; gap:12px; margin-top:20px;">
              <span style="background:#FEE2E2; color:#DC2626; border:3px solid #DC2626; padding:6px 18px; border-radius:14px; font-size:26px; font-weight:900;">۱</span>
              <span style="background:#EDE9FE; color:#7C3AED; border:3px solid #7C3AED; padding:6px 18px; border-radius:14px; font-size:26px; font-weight:900;">۲</span>
              <span style="background:#FEF3C7; color:#D97706; border:3px solid #D97706; padding:6px 18px; border-radius:14px; font-size:26px; font-weight:900;">۳</span>
            </div>
          </div>
          <img src="assets/img/alert_girl.png" style="width:360px; height:360px; object-fit:contain; flex-shrink:0;" />
        </div>

        <!-- Stage 1: Reza doesn't playing -> Reza isn't playing -->
        <div id="s4-act1" style="position:absolute; inset:0; direction:ltr; opacity:0;">
          <div style="position:absolute; top:22px; left:50%; transform:translateX(-50%); direction:rtl; background:#DC2626; color:#FFFFFF; border:4px solid #111; padding:8px 32px; border-radius:999px; font-size:29px; font-weight:900; box-shadow:0 6px 0 #111; white-space:nowrap;">تله‌ی ۱ • <span class="en-inline" style="color:#FACC15;">don't / doesn't</span> ممنوع</div>
          <div id="s4-a1-reza" class="wblock wb-subj" style="position:absolute; top:176px; left:56px; font-size:54px; padding:10px 26px; opacity:0;">Reza</div>
          <div id="s4-bad1" class="wblock wb-bad" style="position:absolute; top:176px; left:274px; font-size:54px; padding:10px 24px; z-index:4; opacity:0;">doesn't</div>
          <div id="s4-x1" class="no-stamp" style="top:148px; left:330px; width:136px; height:136px; font-size:84px; opacity:0; z-index:8;">✕</div>
          <div id="s4-fix1" class="wblock wb-neg" style="position:absolute; top:176px; left:322px; font-size:56px; padding:10px 28px; opacity:0; z-index:5;">isn't</div>
          <div id="s4-a1-play" class="wblock wb-ing" style="position:absolute; top:176px; left:562px; font-size:54px; padding:10px 24px; opacity:0;">play<span class="ing-hi">ing</span>.</div>
          <div style="position:absolute; bottom:32px; left:28px; right:28px; text-align:center; direction:rtl; font-size:31px; font-weight:900; color:#991B1B;">با <span class="en-txt" style="color:#0284C7;">to be</span> دیگه نیازی به <span class="en-txt" style="color:#DC2626;">doesn't</span> نیست</div>
        </div>

        <!-- Stage 2: Reza not playing -> Reza is not playing -->
        <div id="s4-act2" style="position:absolute; inset:0; direction:ltr; opacity:0;">
          <div style="position:absolute; top:22px; left:50%; transform:translateX(-50%); direction:rtl; background:#7C3AED; color:#FFFFFF; border:4px solid #111; padding:8px 32px; border-radius:999px; font-size:29px; font-weight:900; box-shadow:0 6px 0 #111; white-space:nowrap;">تله‌ی ۲ • حذفِ فعلِ <span class="en-inline" style="color:#FACC15;">to be</span></div>
          <div id="s4-a2-reza" class="wblock wb-subj" style="position:absolute; top:176px; left:64px; font-size:54px; padding:10px 26px; opacity:0;">Reza</div>
          <div id="s4-fix2-is" class="wblock wb-be" style="position:absolute; top:176px; left:278px; font-size:56px; padding:10px 26px; opacity:0; z-index:5;">is</div>
          <div id="s4-bad2-not" class="wblock wb-not" style="position:absolute; top:176px; left:352px; font-size:56px; padding:10px 28px; z-index:4; opacity:0;">not</div>
          <div id="s4-t2-play" class="wblock wb-ing" style="position:absolute; top:176px; left:548px; font-size:54px; padding:10px 24px; opacity:0;">play<span class="ing-hi">ing</span>.</div>
          <div style="position:absolute; bottom:32px; left:28px; right:28px; text-align:center; direction:rtl; font-size:31px; font-weight:900; color:#7C3AED;"><span class="en-txt">not</span> تنها نمی‌آد؛ حتماً <span class="en-txt" style="color:#0284C7;">is</span> می‌خواد</div>
        </div>

        <!-- Stage 3: Reza isn't play -> Reza isn't playing -->
        <div id="s4-act3" style="position:absolute; inset:0; direction:ltr; opacity:0;">
          <div style="position:absolute; top:22px; left:50%; transform:translateX(-50%); direction:rtl; background:#D97706; color:#FFFFFF; border:4px solid #111; padding:8px 32px; border-radius:999px; font-size:29px; font-weight:900; box-shadow:0 6px 0 #111; white-space:nowrap;">تله‌ی ۳ • حذفِ <span class="en-inline" style="color:#111111;">ing</span> آخرِ فعل</div>
          <div id="s4-a3-reza" class="wblock wb-subj" style="position:absolute; top:176px; left:72px; font-size:54px; padding:10px 26px; opacity:0;">Reza</div>
          <div id="s4-a3-isnt" class="wblock wb-neg" style="position:absolute; top:176px; left:294px; font-size:56px; padding:10px 28px; opacity:0;">isn't</div>
          <div id="s4-bad3-play" class="wblock wb-bad" style="position:absolute; top:176px; left:518px; font-size:56px; padding:10px 28px; opacity:0;">play</div>
          <div id="s4-fix3-ing" class="wblock wb-ing" style="position:absolute; top:176px; left:684px; font-size:54px; padding:10px 24px; opacity:0; z-index:6;">+ing.</div>
          <div id="s4-fix3-full" class="wblock wb-ing" style="position:absolute; top:176px; left:518px; font-size:54px; padding:10px 26px; opacity:0; z-index:7;">play<span class="ing-hi">ing</span>.</div>
          <div style="position:absolute; bottom:32px; left:28px; right:28px; text-align:center; direction:rtl; font-size:31px; font-weight:900; color:#B45309;">توی منفی هم <span class="en-txt" style="color:#111;">ing</span> سرِ جاش می‌مونه</div>
        </div>

        <!-- Final Green Victory State -->
        <div id="s4-win" style="position:absolute; inset:0; background:#DCFCE7; border-radius:24px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:28px; opacity:0;">
          <div style="background:#16A34A; color:#FFFFFF; padding:8px 34px; border-radius:999px; border:4px solid #111; font-size:32px; font-weight:900; box-shadow:0 6px 0 #111;">✓ جمله‌ی درستِ امتحانی</div>
          <div class="ltr-row" style="gap:16px;">
            <span class="wblock wb-subj" style="font-size:58px; padding:12px 30px;">Reza</span>
            <span id="s4-win-neg" class="wblock wb-neg" style="font-size:58px; padding:12px 30px;">isn't</span>
            <span id="s4-win-ing" class="wblock wb-ing" style="font-size:58px; padding:12px 26px;">play<span class="ing-hi">ing</span>.</span>
          </div>
          <div style="font-size:31px; font-weight:900; color:#166534;">هم <span class="en-txt">isn't</span> داریم، هم <span class="en-txt">ing</span></div>
        </div>
      </div>

      <!-- Bottom 3-Rule Repair Checklist (ZERO dead space!) -->
      <div style="position:absolute; top:944px; left:48px; right:48px; display:flex; flex-direction:column; gap:20px;">
        <div id="s4-chk1" class="card" style="padding:20px 28px; display:flex; align-items:center; gap:18px; background:rgba(255,255,255,0.95); opacity:0;">
          <span style="width:54px; height:54px; border-radius:50%; background:#DC2626; color:#FFF; font-size:30px; font-weight:900; display:flex; align-items:center; justify-content:center; border:3.5px solid #111; flex-shrink:0;">۱</span>
          <div style="font-size:30px; font-weight:900; color:#111827;">بدونِ <span class="en-txt" style="color:#DC2626;">don't / doesn't</span> (چون <span class="en-txt" style="color:#0284C7;">to be</span> داریم)</div>
        </div>
        <div id="s4-chk2" class="card" style="padding:20px 28px; display:flex; align-items:center; gap:18px; background:rgba(255,255,255,0.95); opacity:0;">
          <span style="width:54px; height:54px; border-radius:50%; background:#7C3AED; color:#FFF; font-size:30px; font-weight:900; display:flex; align-items:center; justify-content:center; border:3.5px solid #111; flex-shrink:0;">۲</span>
          <div style="font-size:30px; font-weight:900; color:#111827;"><span class="en-txt" style="color:#7C3AED;">not</span> بدونِ <span class="en-txt" style="color:#0284C7;">am / is / are</span> تنها نمی‌آد</div>
        </div>
        <div id="s4-chk3" class="card" style="padding:20px 28px; display:flex; align-items:center; gap:18px; background:rgba(255,255,255,0.95); opacity:0;">
          <span style="width:54px; height:54px; border-radius:50%; background:#D97706; color:#FFF; font-size:30px; font-weight:900; display:flex; align-items:center; justify-content:center; border:3.5px solid #111; flex-shrink:0;">۳</span>
          <div style="font-size:30px; font-weight:900; color:#111827;"><span class="en-txt" style="color:#B45309;">ing</span> آخرِ فعل حذف نمی‌شه</div>
        </div>
      </div>

      
    </div>

    <!-- ==================== SCENE 5A: EXAMPLE 1 — POLAROID + RED NO STAMP (PURPLE + RAYS) ==================== -->
    <div id="s5a" class="scene bg-purple">
      <svg class="tex-rays" id="rays-5a" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">مثال ۱ • ضمیر I</div>
      <div class="headline" style="font-size:58px;">من الان در حالِ تلویزیون دیدن نیستم</div>

      <!-- Tilted Polaroid frame with turned-off TV + headphones boy (100% consistent!) -->
      <div id="s5a-frame" class="polaroid" style="top:372px; left:230px; width:620px; height:560px; transform:rotate(-3.2deg);">
        <img src="assets/img/music_off_tv.png" style="width:100%; height:445px; object-fit:contain;" />
        <div style="text-align:center; font-size:29px; font-weight:900; color:#7C3AED; margin-top:8px;">تلویزیون خاموشه؛ داره موزیک گوش می‌ده</div>
      </div>

      <!-- Kinetic Token Stage -->
      <div id="s5a-card" class="card" style="position:absolute; top:990px; left:44px; right:44px; padding:28px 18px; opacity:0;">
        <div class="ltr-row" style="gap:12px;">
          <span id="s5a-t1" class="wblock wb-subj" style="font-size:48px; padding:8px 20px; background:#0284C7; opacity:0;">I'm</span>
          <span id="s5a-t2" class="wblock wb-not" style="font-size:48px; padding:8px 22px; opacity:0;">not</span>
          <span id="s5a-t3" class="wblock wb-ing" style="font-size:46px; padding:8px 18px; opacity:0;">watch<span class="ing-hi">ing</span></span>
          <span id="s5a-t4" class="wblock wb-obj" style="font-size:46px; padding:8px 18px; opacity:0;">TV.</span>
        </div>
      </div>
      <div id="s5a-tr" class="cream-box" style="position:absolute; top:1194px; left:88px; right:88px; padding:18px 24px; font-size:35px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">I + am + not</span>
          <span>➔</span>
          <span class="en-txt" style="color:#7C3AED;">I'm not</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">watching</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5B: EXAMPLE 2 — COMIC SPLIT SHOWCASE (ORANGE + RIPPLES) ==================== -->
    <div id="s5b" class="scene bg-orange">
      <div class="tex-ripples">
        <div class="rc" style="width:450px;height:450px;"></div>
        <div class="rc" style="width:780px;height:780px;"></div>
        <div class="rc" style="width:1100px;height:1100px;"></div>
      </div>
      <div class="kicker">مثال ۲ • یک نفر (مفرد)</div>
      <div class="headline" style="font-size:60px;">علی الان در حالِ درس خوندن نیست</div>

      <!-- Varied Split Comic Showcase -->
      <img id="s5b-img" class="sticker" src="assets/img/sleeping_boy.png" style="top:388px; left:52px; width:520px; height:520px;" />
      <div id="s5b-bubble" class="card" style="position:absolute; top:456px; right:48px; width:450px; padding:26px 24px; text-align:center; transform:rotate(2.4deg);">
        <div style="background:#FACC15; color:#111; display:inline-block; padding:6px 22px; border-radius:999px; border:3.5px solid #111; font-size:27px; font-weight:900; margin-bottom:12px;">به‌جاش چیکار می‌کنه؟</div>
        <div style="font-size:40px; font-weight:900; color:#EA580C;">الان خوابیده</div>
        <div style="font-size:26px; font-weight:800; color:#475569; margin-top:10px;">علی = یه نفر (<span class="en-txt">He</span>&#x200F;)</div>
      </div>

      <div id="s5b-card" class="card" style="position:absolute; top:980px; left:48px; right:48px; padding:28px 20px; opacity:0;">
        <div class="ltr-row" style="gap:16px;">
          <span id="s5b-t1" class="wblock wb-subj" style="font-size:54px; padding:8px 26px; opacity:0;">Ali</span>
          <span id="s5b-t2" class="wblock wb-neg" style="font-size:54px; padding:8px 26px; opacity:0;">isn't</span>
          <span id="s5b-t3" class="wblock wb-ing" style="font-size:52px; padding:8px 22px; opacity:0;">study<span class="ing-hi">ing</span>.</span>
        </div>
      </div>
      <div id="s5b-tr" class="cream-box" style="position:absolute; top:1184px; left:88px; right:88px; padding:18px 24px; font-size:35px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">Ali (He)</span>
          <span>➔</span>
          <span class="en-txt" style="color:#7C3AED;">is + not = isn't</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">studying</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5C: EXAMPLE 3 — SPOTLIGHT RING + RIBBON (INDIGO + BANDS) ==================== -->
    <div id="s5c" class="scene bg-indigo">
      <div class="tex-bands"></div>
      <div class="kicker">مثال ۳ • چند نفر (جمع)</div>
      <div class="headline" style="font-size:56px;">اونا الان در حالِ فوتبال بازی کردن نیستن</div>

      <!-- Circular Spotlight Ring Showcase -->
      <div id="s5c-hero" style="position:absolute; inset:0; pointer-events:none;">
      <div style="position:absolute; top:382px; left:50%; transform:translateX(-50%); width:530px; height:530px; border-radius:50%; background:radial-gradient(circle, rgba(250,204,21,0.34) 0%, rgba(250,204,21,0.08) 70%); border:8px solid #FACC15; box-shadow:0 12px 0 #111111;"></div>
      <img id="s5c-img" class="sticker" src="assets/img/eating_pizza.png" style="top:372px; left:250px; width:580px; height:560px;" />
      <div id="s5c-rib" class="contrast-ribbon" style="top:848px; left:50%; transform:translateX(-50%) rotate(-2deg); background:#22C55E; color:#FFFFFF;">به‌جاش دارن پیتزا می‌خورن</div>
      </div>

      <div id="s5c-card" class="card" style="position:absolute; top:985px; left:40px; right:40px; padding:26px 14px; opacity:0;">
        <div class="ltr-row" style="gap:10px;">
          <span id="s5c-t1" class="wblock wb-subj" style="font-size:44px; padding:8px 18px; opacity:0;">They</span>
          <span id="s5c-t2" class="wblock wb-neg" style="font-size:44px; padding:8px 18px; opacity:0;">aren't</span>
          <span id="s5c-t3" class="wblock wb-ing" style="font-size:42px; padding:8px 16px; opacity:0;">play<span class="ing-hi">ing</span></span>
          <span id="s5c-t4" class="wblock wb-obj" style="font-size:42px; padding:8px 16px; opacity:0;">football.</span>
        </div>
      </div>
      <div id="s5c-tr" class="cream-box" style="position:absolute; top:1188px; left:88px; right:88px; padding:18px 24px; font-size:35px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">They</span>
          <span>➔</span>
          <span class="en-txt" style="color:#7C3AED;">are + not = aren't</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">playing</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: INTERACTIVE QUIZ — UNAMBIGUOUS 'reading' (AMBER + SUNBURST) ==================== -->
    <div id="s6" class="scene bg-amber">
      <svg class="tex-rays" id="rays-6" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">تست سریع • نوبتِ توئه!</div>
      <div class="headline" style="font-size:58px;">«سارا الان در حالِ کتاب خوندن نیست»</div>

      <div id="q-prompt-pill" style="position:absolute; top:416px; left:0; right:0; width:fit-content; margin:0 auto; background:#111827; color:#FACC15; font-size:34px; font-weight:900; padding:14px 44px; border-radius:999px; border:5px solid #FFFFFF; box-shadow:0 8px 0 rgba(0,0,0,0.38); white-space:nowrap;">کدوم جمله درسته؟</div>

      <div id="q-opt1" class="quiz-opt" style="top:548px;">
        <span class="q-num">۱</span>
        <span class="en-txt" style="font-size:49px; color:#111827;">Sara doesn't reading.</span>
        <span id="q-m1" class="q-mark" style="background:#EF4444; color:#FFF;">✕</span>
      </div>

      <div id="q-opt2" class="quiz-opt" style="top:754px;">
        <span class="q-num">۲</span>
        <span class="en-txt" style="font-size:49px; color:#111827;">Sara isn't reading.</span>
        <span id="q-m2" class="q-mark" style="background:#22C55E; color:#FFF;">✓</span>
      </div>

      <div id="q-timer-lbl" style="position:absolute; top:910px; left:0; right:0; display:flex; align-items:center; justify-content:center; gap:10px; font-size:32px; font-weight:900; color:#FFFFFF; text-shadow:0 4px 0 #111; opacity:0;"><svg width="30" height="30" viewBox="0 0 32 32" fill="none"><circle cx="16" cy="18" r="10.5" fill="#FACC15" stroke="#111111" stroke-width="3.2"/><path d="M12 4H20M16 4V7.5M16 18V12.5M16 18L20 20" stroke="#111111" stroke-width="3" stroke-linecap="round"/></svg><span>۲ ثانیه وقت داری</span></div>
      <div id="q-timer-wrap"><div id="q-timer-bar"></div></div>
      <div id="q-sara-wrap" style="position:absolute; top:1218px; left:140px; right:140px; display:flex; align-items:center; justify-content:center; gap:20px; pointer-events:none; opacity:0;">
        <img id="q-sara" class="sticker" src="assets/img/painting_sara.png" style="position:static; width:260px; height:260px; flex-shrink:0;" />
        <div style="background:#FFFFFF; border:5px solid #111111; border-radius:22px; box-shadow:0 8px 0 #111111; padding:16px 24px; text-align:center;">
          <div style="font-size:24px; font-weight:800; color:#B45309; margin-bottom:4px;">سارا الان چیکار می‌کنه؟</div>
          <div style="font-size:30px; font-weight:900; color:#111827;">داره نقاشی می‌کشه</div>
        </div>
      </div>

      <div id="q-ans" class="card" style="position:absolute; top:1045px; left:64px; right:64px; padding:30px 32px; background:#ECFDF5; text-align:center; opacity:0;">
        <div style="font-size:40px; font-weight:900; color:#047857; margin-bottom:10px;">آفرین، شماره‌ی ۲ درسته ✓</div>
        <div id="q-ans-sub" style="font-size:30px; font-weight:800; color:#065F46; opacity:0;">
          سارا (یک نفر) + <span class="en-txt" style="color:#B45309;">ing</span> ← <span class="en-txt" style="color:#7C3AED;">isn't</span> (بدونِ <span class="en-txt" style="color:#DC2626;">doesn't</span>&#x200F;)
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 7: OUTRO & BRIDGE TO PART 15 (EMERALD + HALFTONE) ==================== -->
    <div id="s7" class="scene bg-green">
      <div class="tex-halftone"></div>
      <div class="kicker">جمع‌بندی و قدمِ بعدی</div>

      <div id="s7-done" class="cream-box" style="position:absolute; top:232px; left:60px; right:60px; padding:18px 28px; font-size:35px; opacity:0;">
        ✓ هم جمله‌ی مثبت بلدی، هم منفی
      </div>

      <img id="s7-s1" class="sticker" src="assets/img/alert_girl.png" style="top:346px; left:172px; width:270px; height:270px; opacity:0;" />
      <img id="s7-s2" class="sticker" src="assets/img/eating_pizza.png" style="top:346px; right:172px; width:270px; height:270px; opacity:0;" />

      <!-- Save-Worthy Exam Cheat-Sheet Card (TRUE Formula + Separated Short Forms!) -->
      <div id="s7-cheat" class="card" style="position:absolute; top:646px; left:44px; right:44px; padding:18px 18px 20px; text-align:center; background:#F0FDF4; opacity:0;">
        <div style="display:inline-block; background:#047857; color:#FFFFFF; font-size:23px; font-weight:900; padding:4px 20px; border-radius:999px; margin-bottom:12px;">فرمولِ کاملِ منفی • سیو کن</div>
        <!-- True general formula -->
        <div class="ltr-row" style="gap:8px; margin-bottom:14px;">
          <span id="s7-c1" class="wblock wb-subj" style="font-size:28px; padding:6px 14px; border-width:3.5px; box-shadow:0 4px 0 #111; opacity:0;">Subject</span>
          <span style="font-size:26px; font-weight:900; color:#111;">+</span>
          <span id="s7-c2" class="wblock wb-be" style="font-size:28px; padding:6px 14px; border-width:3.5px; box-shadow:0 4px 0 #111; opacity:0;">am / is / are</span>
          <span style="font-size:26px; font-weight:900; color:#111;">+</span>
          <span id="s7-c3" class="wblock wb-not" style="font-size:28px; padding:6px 14px; border-width:3.5px; box-shadow:0 4px 0 #111; opacity:0;">not</span>
          <span style="font-size:26px; font-weight:900; color:#111;">+</span>
          <span id="s7-c4" class="wblock wb-ing" style="font-size:28px; padding:6px 14px; border-width:3.5px; box-shadow:0 4px 0 #111; opacity:0;">V<span class="ing-hi" style="border-width:2px; padding:0 5px;">ing</span></span>
        </div>
        <!-- Clearly separated short forms per subject group -->
        <div id="s7-short-row" class="ltr-row" style="gap:10px; font-size:23px; font-family:'Andika',sans-serif; font-weight:700; opacity:0;">
          <span style="background:#FFFFFF; border:3px solid #111; border-radius:14px; padding:5px 12px; color:#0F172A;">I ➔ <span style="color:#0284C7;">I'm</span> <span style="color:#7C3AED;">not</span></span>
          <span style="background:#FFFFFF; border:3px solid #111; border-radius:14px; padding:5px 12px; color:#0F172A;">He/She/It ➔ <span style="color:#7C3AED;">isn't</span></span>
          <span style="background:#FFFFFF; border:3px solid #111; border-radius:14px; padding:5px 12px; color:#0F172A;">We/You/They ➔ <span style="color:#7C3AED;">aren't</span></span>
        </div>
      </div>

      <div id="s7-next" class="card" style="position:absolute; top:932px; left:56px; right:56px; padding:24px 26px; text-align:center; opacity:0;">
        <div style="display:inline-block; background:#111827; color:#FACC15; font-size:25px; font-weight:900; padding:6px 24px; border-radius:999px; margin-bottom:10px;">ویدیوی بعدی</div>
        <div style="font-size:40px; font-weight:900; color:#111827; line-height:1.28;">سوالی کردنِ حالِ استمراری و جواب کوتاه</div>
        <div style="font-size:26px; font-weight:800; color:#0D9488; margin-top:8px;">با حرکتِ <span class="en-txt" style="color:#0D9488;">to be</span> به اولِ جمله، دقیقاً مثلِ درس ۱</div>
      </div>

      <div id="s7-cta" class="cream-box" style="position:absolute; top:1224px; left:60px; right:60px; padding:20px 26px; font-size:31px; line-height:1.45; opacity:0;">
        یه کاری که الان در حالِ انجامش نیستی با <span class="en-txt" style="color:#7C3AED;">I'm not ...ing</span> بنویس<br/>
        <span style="font-size:26px; color:#047857;">خودم تو کامنت‌ها چک می‌کنم</span>
      </div>
    </div>

  </div><!-- /camera-rig -->

  <!-- Persistent Chrome -->
  <div class="progress-track"><div id="progress-fill"></div></div>
  <div class="top-pills">
    <div class="pill-dark">پایه نهم • درس ۲</div>
    <div class="pill-ep">منفی کردن</div>
  </div>
  <div id="sub-wrap"></div>
  <div class="brand-pill">@Prospect.pro</div>
  <div class="bottom-bar"></div>
  <audio id="voice-audio" src="assets/audio/master-mix.mp3" data-start="0" data-duration="{DUR:.3f}"></audio>
</div>

<script>
// Build SVG sunburst rays
function buildRays(id, n) {{
  const svg = document.getElementById(id);
  if (!svg) return;
  let s = '';
  for (let i = 0; i < n; i++) {{
    const a1 = (i * 360 / n) * Math.PI / 180;
    const a2 = ((i + 0.45) * 360 / n) * Math.PI / 180;
    const x1 = Math.cos(a1) * 1400, y1 = Math.sin(a1) * 1400;
    const x2 = Math.cos(a2) * 1400, y2 = Math.sin(a2) * 1400;
    s += `<polygon points="0,0 ${{x1.toFixed(1)}},${{y1.toFixed(1)}} ${{x2.toFixed(1)}},${{y2.toFixed(1)}}" fill="#FFFFFF" />`;
  }}
  svg.innerHTML = s;
}}
buildRays('rays-4', 18);
buildRays('rays-5a', 18);
buildRays('rays-6', 18);

const SUBS = {subs_js};
const subWrap = document.getElementById('sub-wrap');
const tl = gsap.timeline({{ paused: true }});

// Helper: Alive squash-and-stretch parabolic drop (Lesson 1 kinetic physics!)
function kineticDrop(target, startTime, fromY = -90, fromRot = -8) {{
  tl.fromTo(target,
    {{ y: fromY, rotation: fromRot, scaleX: 0.86, scaleY: 1.18, opacity: 0 }},
    {{ y: 0, rotation: 0, scaleX: 1.16, scaleY: 0.84, opacity: 1, duration: 0.28, ease: 'power3.in' }},
    startTime
  );
  tl.to(target, {{ scaleX: 0.94, scaleY: 1.07, duration: 0.14, ease: 'power2.out' }}, startTime + 0.28);
  tl.to(target, {{ scaleX: 1, scaleY: 1, duration: 0.16, ease: 'power2.out' }}, startTime + 0.42);
}}

// Continuous progress bar & background motion
tl.to('#progress-fill', {{ width: '100%', duration: {DUR:.3f}, ease: 'none' }}, 0);
tl.to('#rays-4',  {{ rotation: 90,  duration: {DUR:.3f}, ease: 'none', transformOrigin: '50% 50%' }}, 0);
tl.to('#rays-5a', {{ rotation: 110, duration: {DUR:.3f}, ease: 'none', transformOrigin: '50% 50%' }}, 0);
tl.to('#rays-6',  {{ rotation: 110, duration: {DUR:.3f}, ease: 'none', transformOrigin: '50% 50%' }}, 0);

// ---- SCENE 1 (0..17.66) — Clean Beat-by-Beat Hook + Focus Clearing for Teaser! ----
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.45, ease: 'power2.out' }}, 0.0);
tl.set(['#s1-boy', '#s1-b1'], {{ y: 155 }});
tl.to(['#s1-boy', '#s1-b1'], {{ y: 0, duration: 0.48, ease: 'power3.inOut' }}, 6.05);
tl.to('#s1-boy', {{ y: -10, duration: 2.0, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, 6.60);
tl.fromTo('#s1-tv', {{ scale: 0.76, y: 42, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.46, ease: 'back.out(1.8)' }}, 6.25);
tl.fromTo('#s1-b2', {{ x: -48, scale: 0.90, opacity: 0 }}, {{ x: 0, scale: 1, opacity: 1, duration: 0.42, ease: 'back.out(1.6)' }}, 6.35);
tl.to('#s1-tv', {{ y: -10, duration: 2.0, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, 6.80);

// Beat 3 (9.52s): Dim background story cards slightly so focus snaps 100% to the Question & Teaser!
tl.to(['#s1-boy', '#s1-b1', '#s1-tv', '#s1-b2'], {{ opacity: 0.24, scale: 0.94, duration: 0.35, ease: 'power2.out' }}, 9.45);
tl.fromTo('#s1-q', {{ scale: 0, rotation: -35, opacity: 0 }}, {{ scale: 1.15, rotation: 0, opacity: 1, duration: 0.50, ease: 'back.out(2.2)' }}, 9.52);
tl.to('#s1-q', {{ y: -10, duration: 0.85, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, 10.06);

// Beat 4 (13.00s): Calm 1-word teaser card rises into center focus (Positive + not, ZERO 4-box overwhelm!)
tl.to('#s1-q', {{ scale: 0.75, opacity: 0, duration: 0.25 }}, 12.88);
tl.fromTo('#s1-formula', {{ y: -180, scale: 0.92, opacity: 0 }}, {{ y: -260, scale: 1.03, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 13.00);
kineticDrop('#s1-not-chip', 14.10, -90, -12);
tl.fromTo('#s1-f-pos',  {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 14.65);

// ---- SCENE 2 (17.66..45.78) — Scaffolded Recall -> Lesson 1 Bridge -> Drop 'not' -> 'ing' Bounce! ----
tl.to('#s1', {{ opacity: 0, duration: 0.22 }}, {S1_END} - 0.14);
tl.to('#s2', {{ opacity: 1, duration: 0.26 }}, {S1_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S1_END} - 0.06);
tl.to('#s2-bands', {{ x: 90, duration: 28, ease: 'none' }}, {S1_END});
tl.fromTo('#s2-rem', {{ y: -22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.6)' }}, 17.85);

// Beat 1 (17.85..26.00s): FIRST recall positive sentence centered (Ali is studying. = علی در حالِ درس خوندنه)
tl.fromTo('#s2-stage', {{ y: 120, scale: 0.94, opacity: 0 }}, {{ y: 120, scale: 1.02, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 17.90);
kineticDrop('#s2-t-ali',   22.15, -55, -8);
kineticDrop('#s2-t-is',    22.50, -55, 6);
kineticDrop('#s2-t-study', 22.85, -55, -6);

// Beat 2 (26.15..37.50s): Stage docks up cleanly & Lesson 1 bridge card reminds "to be + not"!
tl.to('#s2-stage', {{ y: 0, scale: 1.0, duration: 0.42, ease: 'power3.inOut' }}, 26.15);
tl.fromTo('#s2-l1-recall', {{ y: 24, scale: 0.95, opacity: 0 }}, {{ y: 0, scale: 1.0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 26.40);
// At 32.00s ("یه not می‌ذاشتیم بعدش"): He is & happy. physically part and 'not' drops right into place!
tl.to(['#s2-l1-he', '#s2-l1-is'], {{ x: -66, duration: 0.38, ease: 'power3.inOut' }}, 31.92);
tl.to('#s2-l1-happy', {{ x: 76, duration: 0.38, ease: 'power3.inOut' }}, 31.92);
kineticDrop('#s2-l1-not', 32.10, -76, -10);
tl.fromTo('#s2-l1-sub', {{ y: 10, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.30 }}, 33.80);
tl.to('#s2-l1-recall', {{ y: -16, opacity: 0, duration: 0.26 }}, 37.55);

// Beat 3 (35.55s): "Ali is studying." parts physically & "not" drops in with shadow + squash-stretch + shockwave!
tl.to('#s2-pos-tag', {{ opacity: 0, duration: 0.22 }}, 35.45);
tl.to('#s2-neg-tag', {{ opacity: 1, scale: 1.06, duration: 0.34, ease: 'back.out(1.8)' }}, 35.58);
tl.to('#s2-cap-pos', {{ opacity: 0, duration: 0.20 }}, 36.10);
tl.to('#s2-cap-neg', {{ opacity: 1, duration: 0.26 }}, 36.35);
tl.to('#s2-t-ali',   {{ x: -94, duration: 0.48, ease: 'power3.inOut' }}, 35.58);
tl.to('#s2-t-is',    {{ x: -94, duration: 0.48, ease: 'power3.inOut' }}, 35.58);
tl.to('#s2-t-study', {{ x: 108, rotation: 5, duration: 0.42, ease: 'power2.out' }}, 35.66);
tl.to('#s2-t-study', {{ rotation: 0, duration: 0.30, ease: 'elastic.out(1, 0.4)' }}, 36.08);

tl.fromTo('#s2-not-shadow', {{ scaleX: 0.25, opacity: 0 }}, {{ scaleX: 1.12, opacity: 0.85, duration: 0.48, ease: 'power2.in' }}, 35.87);
tl.to('#s2-not-shadow', {{ scaleX: 0.85, opacity: 0, duration: 0.22 }}, 36.37);
tl.fromTo('#s2-arrow-not', {{ y: -18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.30 }}, 35.95);

tl.to('#s2-t-not', {{ opacity: 1, duration: 0.08 }}, 35.87);
tl.fromTo('#s2-t-not',
  {{ y: -220, rotation: -14, scaleX: 0.86, scaleY: 1.18 }},
  {{ y: 0, rotation: 0, scaleX: 1.22, scaleY: 0.78, duration: 0.46, ease: 'power2.in' }},
  35.89
);
tl.to('#s2-t-not', {{ scaleX: 0.93, scaleY: 1.08, duration: 0.16, ease: 'power2.out' }}, 36.35);
tl.to('#s2-t-not', {{ scaleX: 1, scaleY: 1, duration: 0.18, ease: 'power2.out' }}, 36.51);
tl.fromTo('#s2-shock', {{ scale: 0.65, opacity: 0.95 }}, {{ scale: 1.65, opacity: 0, duration: 0.52, ease: 'power2.out' }}, 36.35);

// Beat 4 (37.83s): Meaning card enters on "Ali is not studying."
tl.fromTo('#s2-meaning', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 37.83);

// Beat 5 (43.25s): 'ing' pill physically bounces & pulses as she says "و ing آخر فعل همون‌جا می‌مونه"!
tl.to('#s2-ing-pill', {{ scale: 1.32, backgroundColor: '#FEF08A', duration: 0.24, yoyo: true, repeat: 3, ease: 'power2.inOut' }}, 43.25);
tl.fromTo('#s2-ing-ring', {{ scale: 0.8, opacity: 0.95 }}, {{ scale: 1.55, opacity: 0, duration: 0.60, ease: 'power2.out' }}, 43.25);
tl.fromTo('#s2-ing-keep', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 43.25);

// ---- SCENE 3 (45.78..66.24) — TRUE LESSON-1 WORD FUSION + SPOTLIGHT FOCUS DIMMING! (+9.68s) ----
tl.to('#s2', {{ opacity: 0, duration: 0.22 }}, {S2_END} - 0.14);
tl.to('#s3', {{ opacity: 1, duration: 0.26 }}, {S2_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S2_END} - 0.06);

tl.fromTo('#s3-intro', {{ scale: 0.90, opacity: 0 }}, {{ scale: 1.0, opacity: 1, duration: 0.40, ease: 'back.out(1.5)' }}, 45.93);
tl.to('#s3-in-be',   {{ x: 16, duration: 0.45, ease: 'power2.inOut', yoyo: true, repeat: 1 }}, 47.28);
tl.to('#s3-in-not',  {{ x: -16, duration: 0.45, ease: 'power2.inOut', yoyo: true, repeat: 1 }}, 47.28);
tl.to('#s3-in-plus', {{ scale: 1.18, rotation: 90, duration: 0.45, ease: 'power2.inOut', yoyo: true, repeat: 1 }}, 47.28);
tl.to('#s3-intro', {{ scale: 0.92, opacity: 0, duration: 0.24 }}, 50.33);

// CARD 1 (50.53..54.23s): Centered is + not -> collide -> real 'o' launches out -> golden ' snaps in -> unified isn't!
tl.fromTo('#s3-c1', {{ y: 270, scale: 0.96, opacity: 0 }}, {{ y: 245, scale: 1.03, opacity: 1, duration: 0.42, ease: 'back.out(1.5)' }}, 50.53);
tl.fromTo('#s3-1-is',   {{ x: -35, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.26, ease: 'back.out(1.6)' }}, 50.73);
tl.fromTo('#s3-1-plus', {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.20, ease: 'back.out(2)' }}, 50.90);
tl.fromTo('#s3-1-not',  {{ x: 35, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.26, ease: 'back.out(1.6)' }}, 51.00);
tl.to('#s3-1-plus', {{ opacity: 0, scale: 0.2, duration: 0.16 }}, 51.63);
tl.to('#s3-1-is',  {{ x: 76, scaleX: 1.06, scaleY: 0.94, duration: 0.32, ease: 'power3.in' }}, 51.70);
tl.to('#s3-1-not', {{ x: -34, scaleX: 1.06, scaleY: 0.94, duration: 0.32, ease: 'power3.in' }}, 51.70);
tl.to(['#s3-1-is', '#s3-1-not'], {{ scaleX: 1, scaleY: 1, duration: 0.18 }}, 52.02);
tl.to('#s3-1-o', {{ color: '#EF4444', y: -105, rotation: 36, scale: 1.45, opacity: 0, duration: 0.48, ease: 'power2.out' }}, 52.18);
tl.fromTo('#s3-1-apos', {{ y: -56, scale: 0.4, opacity: 0 }}, {{ y: 0, scale: 1.2, opacity: 1, duration: 0.28, ease: 'back.out(2.4)' }}, 52.36);
tl.to('#s3-1-t', {{ x: -10, duration: 0.24, ease: 'power2.out' }}, 52.40);
tl.to(['#s3-1-is', '#s3-1-not'], {{ opacity: 0, scale: 0.92, duration: 0.14 }}, 52.74);
tl.fromTo('#s3-1-res', {{ scaleX: 1.18, scaleY: 0.84, opacity: 0 }}, {{ scaleX: 1, scaleY: 1, opacity: 1, duration: 0.34, ease: 'back.out(2)' }}, 52.76);

// CARD 2 (54.33..57.23s)
tl.to('#s3-c1', {{ y: 112, scale: 0.97, opacity: 0.46, duration: 0.42, ease: 'power3.inOut' }}, 54.33);
tl.fromTo('#s3-c2', {{ y: 175, scale: 0.96, opacity: 0 }}, {{ y: 112, scale: 1.03, opacity: 1, duration: 0.42, ease: 'back.out(1.5)' }}, 54.46);
tl.fromTo('#s3-2-are',  {{ x: -35, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.24, ease: 'back.out(1.6)' }}, 54.63);
tl.fromTo('#s3-2-plus', {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'back.out(2)' }}, 54.78);
tl.fromTo('#s3-2-not',  {{ x: 35, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.24, ease: 'back.out(1.6)' }}, 54.88);
tl.to('#s3-2-plus', {{ opacity: 0, scale: 0.2, duration: 0.16 }}, 55.43);
tl.to('#s3-2-are', {{ x: 74, scaleX: 1.06, scaleY: 0.94, duration: 0.30, ease: 'power3.in' }}, 55.50);
tl.to('#s3-2-not', {{ x: -34, scaleX: 1.06, scaleY: 0.94, duration: 0.30, ease: 'power3.in' }}, 55.50);
tl.to(['#s3-2-are', '#s3-2-not'], {{ scaleX: 1, scaleY: 1, duration: 0.18 }}, 55.80);
tl.to('#s3-2-o', {{ color: '#EF4444', y: -105, rotation: 36, scale: 1.45, opacity: 0, duration: 0.46, ease: 'power2.out' }}, 55.93);
tl.fromTo('#s3-2-apos', {{ y: -52, scale: 0.4, opacity: 0 }}, {{ y: 0, scale: 1.2, opacity: 1, duration: 0.26, ease: 'back.out(2.4)' }}, 56.10);
tl.to('#s3-2-t', {{ x: -10, duration: 0.22, ease: 'power2.out' }}, 56.14);
tl.to(['#s3-2-are', '#s3-2-not'], {{ opacity: 0, scale: 0.92, duration: 0.14 }}, 56.46);
tl.fromTo('#s3-2-res', {{ scaleX: 1.18, scaleY: 0.84, opacity: 0 }}, {{ scaleX: 1, scaleY: 1, opacity: 1, duration: 0.34, ease: 'back.out(2)' }}, 56.48);

// CARD 3 (57.33..66.08s)
tl.to(['#s3-c1', '#s3-c2'], {{ y: 0, scale: 0.97, opacity: 0.38, duration: 0.44, ease: 'power3.inOut' }}, 57.33);
tl.fromTo('#s3-c3', {{ y: 46, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 57.53);
tl.fromTo('#s3-3-am',  {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.26, ease: 'back.out(1.6)' }}, 58.43);
tl.fromTo('#s3-3-not', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.26, ease: 'back.out(1.6)' }}, 58.63);
tl.to('#s3-3-am',  {{ x: 54, rotation: 6, duration: 0.24, ease: 'power3.in' }}, 59.13);
tl.to('#s3-3-not', {{ x: -54, rotation: -6, duration: 0.24, ease: 'power3.in' }}, 59.13);
tl.fromTo('#s3-3-zap', {{ scale: 0.4, opacity: 1 }}, {{ scale: 1.5, opacity: 0, duration: 0.40 }}, 59.37);
tl.to('#s3-3-am',  {{ x: -16, rotation: -8, duration: 0.34, ease: 'elastic.out(1, 0.35)' }}, 59.37);
tl.to('#s3-3-not', {{ x: 16, rotation: 8, duration: 0.34, ease: 'elastic.out(1, 0.35)' }}, 59.37);
tl.to(['#s3-3-am', '#s3-3-not'], {{ x: 0, rotation: 0, duration: 0.22 }}, 59.83);
tl.fromTo('#s3-3-bad', {{ scale: 1.5, rotation: -12, opacity: 0 }}, {{ scale: 1, rotation: -3, opacity: 1, duration: 0.34, ease: 'back.out(2)' }}, 60.53);

// TRUE single-stage contraction: I + am collide -> real 'a' turns red & launches up -> golden ' snaps in -> unified I'm + not ✓!
tl.fromTo('#s3-3-botrow', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.30, ease: 'power2.out' }}, 62.66);
tl.to('#s3-3-p2', {{ opacity: 0, scale: 0.2, duration: 0.14 }}, 63.14);
tl.to('#s3-3-i',   {{ x: 64, scaleX: 1.06, scaleY: 0.94, duration: 0.28, ease: 'power3.in' }}, 63.18);
tl.to('#s3-3-am2', {{ x: -34, scaleX: 1.06, scaleY: 0.94, duration: 0.28, ease: 'power3.in' }}, 63.18);
tl.to(['#s3-3-i', '#s3-3-am2'], {{ scaleX: 1, scaleY: 1, duration: 0.16 }}, 63.46);
tl.to('#s3-3-a', {{ color: '#EF4444', y: -96, rotation: 34, scale: 1.45, opacity: 0, duration: 0.44, ease: 'power2.out' }}, 63.52);
tl.fromTo('#s3-3-apos', {{ y: -48, scale: 0.4, opacity: 0 }}, {{ y: 0, scale: 1.25, opacity: 1, duration: 0.24, ease: 'back.out(2.4)' }}, 63.68);
tl.to('#s3-3-m', {{ x: -10, duration: 0.22, ease: 'power2.out' }}, 63.72);
tl.to(['#s3-3-i', '#s3-3-am2'], {{ opacity: 0, scale: 0.92, duration: 0.14 }}, 64.02);
tl.fromTo('#s3-3-im', {{ scaleX: 1.18, scaleY: 0.84, opacity: 0 }}, {{ scaleX: 1, scaleY: 1, opacity: 1, duration: 0.30, ease: 'back.out(2)' }}, 64.04);
kineticDrop('#s3-3-not2', 64.28, -56, 8);
tl.to(['#s3-c1', '#s3-c2'], {{ opacity: 1, scale: 1.0, duration: 0.32 }}, 65.23);

// ---- SCENE 4 (66.24..87.94) — ZERO PRE-CLUTTER! (+9.68s) ----
tl.to('#s3', {{ opacity: 0, duration: 0.22 }}, {S3_END} - 0.14);
tl.to('#s4', {{ opacity: 1, duration: 0.26 }}, {S3_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S3_END} - 0.06);

tl.fromTo('#s4-stage', {{ y: 165, scale: 0.94, opacity: 0 }}, {{ y: 165, scale: 1.02, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 66.38);
tl.fromTo('#s4-intro', {{ scale: 0.94, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.36, ease: 'back.out(1.4)' }}, 66.43);
tl.to('#s4-intro', {{ opacity: 0, duration: 0.20 }}, 69.53);
tl.to('#s4-stage', {{ y: 0, scale: 1.0, duration: 0.42, ease: 'power3.inOut' }}, 69.58);

// ACT 1 (69.85..75.44)
tl.to('#s4-act1', {{ opacity: 1, duration: 0.20 }}, 69.78);
tl.fromTo('#s4-a1-reza', {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 69.96);
tl.fromTo('#s4-bad1',    {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 70.16);
tl.fromTo('#s4-a1-play', {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 70.36);
tl.fromTo('#s4-chk1', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 69.98);
tl.to('#s4-bad1', {{ x: 10, rotation: 4, duration: 0.07, yoyo: true, repeat: 5 }}, 71.08);
tl.fromTo('#s4-x1', {{ scale: 2.0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: 'back.out(2)' }}, 71.58);
tl.to(['#s4-bad1', '#s4-x1'], {{ y: -260, x: -90, rotation: -45, opacity: 0, duration: 0.44, ease: 'power3.in' }}, 72.78);
kineticDrop('#s4-fix1', 73.23, -120, -10);
tl.to('#s4-a1-reza', {{ x: 52, duration: 0.34, ease: 'power2.out' }}, 73.40);
tl.to('#s4-a1-play', {{ x: -46, duration: 0.34, ease: 'power2.out' }}, 73.40);

// ACT 2 (76.48..80.69)
tl.to('#s4-act1', {{ opacity: 0, duration: 0.18 }}, 75.96);
tl.to('#s4-chk1', {{ opacity: 0.42, duration: 0.24 }}, 76.03);
tl.to('#s4-act2', {{ opacity: 1, duration: 0.20 }}, 76.13);
tl.fromTo('#s4-a2-reza',  {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 76.28);
tl.fromTo('#s4-bad2-not', {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 76.46);
tl.fromTo('#s4-t2-play',  {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: 'back.out(1.6)' }}, 76.64);
tl.fromTo('#s4-chk2', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 76.23);
tl.to('#s4-bad2-not', {{ y: 52, rotation: -22, duration: 0.55, ease: 'power2.in' }}, 77.18);
tl.fromTo('#s4-fix2-is', {{ x: -160, opacity: 0, scaleX: 1.2, scaleY: 0.85 }}, {{ x: 0, opacity: 1, scaleX: 1, scaleY: 1, duration: 0.36, ease: 'back.out(1.8)' }}, 78.53);
tl.to('#s4-bad2-not', {{ x: 46, y: 0, rotation: 0, duration: 0.42, ease: 'back.out(2)' }}, 78.68);
tl.to('#s4-t2-play',  {{ x: 24, duration: 0.36, ease: 'power2.out' }}, 78.68);

// ACT 3 (81.77..84.95)
tl.to('#s4-act2', {{ opacity: 0, duration: 0.18 }}, 81.16);
tl.to('#s4-chk2', {{ opacity: 0.42, duration: 0.24 }}, 81.23);
tl.to('#s4-act3', {{ opacity: 1, duration: 0.20 }}, 81.33);
tl.fromTo('#s4-a3-reza',  {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20, ease: 'back.out(1.6)' }}, 81.46);
tl.fromTo('#s4-a3-isnt',  {{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20, ease: 'back.out(1.6)' }}, 81.62);
tl.fromTo('#s4-bad3-play',{{ y: -28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20, ease: 'back.out(1.6)' }}, 81.78);
tl.fromTo('#s4-chk3', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 81.40);
tl.to('#s4-bad3-play', {{ scale: 1.12, duration: 0.18, yoyo: true, repeat: 3 }}, 82.13);
tl.to('#s4-fix3-ing', {{ opacity: 1, duration: 0.06 }}, 83.21);
tl.fromTo('#s4-fix3-ing', {{ x: 86, rotation: 10 }}, {{ x: -28, rotation: 0, duration: 0.38, ease: 'power2.in' }}, 83.23);
tl.to(['#s4-bad3-play', '#s4-fix3-ing'], {{ opacity: 0, duration: 0.08 }}, 83.63);
tl.fromTo('#s4-fix3-full', {{ scaleX: 1.18, scaleY: 0.84, opacity: 0 }}, {{ scaleX: 1, scaleY: 1, opacity: 1, duration: 0.34, ease: 'back.out(2)' }}, 83.63);

// FINAL GREEN VICTORY (85.36..87.79)
tl.to('#s4-act3', {{ opacity: 0, duration: 0.18 }}, 85.18);
tl.fromTo('#s4-win', {{ scale: 0.90, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.42, ease: 'back.out(1.6)' }}, 85.33);
tl.to(['#s4-chk1', '#s4-chk2', '#s4-chk3'], {{ opacity: 1, duration: 0.30 }}, 85.38);
tl.to(['#s4-win-neg', '#s4-win-ing'], {{ scale: 1.14, duration: 0.26, yoyo: true, repeat: 1, stagger: 0.24 }}, 86.18);

// ---- SCENE 5A (87.94..98.26) — EXAMPLE 1 (POLAROID) ----
tl.to('#s4', {{ opacity: 0, duration: 0.20 }}, {S4_END} - 0.14);
tl.to('#s5a', {{ opacity: 1, duration: 0.24 }}, {S4_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S4_END} - 0.06);
tl.fromTo('#s5a-frame', {{ y: 185, scale: 0.96, rotation: -7, opacity: 0 }}, {{ y: 135, scale: 1.10, rotation: -3.2, opacity: 1, duration: 0.48, ease: 'back.out(1.6)' }}, {S4_END} + 0.10);
tl.to('#s5a-frame', {{ y: 0, scale: 1.0, duration: 0.46, ease: 'power3.inOut' }}, 93.80);
tl.fromTo('#s5a-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 94.05);
kineticDrop('#s5a-t1', 96.15, -72, -10);
kineticDrop('#s5a-t2', 96.42, -84, 8);
kineticDrop('#s5a-t3', 96.70, -72, -6);
kineticDrop('#s5a-t4', 96.98, -62, 6);
tl.fromTo('#s5a-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 97.18);

// ---- SCENE 5B (98.26..105.28) — EXAMPLE 2 (COMIC SPLIT SHOWCASE) ----
tl.to('#s5a', {{ opacity: 0, duration: 0.18 }}, {S5A_END} - 0.12);
tl.to('#s5b', {{ opacity: 1, duration: 0.22 }}, {S5A_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5A_END} - 0.06);
tl.fromTo('#s5b-img', {{ y: 120, scale: 1.07 }}, {{ y: 108, scale: 1.07, duration: 1.8, ease: 'sine.inOut' }}, {S5A_END});
tl.fromTo('#s5b-bubble', {{ x: 60, y: 115, scale: 1.03, rotation: 6, opacity: 0 }}, {{ x: 0, y: 115, scale: 1.03, rotation: 2.4, opacity: 1, duration: 0.42, ease: 'back.out(1.6)' }}, {S5A_END} + 0.16);
tl.to(['#s5b-img', '#s5b-bubble'], {{ y: 0, scale: 1.0, duration: 0.44, ease: 'power3.inOut' }}, 101.60);
tl.fromTo('#s5b-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 101.85);
kineticDrop('#s5b-t1', 103.30, -72, -10);
kineticDrop('#s5b-t2', 103.75, -84, 8);
kineticDrop('#s5b-t3', 104.20, -72, -6);
tl.fromTo('#s5b-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 104.40);

// ---- SCENE 5C (105.28..112.64) — EXAMPLE 3 (SPOTLIGHT RING + RIBBON) ----
tl.to('#s5b', {{ opacity: 0, duration: 0.18 }}, {S5B_END} - 0.12);
tl.to('#s5c', {{ opacity: 1, duration: 0.22 }}, {S5B_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5B_END} - 0.06);
tl.fromTo('#s5c-hero', {{ y: 125, scale: 1.08, transformOrigin: '540px 640px' }}, {{ y: 118, scale: 1.08, duration: 2.2, ease: 'sine.inOut' }}, {S5B_END});
tl.fromTo('#s5c-rib', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.32 }}, {S5B_END} + 0.22);
tl.to('#s5c-hero', {{ y: 0, scale: 1.0, duration: 0.44, ease: 'power3.inOut' }}, 108.95);
tl.fromTo('#s5c-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 109.20);
kineticDrop('#s5c-t1', 110.30, -70, -10);
kineticDrop('#s5c-t2', 110.58, -82, 8);
kineticDrop('#s5c-t3', 110.86, -70, -6);
kineticDrop('#s5c-t4', 111.14, -62, 6);
tl.fromTo('#s5c-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 111.35);

// ---- SCENE 6 QUIZ (112.64..135.00) — Clean Staged Build! ----
tl.to('#s5c', {{ opacity: 0, duration: 0.20 }}, {S5C_END} - 0.14);
tl.to('#s6', {{ opacity: 1, duration: 0.24 }}, {S5C_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S5C_END} - 0.06);
tl.fromTo('#q-prompt-pill', {{ y: 210, scale: 0.88, opacity: 0 }}, {{ y: 170, scale: 1.16, opacity: 1, duration: 0.44, ease: 'back.out(1.7)' }}, 112.80);
tl.fromTo('#q-sara-wrap', {{ y: 36, scale: 0.90, opacity: 0 }}, {{ y: 0, scale: 1.0, opacity: 1, duration: 0.46, ease: 'back.out(1.6)' }}, 114.00);
tl.to('#q-prompt-pill', {{ y: 0, scale: 1.0, duration: 0.42, ease: 'power3.inOut' }}, 117.30);
tl.fromTo('#q-opt1', {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 117.75);
tl.fromTo('#q-opt2', {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 120.10);

tl.to(['#q-timer-wrap', '#q-timer-lbl'], {{ opacity: 1, duration: 0.14 }}, {QP_S:.3f} - 0.14);
tl.fromTo('#q-timer-bar', {{ scaleX: 1 }}, {{ scaleX: 0, duration: {(QP_E - QP_S):.3f}, ease: 'none' }}, {QP_S:.3f});
tl.to(['#q-timer-wrap', '#q-timer-lbl'], {{ opacity: 0, duration: 0.16 }}, {QP_E:.3f});

tl.to('#q-opt1', {{ opacity: 0.44, duration: 0.32 }}, {QP_E:.3f});
tl.to('#q-m1', {{ opacity: 1, duration: 0.25 }}, {QP_E:.3f});
tl.to('#q-opt2', {{ backgroundColor: '#DCFCE7', scale: 1.03, duration: 0.38, ease: 'back.out(1.7)' }}, {QP_E:.3f});
tl.to('#q-m2', {{ opacity: 1, scale: 1.1, duration: 0.35, ease: 'back.out(2)' }}, {QP_E:.3f});
tl.fromTo('#q-ans', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, {QP_E:.3f} + 0.18);
tl.fromTo('#q-ans-sub', {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34, ease: 'power2.out' }}, 129.40);
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.38, ease: 'power2.out' }}, {QP_E:.3f});

// ---- SCENE 7 OUTRO (135.00..DUR) — Clean Staged Build + Domino Cheat-Sheet + Save Pulse! ----
tl.to('#s6', {{ opacity: 0, duration: 0.22 }}, {S6_END} - 0.14);
tl.to('#s7', {{ opacity: 1, duration: 0.26 }}, {S6_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S6_END} - 0.06);
tl.fromTo('#s7-done', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.42, ease: 'back.out(1.7)' }}, 135.30);
tl.fromTo('#s7-s1', {{ y: 24, scale: 0.86, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 135.60);
tl.fromTo('#s7-s2', {{ y: 24, scale: 0.86, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 135.78);
tl.to('#s7-s1', {{ y: -10, duration: 2.2, yoyo: true, repeat: 5, ease: 'sine.inOut' }}, 136.10);
tl.to('#s7-s2', {{ y: -12, duration: 2.0, yoyo: true, repeat: 5, ease: 'sine.inOut' }}, 136.30);
tl.fromTo('#s7-cheat', {{ scale: 0.90, y: 24, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 137.40);
kineticDrop('#s7-c1', 137.65, -34, -6);
kineticDrop('#s7-c2', 137.85, -34, 6);
kineticDrop('#s7-c3', 138.05, -34, -6);
kineticDrop('#s7-c4', 138.25, -34, 6);
tl.fromTo('#s7-short-row', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.34, ease: 'power2.out' }}, 138.50);
tl.to('#s7-cheat', {{ scale: 1.03, duration: 0.22, yoyo: true, repeat: 1, ease: 'power2.inOut' }}, 138.90);
tl.fromTo('#s7-next', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 140.80);
tl.fromTo('#s7-cta', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 145.35);

// Subtitles
SUBS.forEach((s, idx) => {{
  const el = document.createElement('div');
  el.className = 'sub-item';
  el.id = 'sub-' + idx;
  el.innerHTML = s[3] ? `<span class="sub-en-only">${{s[2]}}</span>` : s[2];
  subWrap.appendChild(el);
  tl.fromTo(el, {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: 'power2.out' }}, s[0]);
  tl.to(el, {{ opacity: 0, y: -8, duration: 0.10, ease: 'power2.in' }}, Math.max(s[0] + 0.18, s[1] - 0.10));
}});

window.__timelines = {{ main: tl }};
</script>
</body>
</html>
"""

with open(f"{PROJ}/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Built Part 14 v2 alive kinetic composition:", f"{PROJ}/index.html", "duration:", DUR)
