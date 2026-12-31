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
shutil.copy2(f"{AUDIO_DIR}/master-mix.mp3", f"{PROJ}/assets/audio/master-mix.mp3")

shutil.copy2(f"{RAW_IMG}/watermarked_img_9799911506469589720.png", f"{PROJ}/assets/img/sleeping_boy.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_16245279763728075030.png", f"{PROJ}/assets/img/eating_pizza.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_15599916378567157615.png", f"{PROJ}/assets/img/watching_tv.png")

meta = json.load(open(f"{AUDIO_DIR}/p14_meta.json"))
DUR = meta["total_dur"]
QP_S = meta["quiz_pause_start"]
QP_E = meta["quiz_pause_end"]

# Exact scene boundaries locked to ffmpeg silencedetect
S1_END = 14.62
S2_END = 38.18
S3_END = 60.06
S4_END = 83.95
S5A_END = 95.95
S5B_END = 103.25
S5C_END = 110.55
S6_END = 132.85

# Strictly LTR/RTL-safe subtitles synced to silencedetect
SUBS = [
    # Scene 1 (0.12..14.49)
    (0.12, 3.90, "فرض کن علی الان داره راحت می‌خوابه و می‌خوای بگی «علی نداره درس می‌خونه»!", False),
    (3.90, 6.85, "یا خودت الان نداری تلویزیون می‌بینی...", False),
    (7.15, 9.80, "چطوری جمله‌ی حالِ استمراری رو <span class='sub-hi'>منفی</span> کنیم؟", False),
    (10.05, 14.52, "جای هیچ کلمه‌ای عوض نمی‌شه؛ فقط یه <span class='en-inline'>not</span> اضافه می‌شه!", False),

    # Scene 2 (14.77..38.03)
    (14.77, 20.80, "یادت هست تو درس ۱ چطوری فعلِ <span class='en-inline'>to be</span> رو منفی می‌کردیم؟ دقیقاً همونه!", False),
    (21.25, 24.85, "جمله‌ی مثبت از چپ به راست: <span class='en-inline'>Ali is studying.</span>", False),
    (25.10, 31.90, "<span class='en-inline'>studying</span> می‌ره کنار و <span class='en-inline'>not</span> دقیقاً بعد از <span class='en-inline'>to be</span> می‌شینه!", False),
    (32.35, 34.40, "Ali is not studying.", True),
    (34.75, 38.08, "حواست باشه <span class='en-inline'>ing</span> سرِ جاش می‌مونه و اصلاً حذف نمی‌شه!", False),

    # Scene 3 (38.33..59.91)
    (38.33, 42.80, "توی کتاب و مکالمه، <span class='en-inline'>to be</span> و <span class='en-inline'>not</span> به هم می‌چسبن و کوتاه می‌شن!", False),
    (42.80, 46.80, "<span class='en-inline'>is + not</span> می‌شه <span class='en-inline'>isn't</span>", False),
    (47.10, 51.75, "<span class='en-inline'>are + not</span> می‌شه <span class='en-inline'>aren't</span>", False),
    (52.10, 56.25, "یه استثنای مهم: <span class='en-inline'>am + not</span> نمی‌چسبن؛ یعنی <span class='en-inline'>amn't</span> نداریم!", False),
    (56.40, 59.95, "به جاش <span class='en-inline'>I + am</span> می‌چسبن و می‌شه: <span class='en-inline'>I'm not!</span>", False),

    # Scene 4 (60.23..83.80)
    (60.23, 63.75, "حالا مراقب سه تا تله‌ی خیلی معروف تو امتحان باش!", False),
    (64.05, 70.45, "۱: نگو <span class='en-inline'>Ali doesn't playing</span>؛ چون <span class='en-inline'>to be</span> داریم، <span class='en-inline'>don't / doesn't</span> نمیاد!", False),
    (70.75, 75.55, "۲: نگو <span class='en-inline'>Ali not playing</span>؛ چون <span class='en-inline'>not</span> بدونِ <span class='en-inline'>to be</span> نمی‌ایسته!", False),
    (75.85, 80.25, "۳: نگو <span class='en-inline'>Ali isn't play</span>؛ چون <span class='en-inline'>ing</span> آخرِ فعل یادت رفته!", False),
    (80.50, 83.85, "Ali isn't playing.", True),

    # Scene 5A (84.12..95.69)
    (84.12, 89.20, "بیا قانون <span class='en-inline'>to be + not</span> رو روی سه مثالِ مختلف ببینیم!", False),
    (89.50, 93.95, "اولی: من ندارم تلویزیون می‌بینم — فاعل <span class='en-inline'>I</span> هست، پس:", False),
    (94.30, 95.80, "I'm not watching TV.", True),

    # Scene 5B (96.11..103.02)
    (96.10, 99.20, "دومی: علی نداره درس می‌خونه، چون خوابیده!", False),
    (99.55, 101.25, "علی یه نفره، پس می‌شه:", False),
    (101.55, 103.10, "Ali isn't studying.", True),

    # Scene 5C (103.43..110.40)
    (103.40, 107.05, "سومی: اونا ندارن فوتبال بازی می‌کنن، دارن پیتزا می‌خورن!", False),
    (107.30, 108.55, "چند نفرن، پس می‌شه:", False),
    (108.70, 110.45, "They aren't playing football.", True),

    # Scene 6 Quiz Q (110.72..120.91)
    (110.70, 115.05, "نوبتِ توئه! «سارا الان نداره می‌خوابه» کدوم درسته؟", False),
    (115.50, 117.50, "۱: <span class='en-inline'>Sara doesn't sleeping.</span>", False),
    (117.85, 119.75, "۲: <span class='en-inline'>Sara isn't sleeping.</span>", False),
    (120.10, 122.80, "دو ثانیه وقت داری!", False),

    # Scene 6 Quiz A (122.91..132.58)
    (122.91, 124.75, "آفرین، <span class='sub-hi'>شماره‌ی ۲</span> درسته!", False),
    (125.00, 126.85, "Sara isn't sleeping.", True),
    (127.10, 132.65, "برای سارا <span class='en-inline'>is + not</span> می‌شه <span class='en-inline'>isn't</span>؛ اصلاً به <span class='en-inline'>doesn't</span> نیازی نیست!", False),

    # Scene 7 Outro (133.16..145.80)
    (133.15, 136.00, "حالا دیگه هم جمله‌ی مثبت رو بلدی، هم منفی رو!", False),
    (136.00, 140.70, "قسمت ۱۵ می‌ریم سراغِ <span class='sub-hi'>سوالی کردنِ حالِ استمراری و جواب کوتاه!</span>", False),
    (141.05, 145.85, "تو کامنت یه کاری که الان نداری انجام می‌دی با <span class='en-inline'>I'm not</span> بنویس!", False),
]

subs_js = json.dumps(SUBS, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>Part 14 - Negative Present Continuous (Kinetic Tokens)</title>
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
#camera-rig {{ position:absolute; inset:0; transform-origin:540px 960px; will-change:transform; }}

.scene {{ position:absolute; inset:0; opacity:0; pointer-events:none; }}
#s1 {{ opacity:1; }} /* Vibrant non-empty Frame 0 */

/* Dynamic Multi-Palette Backgrounds */
.bg-red {{ background:radial-gradient(circle at 50% 42%, #FB7185 0%, #E11D48 52%, #881337 100%); }}
.bg-teal {{ background:radial-gradient(circle at 50% 40%, #2DD4BF 0%, #0D9488 52%, #134E4A 100%); }}
.bg-blue {{ background:radial-gradient(circle at 50% 40%, #60A5FA 0%, #2563EB 52%, #1E3A8A 100%); }}
.bg-slate {{ background:radial-gradient(circle at 50% 40%, #334155 0%, #1E293B 55%, #0F172A 100%); }}
.bg-purple {{ background:radial-gradient(circle at 50% 42%, #A855F7 0%, #7E22CE 52%, #3B0764 100%); }}
.bg-orange {{ background:radial-gradient(circle at 50% 42%, #FB923C 0%, #EA580C 52%, #7C2D12 100%); }}
.bg-indigo {{ background:radial-gradient(circle at 50% 42%, #818CF8 0%, #4F46E5 52%, #1E1B4B 100%); }}
.bg-amber {{ background:radial-gradient(circle at 50% 42%, #FBBF24 0%, #D97706 54%, #78350F 100%); }}
.bg-green {{ background:radial-gradient(circle at 50% 42%, #22C55E 0%, #10964F 54%, #064E29 100%); }}

/* Diverse Editorial Textures */
.tex-ripples {{ position:absolute; left:50%; top:44%; width:1500px; height:1500px; transform:translate(-50%,-50%); pointer-events:none; }}
.tex-ripples .rc {{ position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); border-radius:50%; border:5px solid rgba(255,255,255,0.16); }}
.tex-bands {{ position:absolute; inset:-200px; pointer-events:none; opacity:0.12; background:repeating-linear-gradient(-28deg, #FFFFFF 0px, #FFFFFF 46px, transparent 46px, transparent 118px); }}
.tex-halftone {{ position:absolute; inset:0; pointer-events:none; opacity:0.17; background-image:radial-gradient(#FFFFFF 3.2px, transparent 3.6px); background-size:36px 36px; }}
.tex-grid {{ position:absolute; inset:0; pointer-events:none; opacity:0.14; background-image:linear-gradient(to right, rgba(255,255,255,0.6) 1.5px, transparent 1.5px), linear-gradient(to bottom, rgba(255,255,255,0.6) 1.5px, transparent 1.5px); background-size:64px 64px; }}
.tex-rays {{ position:absolute; left:50%; top:46%; width:2400px; height:2400px; transform:translate(-50%,-50%); opacity:0.14; pointer-events:none; }}

/* Series Chrome */
.progress-track {{ position:absolute; top:0; left:0; right:0; height:12px; background:rgba(0,0,0,0.28); z-index:90; }}
#progress-fill {{ height:100%; width:0%; background:#FACC15; }}
.top-header {{ position:absolute; top:52px; left:52px; right:52px; display:flex; justify-content:space-between; align-items:center; z-index:80; }}
.pill-dark {{ background:#111827; color:#FFFFFF; font-size:30px; font-weight:800; padding:12px 30px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 rgba(0,0,0,0.38); }}
.pill-ep {{ background:#FACC15; color:#111111; font-size:30px; font-weight:900; padding:12px 30px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 rgba(0,0,0,0.38); }}

.bottom-bar {{ position:absolute; bottom:108px; left:-40px; right:-40px; height:18px; background:#FACC15; border-top:4px solid #111111; border-bottom:4px solid #111111; transform:rotate(-1.8deg); z-index:80; }}
.brand-pill {{ position:absolute; bottom:146px; left:50%; transform:translateX(-50%); z-index:82; background:#111827; color:#FFFFFF; font-family:'Andika',sans-serif; font-weight:700; font-size:28px; padding:8px 28px; border-radius:999px; border:3px solid rgba(255,255,255,0.22); direction:ltr; unicode-bidi:isolate; }}

/* Subtitles */
#sub-wrap {{ position:absolute; bottom:214px; left:48px; right:48px; height:124px; display:flex; align-items:flex-end; justify-content:center; z-index:85; pointer-events:none; }}
.sub-item {{ position:absolute; bottom:0; background:rgba(15,23,42,0.93); color:#FFFFFF; font-size:32px; font-weight:800; line-height:1.42; text-align:center; padding:13px 28px; border-radius:20px; border:3.5px solid rgba(255,255,255,0.22); box-shadow:0 10px 26px rgba(0,0,0,0.42); max-width:960px; opacity:0; }}
.sub-hi {{ color:#FACC15; }}
.en-inline {{ font-family:'Andika',sans-serif; font-weight:700; color:#FACC15; direction:ltr; unicode-bidi:isolate; display:inline-block; padding:0 6px; }}
.sub-en-only {{ font-family:'Andika',sans-serif; font-weight:700; font-size:38px; color:#FACC15; direction:ltr; unicode-bidi:isolate; display:inline-block; }}

/* Shared Primitives */
.kicker {{ position:absolute; top:162px; left:50%; transform:translateX(-50%); background:#FACC15; color:#111111; font-size:31px; font-weight:900; padding:10px 32px; border-radius:999px; border:4px solid #111111; box-shadow:0 6px 0 #111111; white-space:nowrap; }}
.headline {{ position:absolute; top:244px; left:40px; right:40px; text-align:center; font-size:58px; font-weight:900; color:#FFFFFF; line-height:1.18; text-shadow:0 6px 0 rgba(0,0,0,0.34), 0 12px 24px rgba(0,0,0,0.28); }}
.card {{ background:#FFFFFF; border:6px solid #111111; border-radius:30px; box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.32); }}
.cream-box {{ background:#FEF9C3; border:5px solid #111111; border-radius:24px; box-shadow:0 8px 0 #111111; color:#111827; font-weight:900; text-align:center; }}

.en-txt {{ font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate; display:inline-block; }}
.ltr-row {{ display:flex; align-items:center; justify-content:center; direction:ltr; unicode-bidi:isolate; }}
.sticker {{ position:absolute; object-fit:contain; filter:drop-shadow(0 20px 26px rgba(0,0,0,0.44)); }}

/* ===== LESSON 1 SIGNATURE KINETIC WORD-BLOCK TOKENS (.wblock) ===== */
.wblock {{
  display:inline-flex; align-items:center; justify-content:center;
  font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate;
  border:4.5px solid #111111; border-radius:20px;
  box-shadow:0 8px 0 #111111;
  padding:10px 24px; line-height:1.12; white-space:nowrap;
}}
.wb-subj {{ background:#111827; color:#FFFFFF; }}
.wb-be   {{ background:#38BDF8; color:#0F172A; }}
.wb-not  {{ background:#7C3AED; color:#FFFFFF; }}
.wb-neg  {{ background:#9333EA; color:#FFFFFF; }}
.wb-ing  {{ background:#FACC15; color:#111111; }}
.wb-obj  {{ background:#F1F5F9; color:#0F172A; }}
.wb-bad  {{ background:#EF4444; color:#FFFFFF; }}

.ing-hi {{
  background:#FFFFFF; color:#111111; border:3px solid #111111;
  border-radius:10px; padding:0 8px; margin-left:4px;
}}

/* Animated red strike bar */
.strike-wrap {{ position:relative; display:inline-block; }}
.strike-line {{
  position:absolute; left:-8px; right:-8px; top:52%; height:9px; border-radius:99px;
  background:#DC2626; transform:scaleX(0); transform-origin:left center;
}}

/* Quiz timer bar */
.q-timer-wrap {{
  position:absolute; left:90px; right:90px; height:24px; border-radius:999px;
  background:rgba(0,0,0,0.38); border:4px solid #111111; overflow:hidden; opacity:0;
}}
#q-timer-bar {{ width:100%; height:100%; background:#FACC15; transform-origin:left center; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
  <div class="progress-track"><div id="progress-fill"></div></div>
  <div class="top-header">
    <div class="pill-dark">پایه نهم • درس ۲</div>
    <div class="pill-ep">قسمت ۱۴</div>
  </div>

  <div id="camera-rig">

    <!-- ==================== SCENE 1: HOOK (CRIMSON RED + RIPPLES) ==================== -->
    <div id="s1" class="scene bg-red">
      <div class="tex-ripples">
        <div class="rc" style="width:480px;height:480px;"></div>
        <div class="rc" style="width:820px;height:820px;"></div>
        <div class="rc" style="width:1180px;height:1180px;"></div>
      </div>
      <div class="kicker">منفی کردنِ حالِ استمراری</div>
      <div id="s1-hl" class="headline">چطوری بگی «نداره انجام می‌ده»؟</div>

      <img id="s1-boy" class="sticker" src="assets/img/sleeping_boy.png" style="top:418px; left:46px; width:435px; height:435px;" />
      <div id="s1-b1" class="card" style="position:absolute; top:482px; left:486px; right:52px; padding:24px 24px; font-size:36px; font-weight:900; color:#111827; text-align:center;">
        «علی <span style="color:#7C3AED;">نداره</span> درس می‌خونه!»
      </div>

      <img id="s1-tv" class="sticker" src="assets/img/watching_tv.png" style="top:772px; right:44px; width:435px; height:435px;" />
      <div id="s1-b2" class="card" style="position:absolute; top:858px; left:52px; right:486px; padding:24px 24px; font-size:36px; font-weight:900; color:#111827; text-align:center;">
        «من <span style="color:#7C3AED;">ندارم</span> تلویزیون می‌بینم»
      </div>

      <!-- Playful "?" badge pops at 7.2s -->
      <div id="s1-qmark" style="position:absolute; top:662px; left:481px; width:118px; height:118px; border-radius:50%; background:#FACC15; border:6px solid #111; box-shadow:0 10px 0 #111; display:flex; align-items:center; justify-content:center; font-family:'Lalezar',sans-serif; font-size:84px; color:#111; opacity:0; z-index:5;">؟</div>

      <!-- Kinetic token preview at 10.1s -->
      <div id="s1-reveal" class="card" style="position:absolute; top:1224px; left:48px; right:48px; padding:22px 20px; text-align:center; opacity:0;">
        <div style="font-size:31px; font-weight:900; color:#E11D48; margin-bottom:14px;">فقط یه کلمه‌ی کوچولو اضافه می‌شه!</div>
        <div class="ltr-row" style="gap:12px;">
          <span class="wblock wb-subj" style="font-size:30px; padding:8px 16px;">Subject</span>
          <span class="wblock wb-be" style="font-size:30px; padding:8px 16px;">to be</span>
          <span id="s1-not-drop" class="wblock wb-not" style="font-size:32px; padding:8px 20px; opacity:0;">not</span>
          <span class="wblock wb-ing" style="font-size:30px; padding:8px 16px;">Verb+ing</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 2: KINETIC NOT INSERTION (TEAL + SPEED BANDS) ==================== -->
    <div id="s2" class="scene bg-teal">
      <div class="tex-bands"></div>
      <div class="kicker">یادآوری درس ۱ • دقیقاً با فعل to be</div>
      <div class="headline">قانون طلاییِ منفی کردن!</div>

      <!-- Lesson 1 continuity strip -->
      <div id="s2-l1" class="cream-box" style="position:absolute; top:376px; left:72px; right:72px; padding:14px 24px; font-size:32px; color:#0F766E;">
        دقیقاً مثل درس ۱: <span class="en-txt" style="color:#7C3AED;">not</span> میاد دقیقاً بعد از <span class="en-txt" style="color:#0284C7;">to be</span>!
      </div>

      <!-- KINETIC STAGE CARD: Physical tokens sliding & dropping! -->
      <div class="card" style="position:absolute; top:490px; left:44px; right:44px; height:420px; overflow:visible;">
        <!-- Mode pill top center -->
        <div id="s2-mode-pos" style="position:absolute; top:24px; left:366px; width:260px; text-align:center; background:#DCFCE7; color:#14532D; border:3.5px solid #111; border-radius:999px; padding:6px 0; font-size:30px; font-weight:900;">
          جمله‌ی مثبت ✓
        </div>
        <div id="s2-mode-neg" style="position:absolute; top:24px; left:356px; width:280px; text-align:center; background:#7C3AED; color:#FFFFFF; border:3.5px solid #111; border-radius:999px; padding:6px 0; font-size:30px; font-weight:900; opacity:0;">
          جمله‌ی منفی! ✕
        </div>

        <!-- Dashed drop guide arrow above gap -->
        <svg id="s2-drop-arrow" style="position:absolute; top:104px; left:430px; width:90px; height:90px; opacity:0;" viewBox="0 0 90 90">
          <path d="M45,6 L45,68" stroke="#7C3AED" stroke-width="8" stroke-dasharray="10 8" stroke-linecap="round"/>
          <path d="M28,54 L45,74 L62,54" fill="none" stroke="#7C3AED" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>

        <!-- PHYSICAL KINETIC TOKENS (positioned in LTR pixels inside 992px-wide card) -->
        <div id="s2-tok-ali" class="wblock wb-subj" style="position:absolute; top:210px; left:148px; width:166px; font-size:52px;">Ali</div>
        <div id="s2-tok-is" class="wblock wb-be" style="position:absolute; top:210px; left:336px; width:140px; font-size:52px;">is</div>
        <div id="s2-tok-not" class="wblock wb-not" style="position:absolute; top:210px; left:394px; width:166px; font-size:52px; opacity:0;">not</div>
        <div id="s2-tok-studying" class="wblock wb-ing" style="position:absolute; top:210px; left:498px; width:348px; font-size:50px;">
          study<span id="s2-ing-badge" class="ing-hi">ing</span>.
        </div>

        <!-- Bottom subtle LTR direction caption -->
        <div style="position:absolute; bottom:24px; left:0; right:0; text-align:center; font-size:28px; font-weight:800; color:#475569;">
          چیدمان انگلیسی: از چپ به راست <span dir="ltr" style="display:inline-block;">(→)</span>
        </div>
      </div>

      <!-- Important Retention Callout: ing stays! -->
      <div id="s2-keep" class="card" style="position:absolute; top:960px; left:58px; right:58px; padding:26px 30px; background:#FEF9C3; opacity:0;">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:10px;">
          <span style="background:#111827; color:#FACC15; font-size:28px; font-weight:900; padding:6px 22px; border-radius:999px;">نکته‌ی طلایی</span>
          <span class="wblock wb-ing" style="font-size:34px; padding:4px 18px;">study<span class="ing-hi">ing</span> ✓</span>
        </div>
        <div style="font-size:34px; font-weight:900; color:#111827; line-height:1.38;">
          حواست باشه <span class="en-txt" style="color:#B45309;">ing</span> سرِ جاش می‌مونه و اصلاً حذف نمی‌شه!
        </div>
      </div>

      <!-- Persian meaning strip -->
      <div id="s2-mean" class="card" style="position:absolute; top:1192px; left:88px; right:88px; padding:18px 26px; background:#F0FDFA; text-align:center; font-size:34px; font-weight:900; color:#115E59; opacity:0;">
        <span class="en-txt" style="color:#0F172A;">Ali is not studying.</span> &nbsp;=&nbsp; علی نداره درس می‌خونه
      </div>
    </div>

    <!-- ==================== SCENE 3: KINETIC TOKEN FUSION / CONTRACTIONS (BLUE + HALFTONE) ==================== -->
    <div id="s3" class="scene bg-blue">
      <div class="tex-halftone"></div>
      <div class="kicker">شکل کوتاه‌شده • تو کتاب و مکالمه</div>
      <div class="headline">چسبوندنِ <span class="en-txt" style="color:#FACC15;">to be</span> و <span class="en-txt" style="color:#FDE047;">not</span>!</div>

      <!-- Track 1: is + not => isn't -->
      <div id="s3-c1" class="card" style="position:absolute; top:392px; left:52px; right:52px; height:228px;">
        <div style="position:absolute; top:16px; right:26px; font-size:26px; font-weight:900; color:#0284C7;">برای یک نفر (He / She / It)</div>
        <div id="s3-t1-a" class="wblock wb-be" style="position:absolute; top:84px; left:54px; width:146px; font-size:48px;">is</div>
        <div id="s3-t1-p" style="position:absolute; top:96px; left:216px; font-size:44px; font-weight:900; color:#111;">+</div>
        <div id="s3-t1-b" class="wblock wb-not" style="position:absolute; top:84px; left:264px; width:168px; font-size:48px;">not</div>
        <div id="s3-t1-arr" style="position:absolute; top:94px; left:474px; font-size:52px; font-weight:900; color:#2563EB; opacity:0;">⟶</div>
        <div id="s3-t1-res" class="wblock wb-neg" style="position:absolute; top:82px; left:578px; width:268px; font-size:54px; opacity:0;">isn't</div>
      </div>

      <!-- Track 2: are + not => aren't -->
      <div id="s3-c2" class="card" style="position:absolute; top:654px; left:52px; right:52px; height:228px; opacity:0;">
        <div style="position:absolute; top:16px; right:26px; font-size:26px; font-weight:900; color:#DB2777;">برای چند نفر + You (We / They / You)</div>
        <div id="s3-t2-a" class="wblock wb-be" style="position:absolute; top:84px; left:54px; width:160px; font-size:48px;">are</div>
        <div id="s3-t2-p" style="position:absolute; top:96px; left:226px; font-size:44px; font-weight:900; color:#111;">+</div>
        <div id="s3-t2-b" class="wblock wb-not" style="position:absolute; top:84px; left:274px; width:168px; font-size:48px;">not</div>
        <div id="s3-t2-arr" style="position:absolute; top:94px; left:480px; font-size:52px; font-weight:900; color:#2563EB; opacity:0;">⟶</div>
        <div id="s3-t2-res" class="wblock wb-neg" style="position:absolute; top:82px; left:578px; width:286px; font-size:54px; opacity:0;">aren't</div>
      </div>

      <!-- Track 3: EXCEPTION! No amn't -> I'm not! -->
      <div id="s3-c3" class="card" style="position:absolute; top:916px; left:52px; right:52px; height:365px; background:#FEF9C3; opacity:0;">
        <div style="position:absolute; top:18px; right:24px; background:#DC2626; color:#FFF; font-size:28px; font-weight:900; padding:6px 22px; border-radius:999px; border:3px solid #111;">استثنای مهمِ امتحان!</div>
        <!-- Wrong amn't -->
        <div id="s3-amnt-bad" class="ltr-row" style="position:absolute; top:92px; left:36px; right:36px; gap:18px;">
          <span class="wblock wb-be" style="font-size:42px; padding:6px 20px;">am</span>
          <span style="font-size:40px; font-weight:900;">+</span>
          <span class="wblock wb-not" style="font-size:42px; padding:6px 20px;">not</span>
          <span style="font-size:44px; font-weight:900; color:#DC2626;">≠</span>
          <span class="wblock wb-bad" style="font-size:42px; padding:6px 22px; text-decoration:line-through; text-decoration-thickness:5px;">amn't ✕</span>
        </div>
        <!-- Correct I'm not fusion -->
        <div id="s3-imnot-row" class="ltr-row" style="position:absolute; top:216px; left:36px; right:36px; gap:16px; opacity:0;">
          <span class="wblock wb-subj" style="font-size:44px; padding:8px 22px;">I</span>
          <span style="font-size:40px; font-weight:900;">+</span>
          <span class="wblock wb-be" style="font-size:44px; padding:8px 22px;">am</span>
          <span style="font-size:46px; font-weight:900; color:#16A34A;">⟶</span>
          <span class="wblock wb-subj" style="font-size:48px; padding:8px 24px; background:#0284C7;">I'm</span>
          <span class="wblock wb-not" style="font-size:48px; padding:8px 24px;">not ✓</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 4: 3 EXAM TRAPS (SLATE + BLUEPRINT GRID) ==================== -->
    <div id="s4" class="scene bg-slate">
      <div class="tex-grid"></div>
      <div class="kicker" style="background:#FB7185; color:#111;">۳ تله‌ی معروفِ امتحان!</div>
      <div id="s4-hl" class="headline">این سه تا رو هیچ‌وقت نگو!</div>

      <!-- Trap 1: doesn't playing -->
      <div id="s4-w1" class="card" style="position:absolute; top:384px; left:54px; right:54px; padding:20px 28px; background:#FEE2E2; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:60px; height:60px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center;">۱</div>
          <div class="strike-wrap">
            <div class="en-txt" style="font-size:44px; color:#7F1D1D;">Ali <span style="background:#FCA5A5; padding:0 10px; border-radius:10px;">doesn't</span> playing.</div>
            <div id="s4-st1" class="strike-line"></div>
          </div>
        </div>
        <div style="margin-top:8px; font-size:29px; font-weight:900; color:#991B1B; text-align:center;">
          فعلِ <span class="en-txt">to be</span> داریم؛ اصلاً <span class="en-txt">don't / doesn't</span> نمیاریم!
        </div>
      </div>

      <!-- Trap 2: Ali not playing -->
      <div id="s4-w2" class="card" style="position:absolute; top:606px; left:54px; right:54px; padding:20px 28px; background:#FEE2E2; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:60px; height:60px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center;">۲</div>
          <div class="strike-wrap">
            <div class="en-txt" style="font-size:44px; color:#7F1D1D;">Ali <span style="background:#FCA5A5; padding:0 10px; border-radius:10px;">not</span> playing.</div>
            <div id="s4-st2" class="strike-line"></div>
          </div>
        </div>
        <div style="margin-top:8px; font-size:29px; font-weight:900; color:#991B1B; text-align:center;">
          <span class="en-txt">not</span> بدونِ فعلِ <span class="en-txt">to be (is)</span> تنها نمی‌ایسته!
        </div>
      </div>

      <!-- Trap 3: Ali isn't play -->
      <div id="s4-w3" class="card" style="position:absolute; top:828px; left:54px; right:54px; padding:20px 28px; background:#FEE2E2; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:60px; height:60px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center;">۳</div>
          <div class="strike-wrap">
            <div class="en-txt" style="font-size:44px; color:#7F1D1D;">Ali isn't <span style="background:#FCA5A5; padding:0 10px; border-radius:10px;">play</span>.</div>
            <div id="s4-st3" class="strike-line"></div>
          </div>
        </div>
        <div style="margin-top:8px; font-size:29px; font-weight:900; color:#991B1B; text-align:center;">
          <span class="en-txt">ing</span> آخرِ فعل یادت رفته!
        </div>
      </div>

      <!-- Correct Kinetic Winner -->
      <div id="s4-ok" class="card" style="position:absolute; top:1058px; left:54px; right:54px; padding:26px 24px; background:#DCFCE7; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <div style="width:62px; height:62px; border-radius:50%; background:#16A34A; border:4px solid #111; color:#FFF; font-size:36px; font-weight:900; display:flex; align-items:center; justify-content:center;">✓</div>
          <span class="wblock wb-subj" style="font-size:44px; padding:6px 20px;">Ali</span>
          <span id="s4-ok-neg" class="wblock wb-neg" style="font-size:44px; padding:6px 20px;">isn't</span>
          <span id="s4-ok-ing" class="wblock wb-ing" style="font-size:44px; padding:6px 20px;">play<span class="ing-hi">ing</span>.</span>
        </div>
        <div style="margin-top:12px; font-size:31px; font-weight:900; color:#14532D; text-align:center;">
          درست! هم <span class="en-txt">isn't</span> (فعل <span class="en-txt">to be + not</span>)، هم <span class="en-txt">ing</span>!
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5A: EXAMPLE 1 — I'm not watching TV (PURPLE + SUNBURST) ==================== -->
    <div id="s5a" class="scene bg-purple">
      <svg class="tex-rays" id="rays-5a" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">مثال ۱ • ضمیر I</div>
      <div class="headline">من ندارم تلویزیون می‌بینم</div>

      <img id="s5a-img" class="sticker" src="assets/img/watching_tv.png" style="top:375px; left:240px; width:580px; height:580px;" />

      <!-- Kinetic Token Stage -->
      <div id="s5a-card" class="card" style="position:absolute; top:995px; left:48px; right:48px; padding:28px 20px; opacity:0;">
        <div class="ltr-row" style="gap:12px;">
          <span id="s5a-t1" class="wblock wb-subj" style="font-size:48px; padding:8px 20px; background:#0284C7; opacity:0;">I'm</span>
          <span id="s5a-t2" class="wblock wb-not" style="font-size:48px; padding:8px 22px; opacity:0;">not</span>
          <span id="s5a-t3" class="wblock wb-ing" style="font-size:46px; padding:8px 18px; opacity:0;">watch<span class="ing-hi">ing</span></span>
          <span id="s5a-t4" class="wblock wb-obj" style="font-size:46px; padding:8px 18px; opacity:0;">TV.</span>
        </div>
      </div>
      <div id="s5a-tr" class="cream-box" style="position:absolute; top:1196px; left:88px; right:88px; padding:18px 24px; font-size:35px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">I + am + not</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#7C3AED;">I'm not</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">watching</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5B: EXAMPLE 2 — Ali isn't studying (ORANGE + RIPPLES, SLEEPING BOY!) ==================== -->
    <div id="s5b" class="scene bg-orange">
      <div class="tex-ripples">
        <div class="rc" style="width:450px;height:450px;"></div>
        <div class="rc" style="width:780px;height:780px;"></div>
        <div class="rc" style="width:1100px;height:1100px;"></div>
      </div>
      <div class="kicker">مثال ۲ • یک نفر (خوابیده!)</div>
      <div class="headline">علی نداره درس می‌خونه</div>

      <img id="s5b-img" class="sticker" src="assets/img/sleeping_boy.png" style="top:375px; left:240px; width:580px; height:580px;" />

      <div id="s5b-card" class="card" style="position:absolute; top:995px; left:48px; right:48px; padding:28px 20px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span id="s5b-t1" class="wblock wb-subj" style="font-size:52px; padding:8px 24px; opacity:0;">Ali</span>
          <span id="s5b-t2" class="wblock wb-neg" style="font-size:52px; padding:8px 24px; opacity:0;">isn't</span>
          <span id="s5b-t3" class="wblock wb-ing" style="font-size:50px; padding:8px 22px; opacity:0;">study<span class="ing-hi">ing</span>.</span>
        </div>
      </div>
      <div id="s5b-tr" class="cream-box" style="position:absolute; top:1196px; left:88px; right:88px; padding:18px 24px; font-size:35px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">Ali (He)</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#7C3AED;">is + not = isn't</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">studying</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5C: EXAMPLE 3 — They aren't playing football (INDIGO + PIZZA TEENS!) ==================== -->
    <div id="s5c" class="scene bg-indigo">
      <div class="tex-bands"></div>
      <div class="kicker">مثال ۳ • چند نفر (دارن پیتزا می‌خورن!)</div>
      <div class="headline">اونا ندارن فوتبال بازی می‌کنن</div>

      <img id="s5c-img" class="sticker" src="assets/img/eating_pizza.png" style="top:375px; left:240px; width:580px; height:580px;" />

      <div id="s5c-card" class="card" style="position:absolute; top:995px; left:42px; right:42px; padding:26px 16px; opacity:0;">
        <div class="ltr-row" style="gap:10px;">
          <span id="s5c-t1" class="wblock wb-subj" style="font-size:44px; padding:8px 18px; opacity:0;">They</span>
          <span id="s5c-t2" class="wblock wb-neg" style="font-size:44px; padding:8px 18px; opacity:0;">aren't</span>
          <span id="s5c-t3" class="wblock wb-ing" style="font-size:42px; padding:8px 16px; opacity:0;">play<span class="ing-hi">ing</span></span>
          <span id="s5c-t4" class="wblock wb-obj" style="font-size:42px; padding:8px 16px; opacity:0;">football.</span>
        </div>
      </div>
      <div id="s5c-tr" class="cream-box" style="position:absolute; top:1196px; left:72px; right:72px; padding:18px 20px; font-size:34px; opacity:0;">
        <div class="ltr-row" style="gap:12px;">
          <span class="en-txt">They</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#7C3AED;">are + not = aren't</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">playing</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: INTERACTIVE QUIZ (AMBER + SUNBURST) ==================== -->
    <div id="s6" class="scene bg-amber">
      <svg class="tex-rays" id="rays-6" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">تست سریع • نوبتِ توئه!</div>
      <div class="headline">«سارا الان نداره می‌خوابه»</div>

      <div id="q-prompt-pill" style="position:absolute; top:380px; left:360px; width:360px; text-align:center; background:#111827; color:#FACC15; font-size:36px; font-weight:900; padding:12px 0; border-radius:999px; border:4px solid #FFF; box-shadow:0 8px 0 rgba(0,0,0,0.35);">
        کدوم جمله درسته؟
      </div>

      <!-- Option 1 -->
      <div id="q-opt1" class="card" style="position:absolute; top:510px; left:62px; right:62px; padding:32px 34px; display:flex; align-items:center; justify-content:space-between; opacity:0;">
        <div style="width:68px; height:68px; border-radius:50%; background:#111827; color:#FFF; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center;">۱</div>
        <div class="en-txt" style="font-size:50px; color:#0F172A;">Sara doesn't sleeping.</div>
        <div id="q-m1" style="width:58px; height:58px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0;">✕</div>
      </div>

      <!-- Option 2 -->
      <div id="q-opt2" class="card" style="position:absolute; top:728px; left:62px; right:62px; padding:32px 34px; display:flex; align-items:center; justify-content:space-between; opacity:0;">
        <div style="width:68px; height:68px; border-radius:50%; background:#111827; color:#FFF; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center;">۲</div>
        <div class="en-txt" style="font-size:52px; color:#0F172A;">Sara isn't sleeping.</div>
        <div id="q-m2" style="width:58px; height:58px; border-radius:50%; background:#16A34A; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0;">✓</div>
      </div>

      <!-- Exact 2.00s Countdown Bar -->
      <div id="q-timer-wrap" class="q-timer-wrap" style="top:966px;">
        <div id="q-timer-bar"></div>
      </div>

      <!-- Answer explanation box -->
      <div id="q-ans" class="card" style="position:absolute; top:1045px; left:62px; right:62px; padding:26px 28px; background:#DCFCE7; text-align:center; opacity:0;">
        <div style="font-size:38px; font-weight:900; color:#14532D; margin-bottom:10px;">آفرین، شماره‌ی ۲ درسته! ✓</div>
        <div id="q-ans-sub" style="font-size:32px; font-weight:800; color:#166534;">
          <span class="en-txt" style="color:#7C3AED;">is + not = isn't</span> — اصلاً به <span class="en-txt" style="color:#DC2626;">doesn't</span> نیازی نیست!
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 7: OUTRO (EMERALD GREEN + HALFTONE) ==================== -->
    <div id="s7" class="scene bg-green">
      <div class="tex-halftone"></div>
      <div class="kicker">جمع‌بندی و قدم بعدی</div>

      <div id="s7-done" class="card" style="position:absolute; top:248px; left:96px; right:96px; padding:18px 24px; background:#FEF9C3; text-align:center; font-size:38px; font-weight:900; color:#14532D; opacity:0;">
        ✓ هم جمله‌ی مثبت بلدی، هم منفی!
      </div>

      <img id="s7-s1" class="sticker" src="assets/img/sleeping_boy.png" style="top:388px; left:88px; width:435px; height:435px;" />
      <img id="s7-s2" class="sticker" src="assets/img/eating_pizza.png" style="top:388px; right:88px; width:435px; height:435px;" />

      <div id="s7-next" class="card" style="position:absolute; top:842px; left:62px; right:62px; padding:28px 30px; text-align:center; opacity:0;">
        <div style="display:inline-block; background:#111827; color:#FACC15; font-size:30px; font-weight:900; padding:7px 26px; border-radius:999px; margin-bottom:12px;">
          قسمت ۱۵ • ویدئوی بعدی
        </div>
        <div style="font-size:44px; font-weight:900; color:#0F172A; line-height:1.3;">
          سوالی کردنِ حالِ استمراری و جواب کوتاه!
        </div>
        <div style="margin-top:8px; font-size:30px; font-weight:800; color:#0D9488;">
          با حرکتِ <span class="en-txt" style="color:#0284C7;">to be</span> به اول جمله، دقیقاً مثل درس ۱!
        </div>
      </div>

      <div id="s7-cta" class="cream-box" style="position:absolute; top:1192px; left:62px; right:62px; padding:24px 28px; font-size:35px; line-height:1.42; opacity:0;">
        یه کاری که الان نداری انجام می‌دی با <span class="en-txt" style="color:#7C3AED;">I'm not ...ing</span> بنویس!<br/>
        خودم تو کامنت‌ها چک می‌کنم
      </div>
    </div>

  </div><!-- /camera-rig -->

  <div id="sub-wrap"></div>
  <div class="brand-pill">@Prospect.pro</div>
  <div class="bottom-bar"></div>

  <audio id="voice-track" src="assets/audio/master-mix.mp3" data-start="0"></audio>
</div>

<script>
function fillRays(id) {{
  const svg = document.getElementById(id);
  let h = '';
  for (let i = 0; i < 18; i++) {{
    const a1 = (i * 20) * Math.PI / 180, a2 = (i * 20 + 9.2) * Math.PI / 180;
    h += `<polygon points="0,0 ${{(Math.cos(a1)*680).toFixed(1)}},${{(Math.sin(a1)*680).toFixed(1)}} ${{(Math.cos(a2)*680).toFixed(1)}},${{(Math.sin(a2)*680).toFixed(1)}}" fill="#FFFFFF"/>`;
  }}
  svg.innerHTML = h;
}}
fillRays('rays-5a');
fillRays('rays-6');

const DUR = {DUR:.3f};
const SUBS = {subs_js};
const subWrap = document.getElementById('sub-wrap');

const tl = gsap.timeline({{ paused: true }});

tl.to('#progress-fill', {{ width: '100%', duration: DUR, ease: 'none' }}, 0);
tl.to('#rays-5a', {{ rotation: 40, duration: 15, ease: 'none' }}, {S4_END});
tl.to('#rays-6', {{ rotation: 48, duration: 24, ease: 'none' }}, {S5C_END});

// ---- SCENE 1 (0..14.62) ----
tl.fromTo('#camera-rig', {{ scale: 1.05 }}, {{ scale: 1.0, duration: 0.7, ease: 'power2.out' }}, 0);
tl.to('#s1-boy', {{ y: -12, duration: 2.2, yoyo: true, repeat: 5, ease: 'sine.inOut' }}, 0.1);
tl.to('#s1-tv', {{ y: -12, duration: 2.0, yoyo: true, repeat: 5, ease: 'sine.inOut' }}, 0.3);
tl.to('#s1-b1', {{ scale: 1.05, backgroundColor: '#FEF9C3', duration: 0.3, yoyo: true, repeat: 1 }}, 1.2);
tl.to('#s1-b2', {{ scale: 1.05, backgroundColor: '#FEF9C3', duration: 0.3, yoyo: true, repeat: 1 }}, 4.2);
tl.fromTo('#s1-qmark', {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(2)' }}, 7.15);
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, 7.15);
tl.fromTo('#s1-reveal', {{ y: 36, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 10.05);
tl.fromTo('#s1-not-drop', {{ y: -50, scale: 0.6, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.5, ease: 'back.out(2)' }}, 12.15);

// ---- SCENE 2 (14.62..38.18) — PHYSICAL KINETIC NOT INSERTION ----
tl.to('#s1', {{ opacity: 0, duration: 0.20 }}, {S1_END} - 0.14);
tl.to('#s2', {{ opacity: 1, duration: 0.24 }}, {S1_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S1_END} - 0.06);
tl.fromTo('#s2-l1', {{ scale: 0.92, y: -14 }}, {{ scale: 1, y: 0, duration: 0.4, ease: 'back.out(1.6)' }}, 14.85);
// Positive tokens bounce left-to-right at 21.3s
tl.to(['#s2-tok-ali', '#s2-tok-is', '#s2-tok-studying'], {{ y: -16, duration: 0.26, yoyo: true, repeat: 1, stagger: 0.22 }}, 21.30);
// PHYSICAL SLIDE TO OPEN GAP at 26.5s!
tl.to('#s2-tok-ali', {{ x: -82, duration: 0.55, ease: 'power3.inOut' }}, 26.50);
tl.to('#s2-tok-is', {{ x: -92, duration: 0.55, ease: 'power3.inOut' }}, 26.50);
tl.to('#s2-tok-studying', {{ x: 78, duration: 0.62, ease: 'power3.inOut' }}, 26.50);
// Dashed arrow appears
tl.to('#s2-drop-arrow', {{ opacity: 1, duration: 0.3 }}, 27.15);
// PURPLE [not] TOKEN DROPS IN FROM ABOVE right into the gap at 28.1s!
tl.fromTo('#s2-tok-not', {{ y: -160, scale: 0.7, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.6, ease: 'back.out(1.8)' }}, 28.10);
// Flip mode pill from Positive to Negative!
tl.to('#s2-mode-pos', {{ opacity: 0, duration: 0.2 }}, 28.20);
tl.fromTo('#s2-mode-neg', {{ scale: 0.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: 'back.out(1.8)' }}, 28.30);
// Full negative sentence pulse at 32.4s
tl.to(['#s2-tok-ali', '#s2-tok-is', '#s2-tok-not', '#s2-tok-studying'], {{ scale: 1.06, duration: 0.22, yoyo: true, repeat: 1, stagger: 0.14 }}, 32.35);
// Golden "ing stays!" callout + meaning strip at 34.7s
tl.fromTo('#s2-keep', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 34.75);
tl.to('#s2-ing-badge', {{ scale: 1.2, backgroundColor: '#FACC15', duration: 0.3, yoyo: true, repeat: 1 }}, 35.40);
tl.fromTo('#s2-mean', {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.5)' }}, 36.20);

// ---- SCENE 3 (38.18..60.06) — KINETIC TOKEN FUSION / CONTRACTIONS ----
tl.to('#s2', {{ opacity: 0, duration: 0.20 }}, {S2_END} - 0.14);
tl.to('#s3', {{ opacity: 1, duration: 0.24 }}, {S2_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S2_END} - 0.06);
// Track 1: is + not slide closer & snap into isn't
tl.to('#s3-t1-p', {{ opacity: 0, scale: 0.4, duration: 0.28 }}, 43.00);
tl.to('#s3-t1-a', {{ x: 42, duration: 0.45, ease: 'power2.inOut' }}, 43.00);
tl.to('#s3-t1-b', {{ x: -8, duration: 0.45, ease: 'power2.inOut' }}, 43.00);
tl.to('#s3-t1-arr', {{ opacity: 1, duration: 0.25 }}, 43.60);
tl.fromTo('#s3-t1-res', {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(2)' }}, 44.10);
// Track 2: are + not slide closer & snap into aren't
tl.fromTo('#s3-c2', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 47.05);
tl.to('#s3-t2-p', {{ opacity: 0, scale: 0.4, duration: 0.28 }}, 48.20);
tl.to('#s3-t2-a', {{ x: 36, duration: 0.45, ease: 'power2.inOut' }}, 48.20);
tl.to('#s3-t2-b', {{ x: -8, duration: 0.45, ease: 'power2.inOut' }}, 48.20);
tl.to('#s3-t2-arr', {{ opacity: 1, duration: 0.25 }}, 48.80);
tl.fromTo('#s3-t2-res', {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(2)' }}, 49.25);
// Track 3: EXCEPTION! No amn't -> I'm not!
tl.fromTo('#s3-c3', {{ scale: 0.9, y: 34, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.5, ease: 'back.out(1.6)' }}, 52.10);
tl.to('#s3-amnt-bad', {{ x: -12, duration: 0.1, yoyo: true, repeat: 5 }}, 54.40);
tl.fromTo('#s3-imnot-row', {{ y: 24, scale: 0.88, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.5, ease: 'back.out(1.8)' }}, 56.40);

// ---- SCENE 4 (60.06..83.95) — 3 EXAM TRAPS ----
tl.to('#s3', {{ opacity: 0, duration: 0.20 }}, {S3_END} - 0.14);
tl.to('#s4', {{ opacity: 1, duration: 0.24 }}, {S3_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.05 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S3_END} - 0.06);
tl.to('#s4-hl', {{ scale: 1.04, duration: 0.3, yoyo: true, repeat: 1 }}, 61.20);
// Trap 1
tl.fromTo('#s4-w1', {{ x: 64, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 64.00);
tl.to('#s4-st1', {{ scaleX: 1, duration: 0.42, ease: 'power2.out' }}, 65.20);
// Trap 2
tl.fromTo('#s4-w2', {{ x: -64, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 70.75);
tl.to('#s4-st2', {{ scaleX: 1, duration: 0.42, ease: 'power2.out' }}, 72.10);
// Trap 3
tl.fromTo('#s4-w3', {{ x: 64, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 75.85);
tl.to('#s4-st3', {{ scaleX: 1, duration: 0.42, ease: 'power2.out' }}, 77.10);
// Winner
tl.fromTo('#s4-ok', {{ scale: 0.88, y: 26, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.6)' }}, 80.50);
tl.to(['#s4-ok-neg', '#s4-ok-ing'], {{ scale: 1.12, duration: 0.28, yoyo: true, repeat: 1, stagger: 0.24 }}, 81.90);

// ---- SCENE 5A (83.95..95.95) — KINETIC EXAMPLE 1 (I'm not watching TV.) ----
tl.to('#s4', {{ opacity: 0, duration: 0.20 }}, {S4_END} - 0.14);
tl.to('#s5a', {{ opacity: 1, duration: 0.24 }}, {S4_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S4_END} - 0.06);
tl.to('#s5a-img', {{ y: -12, duration: 2.2, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S4_END});
tl.fromTo('#s5a-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4 }}, 89.50);
tl.fromTo('#s5a-t1', {{ y: -30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.32, ease: 'back.out(1.8)' }}, 91.90);
tl.fromTo('#s5a-t2', {{ y: -50, scale: 0.7, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(2)' }}, 92.80);
tl.fromTo('#s5a-t3', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.32, ease: 'back.out(1.6)' }}, 93.60);
tl.fromTo('#s5a-t4', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.32, ease: 'back.out(1.6)' }}, 94.10);
tl.fromTo('#s5a-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: 'back.out(1.5)' }}, 94.35);

// ---- SCENE 5B (95.95..103.25) — KINETIC EXAMPLE 2 (Ali isn't studying.) ----
tl.to('#s5a', {{ opacity: 0, duration: 0.18 }}, {S5A_END} - 0.12);
tl.to('#s5b', {{ opacity: 1, duration: 0.22 }}, {S5A_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5A_END} - 0.06);
tl.to('#s5b-img', {{ y: -12, duration: 2.2, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, {S5A_END});
tl.fromTo('#s5b-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 98.40);
tl.fromTo('#s5b-t1', {{ y: -30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: 'back.out(1.8)' }}, 99.60);
tl.fromTo('#s5b-t2', {{ y: -50, scale: 0.7, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(2)' }}, 100.60);
tl.fromTo('#s5b-t3', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.32, ease: 'back.out(1.6)' }}, 101.40);
tl.fromTo('#s5b-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 101.70);

// ---- SCENE 5C (103.25..110.55) — KINETIC EXAMPLE 3 (They aren't playing football.) ----
tl.to('#s5b', {{ opacity: 0, duration: 0.18 }}, {S5B_END} - 0.12);
tl.to('#s5c', {{ opacity: 1, duration: 0.22 }}, {S5B_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5B_END} - 0.06);
tl.to('#s5c-img', {{ y: -10, duration: 2.2, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, {S5B_END});
tl.fromTo('#s5c-card', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 106.20);
tl.fromTo('#s5c-t1', {{ y: -30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: 'back.out(1.8)' }}, 107.20);
tl.fromTo('#s5c-t2', {{ y: -50, scale: 0.7, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(2)' }}, 108.00);
tl.fromTo('#s5c-t3', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: 'back.out(1.6)' }}, 108.65);
tl.fromTo('#s5c-t4', {{ x: 30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: 'back.out(1.6)' }}, 109.05);
tl.fromTo('#s5c-tr', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 109.25);

// ---- SCENE 6 QUIZ (110.55..132.85) ----
tl.to('#s5c', {{ opacity: 0, duration: 0.20 }}, {S5C_END} - 0.14);
tl.to('#s6', {{ opacity: 1, duration: 0.24 }}, {S5C_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S5C_END} - 0.06);
tl.fromTo('#q-prompt-pill', {{ scale: 0.85 }}, {{ scale: 1, duration: 0.4, ease: 'back.out(1.8)' }}, 111.0);
tl.fromTo('#q-opt1', {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 115.30);
tl.fromTo('#q-opt2', {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 117.70);

tl.to('#q-timer-wrap', {{ opacity: 1, duration: 0.14 }}, {QP_S:.3f} - 0.14);
tl.fromTo('#q-timer-bar', {{ scaleX: 1 }}, {{ scaleX: 0, duration: {(QP_E - QP_S):.3f}, ease: 'none' }}, {QP_S:.3f});
tl.to('#q-timer-wrap', {{ opacity: 0, duration: 0.16 }}, {QP_E:.3f});

tl.to('#q-opt1', {{ opacity: 0.44, duration: 0.32 }}, {QP_E:.3f});
tl.to('#q-m1', {{ opacity: 1, duration: 0.25 }}, {QP_E:.3f});
tl.to('#q-opt2', {{ backgroundColor: '#DCFCE7', scale: 1.03, duration: 0.38, ease: 'back.out(1.7)' }}, {QP_E:.3f});
tl.to('#q-m2', {{ opacity: 1, scale: 1.1, duration: 0.35, ease: 'back.out(2)' }}, {QP_E:.3f});
tl.fromTo('#q-ans', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, {QP_E:.3f} + 0.18);
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.38, ease: 'power2.out' }}, {QP_E:.3f});
tl.to('#q-ans-sub', {{ scale: 1.04, duration: 0.32, yoyo: true, repeat: 1 }}, 128.50);

// ---- SCENE 7 OUTRO (132.85..DUR) ----
tl.to('#s6', {{ opacity: 0, duration: 0.22 }}, {S6_END} - 0.14);
tl.to('#s7', {{ opacity: 1, duration: 0.26 }}, {S6_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S6_END} - 0.06);
tl.fromTo('#s7-done', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(1.7)' }}, 133.15);
tl.to('#s7-s1', {{ y: -12, duration: 2.2, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S6_END});
tl.to('#s7-s2', {{ y: -14, duration: 2.0, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S6_END} + 0.3);
tl.fromTo('#s7-next', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 136.00);
tl.fromTo('#s7-cta', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 140.50);
tl.to('#s7-cta', {{ scale: 1.03, duration: 0.35, yoyo: true, repeat: 1 }}, 143.40);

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

print("Built Part 14 kinetic composition:", f"{PROJ}/index.html", "duration:", DUR)
