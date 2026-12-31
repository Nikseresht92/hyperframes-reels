import os, json, shutil

BASE = "/working_dir/c_1ef4152708632837"
INTER = f"{BASE}/artifacts/file_generation/ttl=63d/intermediate"
RAW_IMG = f"{BASE}/user_uploaded_files/ttl=63d/tool_generated"
PROJ = f"{INTER}/reel-grammar9-l2-part13-v2"
AUDIO_DIR = f"{INTER}/audio_p13_v2"

os.makedirs(f"{PROJ}/assets/fonts", exist_ok=True)
os.makedirs(f"{PROJ}/assets/img", exist_ok=True)
os.makedirs(f"{PROJ}/assets/audio", exist_ok=True)
os.makedirs(f"{PROJ}/assets/vendor", exist_ok=True)

# Copy fonts, gsap, master audio, and 4 custom transparent PNG stickers
for f in os.listdir(f"{INTER}/reel-grammar9-l2-part12-v5/assets/fonts"):
    shutil.copy2(f"{INTER}/reel-grammar9-l2-part12-v5/assets/fonts/{f}", f"{PROJ}/assets/fonts/{f}")
shutil.copy2(f"{INTER}/part12-cover/assets/fonts/Lalezar-Regular.ttf", f"{PROJ}/assets/fonts/Lalezar-Regular.ttf")
shutil.copy2(f"{INTER}/reel-grammar9-l2-part12-v5/assets/vendor/gsap.min.js", f"{PROJ}/assets/vendor/gsap.min.js")
shutil.copy2(f"{AUDIO_DIR}/master-mix.mp3", f"{PROJ}/assets/audio/master-mix.mp3")

shutil.copy2(f"{RAW_IMG}/watermarked_img_13513010375095412615.png", f"{PROJ}/assets/img/studying_teen.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_1045508484244977546.png", f"{PROJ}/assets/img/football_boy.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_15599916378567157615.png", f"{PROJ}/assets/img/watching_tv.png")
shutil.copy2(f"{RAW_IMG}/watermarked_img_5466678945252012825.png", f"{PROJ}/assets/img/painting_sara.png")

meta = json.load(open(f"{AUDIO_DIR}/p13v2_meta.json"))
DUR = meta["total_dur"]
QP_S = meta["quiz_pause_start"]
QP_E = meta["quiz_pause_end"]

# Exact scene boundaries locked to ffmpeg silencedetect
S1_END = 12.68
S2_END = 35.30
S3_END = 55.28
S4_END = 79.66
S5A_END = 94.55
S5B_END = 101.00
S5C_END = 106.66
S6_END = 127.38

# Clean, natural, strictly LTR/RTL-safe subtitles synced to silencedetect
SUBS = [
    # Scene 1 (0.12..12.54)
    (0.12, 2.35, "فرض کن الان می‌خوای به انگلیسی بگی «من دارم درس می‌خونم»", False),
    (2.35, 4.45, "یا «علی داره فوتبال بازی می‌کنه»...", False),
    (4.70, 5.75, "از کجا باید شروع کنی؟", False),
    (5.95, 8.90, "خیلی‌ها فکر می‌کنن ساختنِ جمله‌ی حالِ استمراری سخته", False),
    (9.15, 12.55, "اما کلش با یه نقشه‌ی ساده و <span class='sub-hi'>دو تا تیکه‌ی اصلیه!</span>", False),

    # Scene 2 (12.84..35.14)
    (12.84, 16.50, "هر جمله از <span class='sub-hi'>چپ به راست</span> با <span class='sub-hi'>فاعل</span> شروع می‌شه؛", False),
    (16.75, 20.20, "یعنی کسی که کار رو انجام می‌ده، مثل من یا علی!", False),
    (20.75, 22.65, "بعد از فاعل فقط دو تا تیکه لازم داری:", False),
    (23.00, 26.05, "تیکه اول: همون فعل‌های <span class='en-inline'>to be</span> درس اوله!", False),
    (26.30, 29.60, "یعنی <span class='en-inline'>am / is / are</span> که با فاعلِ جمله‌ت ست می‌شن", False),
    (30.20, 35.15, "تیکه دوم: خودِ <span class='sub-hi'>فعل</span> (همون کار) + <span class='en-inline'>ing</span> برای معنیِ همین الان!", False),

    # Scene 3 (35.46..55.10)
    (35.46, 39.05, "کدوم فاعل با کدوم فعلِ <span class='en-inline'>to be</span> میاد؟ یادته تو درس ۱ گفتیم؟", False),
    (39.40, 42.00, "ضمیر <span class='en-inline'>I</span> همیشه فقط با <span class='en-inline'>am</span> میاد", False),
    (42.45, 47.65, "برای یک نفر مثل <span class='en-inline'>he / she / it</span> یا سارا: <span class='en-inline'>is</span>", False),
    (48.10, 50.60, "برای چند نفر مثل <span class='en-inline'>we / they</span>...", False),
    (50.80, 55.12, "و برای <span class='en-inline'>you</span> (چه یه نفر چه چند نفر): همیشه <span class='en-inline'>are</span>!", False),

    # Scene 4 (55.44..79.48)
    (55.44, 58.00, "اما یه تله‌ی خیلی معروف تو امتحان هست!", False),
    (58.25, 61.30, "هیچ‌وقت نگو <span class='en-inline'>Ali playing football</span>", False),
    (61.30, 64.60, "چون فعلِ <span class='en-inline'>ing</span> دار تنها نمی‌تونه وایسه و <span class='en-inline'>to be</span> می‌خواد!", False),
    (64.95, 69.45, "برعکسش هم غلطه: <span class='en-inline'>Ali is play football</span> چون <span class='en-inline'>ing</span> جا افتاده!", False),
    (69.65, 73.20, "هر دو تیکه با هم: <span class='en-inline'>Ali is playing football</span>", False),
    (73.40, 79.50, "تو کتاب ممکنه <span class='en-inline'>He's playing</span> ببینی؛ نترس، همون <span class='en-inline'>is</span> کوتاه‌شده‌ست!", False),

    # Scene 5A (79.82..94.33)
    (79.82, 85.65, "بیا ساختار <span class='en-inline'>to be + ing</span> رو روی سه مثالِ مختلف تمرین کنیم!", False),
    (86.00, 88.00, "اولی: من دارم انگلیسی می‌خونم", False),
    (88.30, 92.60, "فاعل <span class='en-inline'>I</span>، فعل <span class='en-inline'>to be</span> می‌شه <span class='en-inline'>am</span>، فعل هم <span class='en-inline'>study + ing</span>:", False),
    (92.95, 94.40, "I am studying English.", True),

    # Scene 5B (94.78..100.56)
    (94.75, 96.75, "دومی: سارا داره نقاشی می‌کشه", False),
    (97.20, 98.70, "سارا یه نفره، پس می‌شه:", False),
    (98.90, 100.65, "Sara is painting a picture.", True),

    # Scene 5C (101.38..106.48)
    (101.35, 103.50, "سومی: اونا دارن تلویزیون می‌بینن", False),
    (103.75, 106.55, "They are watching TV.", True),

    # Scene 6 Quiz Q (106.83..115.86)
    (106.80, 110.20, "نوبتِ توئه! «ما داریم کتاب می‌خونیم» کدوم درسته؟", False),
    (110.20, 112.80, "۱: <span class='en-inline'>We reading a book.</span>", False),
    (113.50, 114.80, "۲: <span class='en-inline'>We are reading a book.</span>", False),
    (115.00, 117.75, "دو ثانیه وقت داری!", False),

    # Scene 6 Quiz A (117.85..127.11)
    (117.85, 119.90, "آفرین، <span class='sub-hi'>شماره‌ی ۲</span> درسته!", False),
    (120.20, 122.15, "We are reading a book.", True),
    (122.35, 127.15, "برای ضمیر <span class='en-inline'>We</span> حتماً فعل <span class='en-inline'>to be</span> یعنی <span class='en-inline'>are</span> لازمه + <span class='en-inline'>reading</span>!", False),

    # Scene 7 Outro (127.62..142.56)
    (127.60, 130.60, "حالا دیگه ساختنِ جمله‌ی مثبت رو کاملاً بلدی!", False),
    (130.95, 137.00, "قسمت بعدی: <span class='sub-hi'>منفی و سوالی کردنش</span>، دقیقاً مثل درس ۱ با همین <span class='en-inline'>to be</span>!", False),
    (137.50, 142.65, "الان تو کامنت یه جمله با <span class='en-inline'>I am ...ing</span> بنویس، خودم چک می‌کنم!", False),
]

subs_js = json.dumps(SUBS, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>Part 13 v2 - Building Positive Present Continuous</title>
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
#s1 {{ opacity:1; }} /* Non-empty vibrant Frame 0 */

/* Bold Editorial Backgrounds */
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
.headline {{ position:absolute; top:246px; left:44px; right:44px; text-align:center; font-size:62px; font-weight:900; color:#FFFFFF; line-height:1.18; text-shadow:0 6px 0 rgba(0,0,0,0.34), 0 12px 24px rgba(0,0,0,0.28); }}
.card {{ background:#FFFFFF; border:6px solid #111111; border-radius:30px; box-shadow:0 12px 0 #111111, 0 22px 36px rgba(0,0,0,0.32); }}
.cream-box {{ background:#FEF9C3; border:5px solid #111111; border-radius:24px; box-shadow:0 8px 0 #111111; color:#111827; font-weight:900; text-align:center; }}

.en-txt {{ font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate; display:inline-block; }}
.ltr-row {{ display:flex; align-items:center; justify-content:center; direction:ltr; unicode-bidi:isolate; }}
.tok-subj {{ background:#111827; color:#FFFFFF; border:4px solid #111111; border-radius:18px; padding:8px 22px; font-weight:900; display:inline-flex; flex-direction:column; align-items:center; line-height:1.15; }}
.tok-aux {{ background:#38BDF8; color:#0F172A; border:4px solid #111111; border-radius:18px; padding:6px 20px; font-family:'Andika',sans-serif; font-weight:700; display:inline-flex; flex-direction:column; align-items:center; line-height:1.15; }}
.tok-ing {{ background:#FACC15; color:#111111; border:4px solid #111111; border-radius:18px; padding:6px 18px; font-family:'Andika',sans-serif; font-weight:700; display:inline-flex; flex-direction:column; align-items:center; line-height:1.15; }}
.tok-sub-lbl {{ font-family:'Vazirmatn',sans-serif; font-size:22px; font-weight:800; opacity:0.92; margin-top:2px; }}

.sticker {{ position:absolute; object-fit:contain; filter:drop-shadow(0 20px 26px rgba(0,0,0,0.44)); }}

/* Animated red strike bar for Scene 4 */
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
    <div class="pill-ep">قسمت ۱۳</div>
  </div>

  <div id="camera-rig">

    <!-- ==================== SCENE 1: HOOK (CRIMSON RED + RIPPLES) ==================== -->
    <div id="s1" class="scene bg-red">
      <div class="tex-ripples">
        <div class="rc" style="width:480px;height:480px;"></div>
        <div class="rc" style="width:820px;height:820px;"></div>
        <div class="rc" style="width:1180px;height:1180px;"></div>
      </div>
      <div class="kicker">ساختنِ حالِ استمراری</div>
      <div id="s1-hl" class="headline">از کجا شروع کنی؟</div>

      <img id="s1-girl" class="sticker" src="assets/img/studying_teen.png" style="top:420px; left:48px; width:435px; height:435px;" />
      <div id="s1-b1" class="card" style="position:absolute; top:476px; left:485px; right:52px; padding:24px 26px; font-size:38px; font-weight:900; color:#111827; text-align:center;">
        «من دارم درس می‌خونم»
      </div>

      <img id="s1-boy" class="sticker" src="assets/img/football_boy.png" style="top:772px; right:46px; width:435px; height:435px;" />
      <div id="s1-b2" class="card" style="position:absolute; top:858px; left:52px; right:488px; padding:24px 26px; font-size:38px; font-weight:900; color:#111827; text-align:center;">
        «علی داره فوتبال بازی می‌کنه»
      </div>

      <!-- Dynamic "?" pop at 4.75s so there is ZERO dead air! -->
      <div id="s1-qmark" style="position:absolute; top:662px; left:481px; width:118px; height:118px; border-radius:50%; background:#FACC15; border:6px solid #111; box-shadow:0 10px 0 #111; display:flex; align-items:center; justify-content:center; font-family:'Lalezar',sans-serif; font-size:84px; color:#111; opacity:0; z-index:5;">؟</div>

      <!-- Strict LTR preview card at 9.15s -->
      <div id="s1-reveal" class="card" style="position:absolute; top:1230px; left:56px; right:56px; padding:24px 26px; text-align:center; opacity:0;">
        <div style="font-size:33px; font-weight:900; color:#E11D48; margin-bottom:12px;">یه نقشه‌ی ساده • از چپ به راست <span dir="ltr" style="display:inline-block;">(→)</span></div>
        <div class="ltr-row" style="gap:12px; font-size:36px;">
          <span class="tok-subj" style="font-size:32px; padding:8px 18px;">فاعل</span>
          <span style="font-weight:900; color:#111;">+</span>
          <span class="tok-aux" style="font-size:34px; padding:8px 18px;">to be</span>
          <span style="font-weight:900; color:#111;">+</span>
          <span class="tok-ing" style="font-size:34px; padding:8px 18px;">Verb + ing</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 2: PREREQ + LESSON 1 TO BE + STRICT LTR FORMULA (TEAL) ==================== -->
    <div id="s2" class="scene bg-teal">
      <div class="tex-bands"></div>
      <div class="kicker">نقشه‌ی جمله • از چپ به راست</div>
      <div class="headline">فاعل + ۲ تیکه‌ی اصلی!</div>

      <!-- STRICT LTR 3-Brick Formula (Visible right at start of S2!) -->
      <div id="s2-formula" class="card" style="position:absolute; top:385px; left:48px; right:48px; padding:24px 20px; text-align:center;">
        <div style="font-size:27px; font-weight:900; color:#0F766E; margin-bottom:14px;">جهت نوشتن انگلیسی: از چپ به راست <span dir="ltr" style="display:inline-block;">(→)</span></div>
        <div class="ltr-row" style="gap:12px;">
          <div id="s2-br1" class="tok-subj" style="font-size:34px;">
            <span>Subject</span>
            <span class="tok-sub-lbl">فاعل</span>
          </div>
          <span style="font-size:40px; font-weight:900; color:#111;">+</span>
          <div id="s2-br2" class="tok-aux" style="font-size:34px;">
            <span>to be</span>
            <span class="tok-sub-lbl" style="font-family:'Andika',sans-serif;">am / is / are</span>
          </div>
          <span style="font-size:40px; font-weight:900; color:#111;">+</span>
          <div id="s2-br3" class="tok-ing" style="font-size:34px;">
            <span>Verb + ing</span>
            <span class="tok-sub-lbl">فعل + ing</span>
          </div>
        </div>
      </div>

      <!-- Prerequisite Mini-Card: What is Subject? -->
      <div id="s2-p0" class="card" style="position:absolute; top:640px; left:58px; right:58px; padding:22px 28px; background:#F8FAFC; opacity:0;">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:8px;">
          <span style="background:#111827; color:#FACC15; font-size:28px; font-weight:900; padding:6px 22px; border-radius:999px;">شروع جمله • فاعل</span>
          <span class="en-txt" style="font-size:34px; color:#0F172A;">I, Ali, Sara, They</span>
        </div>
        <div style="font-size:33px; font-weight:800; color:#1E293B; line-height:1.35;">
          فاعل یعنی <span style="color:#0D9488; font-weight:900;">کسی که کار رو انجام می‌ده</span>!
        </div>
      </div>

      <!-- Piece 1: Lesson 1 to be -->
      <div id="s2-p1" class="card" style="position:absolute; top:855px; left:58px; right:58px; padding:24px 28px; opacity:0;">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:10px;">
          <span style="background:#0284C7; color:#FFF; font-size:28px; font-weight:900; padding:6px 22px; border-radius:999px;">تیکه‌ی ۱ • یادآوری درس ۱</span>
          <span class="en-txt" style="font-size:36px; background:#38BDF8; border:3.5px solid #111; border-radius:14px; padding:3px 16px; color:#0F172A;">to be: am / is / are</span>
        </div>
        <div style="font-size:33px; font-weight:800; color:#1E293B; line-height:1.38;">
          همون فعل‌های <span class="en-txt" style="color:#0369A1;">to be</span> درس اول که با <span style="color:#0284C7;">فاعل</span> ست می‌شن!
        </div>
      </div>

      <!-- Piece 2: Verb + ing -->
      <div id="s2-p2" class="card" style="position:absolute; top:1100px; left:58px; right:58px; padding:24px 28px; opacity:0;">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:10px;">
          <span style="background:#CA8A04; color:#FFF; font-size:28px; font-weight:900; padding:6px 22px; border-radius:999px;">تیکه‌ی ۲ • فعل + ing</span>
          <span class="en-txt" style="font-size:36px; background:#FACC15; border:3.5px solid #111; border-radius:14px; padding:3px 16px; color:#111;">play → playing</span>
        </div>
        <div style="font-size:33px; font-weight:800; color:#1E293B; line-height:1.38;">
          خودِ <span style="color:#B45309;">فعل (کار)</span> + <span class="en-txt">ing</span> تا معنیِ <span style="color:#B45309;">همین الان</span> بده!
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 3: TO BE + PRONOUNS (ROYAL BLUE + HALFTONE) ==================== -->
    <div id="s3" class="scene bg-blue">
      <div class="tex-halftone"></div>
      <div class="kicker">یادآوری درس ۱ • فعل‌های to be</div>
      <div class="headline">کدوم فاعل با کدوم <span class="en-txt" style="color:#FACC15;">to be</span> میاد؟</div>

      <!-- Lesson 1 bridge pill visible right at S3 start (ZERO empty screen!) -->
      <div id="s3-bridge" class="cream-box" style="position:absolute; top:376px; left:110px; right:110px; padding:14px 24px; font-size:32px; color:#1E3A8A;">
        دقیقاً همون تطبیقِ ضمیر و <span class="en-txt" style="color:#1D4ED8;">to be</span> درس اول!
      </div>

      <!-- Row 1: I -> am -->
      <div id="s3-r1" class="card" style="position:absolute; top:486px; left:60px; right:60px; padding:24px 32px; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div class="en-txt" style="font-size:56px; color:#1E3A8A;">I</div>
          <div style="font-size:48px; font-weight:900; color:#2563EB;">⟶</div>
          <div class="en-txt" style="font-size:54px; background:#FACC15; border:4px solid #111; border-radius:18px; padding:4px 34px; color:#111;">am</div>
        </div>
        <div style="margin-top:8px; font-size:31px; font-weight:800; color:#334155; text-align:center;">
          ضمیرِ «من» — همیشه فقط با <span class="en-txt" style="color:#B45309;">am</span>
        </div>
      </div>

      <!-- Row 2: He/She/It -> is -->
      <div id="s3-r2" class="card" style="position:absolute; top:736px; left:60px; right:60px; padding:24px 32px; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div class="en-txt" style="font-size:48px; color:#0F766E;">He / She / It</div>
          <div style="font-size:48px; font-weight:900; color:#0D9488;">⟶</div>
          <div id="s3-is-pill" class="en-txt" style="font-size:54px; background:#34D399; border:4px solid #111; border-radius:18px; padding:4px 38px; color:#064E3B;">is</div>
        </div>
        <div style="margin-top:8px; font-size:31px; font-weight:800; color:#334155; text-align:center;">
          یک نفر یا یک چیز (مثل <span class="en-txt">Ali, Sara</span>)
        </div>
      </div>

      <!-- Row 3: We/They/You -> are -->
      <div id="s3-r3" class="card" style="position:absolute; top:986px; left:60px; right:60px; padding:24px 32px; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div class="en-txt" style="font-size:46px; color:#9D174D;">
            We / They / <span id="s3-you-hl" style="background:#FCE7F3; border:3px solid #DB2777; border-radius:12px; padding:0 10px; color:#9D174D;">You</span>
          </div>
          <div style="font-size:48px; font-weight:900; color:#DB2777;">⟶</div>
          <div class="en-txt" style="font-size:54px; background:#F472B6; border:4px solid #111; border-radius:18px; padding:4px 30px; color:#111;">are</div>
        </div>
        <div style="margin-top:8px; font-size:31px; font-weight:800; color:#334155; text-align:center;">
          چند نفر + <span class="en-txt" style="color:#BE185D;">You</span> (چه یه نفر، چه چند نفر!)
        </div>
      </div>

      <!-- Complete Quick Rule INCLUDING You! -->
      <div id="s3-sum" class="cream-box" style="position:absolute; top:1252px; left:54px; right:54px; padding:18px 20px; font-size:30px; opacity:0;">
        رمز سریع: من ← <span class="en-txt">am</span> &nbsp;|&nbsp; یه نفر ← <span class="en-txt">is</span> &nbsp;|&nbsp; چند نفر و <span class="en-txt" style="color:#BE185D;">You</span> ← <span class="en-txt">are</span>
      </div>
    </div>

    <!-- ==================== SCENE 4: EXAM TRAP + CONTRACTIONS (SLATE + BLUEPRINT GRID) ==================== -->
    <div id="s4" class="scene bg-slate">
      <div class="tex-grid"></div>
      <div class="kicker" style="background:#FB7185; color:#111;">تله‌ی معروفِ امتحان!</div>
      <div id="s4-hl" class="headline">این دو تا رو هیچ‌وقت نگو!</div>

      <!-- Wrong 1 (Animated strike-through!) -->
      <div id="s4-w1" class="card" style="position:absolute; top:388px; left:58px; right:58px; padding:24px 30px; background:#FEE2E2; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:64px; height:64px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:36px; font-weight:900; display:flex; align-items:center; justify-content:center;">✕</div>
          <div class="strike-wrap">
            <div class="en-txt" style="font-size:45px; color:#7F1D1D;">Ali playing football.</div>
            <div id="s4-st1" class="strike-line"></div>
          </div>
        </div>
        <div id="s4-w1-cap" style="margin-top:10px; font-size:31px; font-weight:900; color:#991B1B; text-align:center;">
          غلطه! فعلِ <span class="en-txt">to be (is)</span> جا افتاده؛ <span class="en-txt">ing</span> تنها نمی‌ایسته!
        </div>
      </div>

      <!-- Wrong 2 (Animated strike-through!) -->
      <div id="s4-w2" class="card" style="position:absolute; top:620px; left:58px; right:58px; padding:24px 30px; background:#FEE2E2; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:64px; height:64px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:36px; font-weight:900; display:flex; align-items:center; justify-content:center;">✕</div>
          <div class="strike-wrap">
            <div class="en-txt" style="font-size:45px; color:#7F1D1D;">Ali is play football.</div>
            <div id="s4-st2" class="strike-line"></div>
          </div>
        </div>
        <div style="margin-top:10px; font-size:31px; font-weight:900; color:#991B1B; text-align:center;">
          غلطه! <span class="en-txt">ing</span> آخرِ فعل جا افتاده!
        </div>
      </div>

      <!-- Correct -->
      <div id="s4-ok" class="card" style="position:absolute; top:854px; left:58px; right:58px; padding:26px 30px; background:#DCFCE7; opacity:0;">
        <div class="ltr-row" style="justify-content:space-between;">
          <div style="width:68px; height:68px; border-radius:50%; background:#16A34A; border:4px solid #111; color:#FFF; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center;">✓</div>
          <div class="en-txt" style="font-size:48px; color:#052E16;">
            Ali <span id="s4-ok-is" class="tok-aux" style="font-size:44px; padding:2px 14px;">is</span> play<span id="s4-ok-ing" class="tok-ing" style="font-size:44px; padding:0 10px;">ing</span> football.
          </div>
        </div>
        <div style="margin-top:12px; font-size:32px; font-weight:900; color:#14532D; text-align:center;">
          درست! هر دو تا تیکه با هم: <span class="en-txt">to be (is)</span> + <span class="en-txt">ing</span>!
        </div>
      </div>

      <!-- Contractions Textbook Note (73.4s) -->
      <div id="s4-short" class="cream-box" style="position:absolute; top:1120px; left:58px; right:58px; padding:22px 26px; opacity:0;">
        <div style="font-size:30px; font-weight:900; color:#B45309; margin-bottom:8px;">نکته‌ی کتابِ درسی • شکل کوتاه‌شده:</div>
        <div class="ltr-row" style="gap:16px; font-size:38px; color:#0F172A;">
          <span class="en-txt" style="background:#FFF; border:3px solid #111; border-radius:12px; padding:2px 14px; color:#0284C7;">He's playing</span>
          <span style="font-weight:900;">=</span>
          <span class="en-txt">He <b>is</b> playing</span>
        </div>
        <div style="margin-top:8px; font-size:27px; font-weight:800; color:#475569;">
          (مثل <span class="en-txt">I'm = I am</span> و <span class="en-txt">They're = They are</span> — حذف نشده، فقط کوتاه شده!)
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5A: EXAMPLE 1 — I (PURPLE + SUNBURST) ==================== -->
    <div id="s5a" class="scene bg-purple">
      <svg class="tex-rays" id="rays-5a" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">تمرین روی مثال ۱ • ضمیر I</div>
      <div class="headline">من دارم انگلیسی می‌خونم</div>

      <img id="s5a-img" class="sticker" src="assets/img/studying_teen.png" style="top:375px; left:240px; width:590px; height:590px;" />

      <!-- Step-by-step LTR Sentence Card -->
      <div id="s5a-card" class="card" style="position:absolute; top:1005px; left:56px; right:56px; padding:32px 26px; text-align:center; opacity:0;">
        <div class="ltr-row" style="gap:12px; font-size:62px; color:#0F172A; line-height:1.2;">
          <span id="s5a-w1" class="en-txt" style="opacity:0;">I</span>
          <span id="s5a-w2" class="tok-aux" style="font-size:54px; padding:2px 16px; opacity:0;">am</span>
          <span id="s5a-w3" class="en-txt" style="opacity:0;">study<span class="tok-ing" style="font-size:54px; padding:0 10px; margin-left:3px;">ing</span></span>
          <span id="s5a-w4" class="en-txt" style="opacity:0;">English.</span>
        </div>
      </div>
      <!-- STRICT LTR Breakdown Box -->
      <div id="s5a-tr" class="cream-box" style="position:absolute; top:1202px; left:96px; right:96px; padding:20px 26px; font-size:38px; opacity:0;">
        <div class="ltr-row" style="gap:14px;">
          <span class="en-txt">I</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#0284C7;">am</span>
          <span>+</span>
          <span class="en-txt">study</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">ing</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5B: EXAMPLE 2 — SARA/SHE (ORANGE + RIPPLES, NEW STICKER!) ==================== -->
    <div id="s5b" class="scene bg-orange">
      <div class="tex-ripples">
        <div class="rc" style="width:450px;height:450px;"></div>
        <div class="rc" style="width:780px;height:780px;"></div>
        <div class="rc" style="width:1100px;height:1100px;"></div>
      </div>
      <div class="kicker">تمرین روی مثال ۲ • یک نفر (She)</div>
      <div class="headline">سارا داره نقاشی می‌کشه</div>

      <img id="s5b-img" class="sticker" src="assets/img/painting_sara.png" style="top:375px; left:240px; width:590px; height:590px;" />

      <div id="s5b-card" class="card" style="position:absolute; top:1005px; left:52px; right:52px; padding:32px 22px; text-align:center; opacity:0;">
        <div class="ltr-row" style="gap:10px; font-size:56px; color:#0F172A; line-height:1.2;">
          <span class="en-txt">Sara</span>
          <span class="tok-aux" style="font-size:50px; padding:2px 14px;">is</span>
          <span class="en-txt">paint<span class="tok-ing" style="font-size:50px; padding:0 10px; margin-left:3px;">ing</span></span>
          <span class="en-txt">a picture.</span>
        </div>
      </div>
      <div id="s5b-tr" class="cream-box" style="position:absolute; top:1202px; left:90px; right:90px; padding:20px 24px; font-size:36px; opacity:0;">
        <div class="ltr-row" style="gap:12px;">
          <span class="en-txt">Sara (She)</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#0284C7;">is</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">painting</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5C: EXAMPLE 3 — THEY (INDIGO + SPEED BANDS) ==================== -->
    <div id="s5c" class="scene bg-indigo">
      <div class="tex-bands"></div>
      <div class="kicker">تمرین روی مثال ۳ • چند نفر (They)</div>
      <div class="headline">اونا دارن تلویزیون می‌بینن</div>

      <img id="s5c-img" class="sticker" src="assets/img/watching_tv.png" style="top:375px; left:230px; width:610px; height:610px;" />

      <div id="s5c-card" class="card" style="position:absolute; top:1005px; left:56px; right:56px; padding:32px 26px; text-align:center; opacity:0;">
        <div class="ltr-row" style="gap:12px; font-size:58px; color:#0F172A; line-height:1.2;">
          <span class="en-txt">They</span>
          <span class="tok-aux" style="font-size:52px; padding:2px 14px;">are</span>
          <span class="en-txt">watch<span class="tok-ing" style="font-size:52px; padding:0 10px; margin-left:3px;">ing</span></span>
          <span class="en-txt">TV.</span>
        </div>
      </div>
      <div id="s5c-tr" class="cream-box" style="position:absolute; top:1202px; left:96px; right:96px; padding:20px 24px; font-size:36px; opacity:0;">
        <div class="ltr-row" style="gap:12px;">
          <span class="en-txt">They</span>
          <span>⟶</span>
          <span class="en-txt" style="color:#0284C7;">are</span>
          <span>+</span>
          <span class="en-txt" style="color:#B45309;">watching</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: INTERACTIVE QUIZ (AMBER + SUNBURST) ==================== -->
    <div id="s6" class="scene bg-amber">
      <svg class="tex-rays" id="rays-6" viewBox="-500 -500 1000 1000"></svg>
      <div class="kicker">تست سریع • نوبتِ توئه!</div>
      <div class="headline">«ما داریم کتاب می‌خونیم»</div>

      <div id="q-prompt-pill" style="position:absolute; top:380px; left:50%; transform:translateX(-50%); background:#111827; color:#FACC15; font-size:38px; font-weight:900; padding:12px 40px; border-radius:999px; border:4px solid #FFF; box-shadow:0 8px 0 rgba(0,0,0,0.35); white-space:nowrap;">
        کدوم جمله درسته؟
      </div>

      <!-- Option 1 -->
      <div id="q-opt1" class="card" style="position:absolute; top:510px; left:66px; right:66px; padding:32px 34px; display:flex; align-items:center; justify-content:space-between; opacity:0;">
        <div style="width:68px; height:68px; border-radius:50%; background:#111827; color:#FFF; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center;">۱</div>
        <div class="en-txt" style="font-size:54px; color:#0F172A;">We reading a book.</div>
        <div id="q-m1" style="width:58px; height:58px; border-radius:50%; background:#DC2626; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0;">✕</div>
      </div>

      <!-- Option 2 -->
      <div id="q-opt2" class="card" style="position:absolute; top:728px; left:66px; right:66px; padding:32px 34px; display:flex; align-items:center; justify-content:space-between; opacity:0;">
        <div style="width:68px; height:68px; border-radius:50%; background:#111827; color:#FFF; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center;">۲</div>
        <div class="en-txt" style="font-size:52px; color:#0F172A;">We are reading a book.</div>
        <div id="q-m2" style="width:58px; height:58px; border-radius:50%; background:#16A34A; border:4px solid #111; color:#FFF; font-size:34px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0;">✓</div>
      </div>

      <!-- Exact 2.00s Countdown Bar -->
      <div id="q-timer-wrap" class="q-timer-wrap" style="top:966px;">
        <div id="q-timer-bar"></div>
      </div>

      <!-- Answer explanation box -->
      <div id="q-ans" class="card" style="position:absolute; top:1045px; left:66px; right:66px; padding:28px 30px; background:#DCFCE7; text-align:center; opacity:0;">
        <div style="font-size:40px; font-weight:900; color:#14532D; margin-bottom:10px;">آفرین، شماره‌ی ۲ درسته! ✓</div>
        <div id="q-ans-sub" style="font-size:33px; font-weight:800; color:#166534;">
          ضمیر <span class="en-txt">We</span> حتماً فعل <span class="en-txt" style="color:#0369A1;">to be (are)</span> می‌خواد + <span class="en-txt">reading</span>!
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 7: OUTRO (EMERALD GREEN + HALFTONE) ==================== -->
    <div id="s7" class="scene bg-green">
      <div class="tex-halftone"></div>
      <div class="kicker">جمع‌بندی و قدم بعدی</div>

      <div id="s7-done" class="card" style="position:absolute; top:250px; left:110px; right:110px; padding:18px 28px; background:#FEF9C3; text-align:center; font-size:40px; font-weight:900; color:#14532D; opacity:0;">
        ✓ ساختنِ جمله‌ی مثبت = کامل یاد گرفتی!
      </div>

      <!-- Fresh pair of stickers (NOT repeating studying_teen for 3rd time!) -->
      <img id="s7-s1" class="sticker" src="assets/img/painting_sara.png" style="top:388px; left:95px; width:430px; height:430px;" />
      <img id="s7-s2" class="sticker" src="assets/img/football_boy.png" style="top:388px; right:95px; width:430px; height:430px;" />

      <div id="s7-next" class="card" style="position:absolute; top:842px; left:66px; right:66px; padding:28px 32px; text-align:center; opacity:0;">
        <div style="display:inline-block; background:#111827; color:#FACC15; font-size:30px; font-weight:900; padding:7px 26px; border-radius:999px; margin-bottom:12px;">
          قسمت ۱۴ • ویدئوی بعدی
        </div>
        <div style="font-size:46px; font-weight:900; color:#0F172A; line-height:1.3;">
          منفی و سوالی کردنِ حالِ استمراری!
        </div>
        <div style="margin-top:8px; font-size:30px; font-weight:800; color:#0D9488;">
          دقیقاً مثل درس ۱، با همین فعل‌های <span class="en-txt" style="color:#0369A1;">to be</span>!
        </div>
      </div>

      <div id="s7-cta" class="cream-box" style="position:absolute; top:1192px; left:66px; right:66px; padding:24px 30px; font-size:36px; line-height:1.42; opacity:0;">
        الان تو کامنت یه جمله با <span class="en-txt" style="color:#15803D;">I am ...ing</span> بنویس!<br/>
        خودم همه‌شونو چک می‌کنم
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
tl.to('#rays-5a', {{ rotation: 40, duration: 16, ease: 'none' }}, {S4_END});
tl.to('#rays-6', {{ rotation: 48, duration: 22, ease: 'none' }}, {S5C_END});

// ---- SCENE 1 (0..12.68) — ZERO DEAD AIR! ----
tl.fromTo('#camera-rig', {{ scale: 1.05 }}, {{ scale: 1.0, duration: 0.7, ease: 'power2.out' }}, 0);
tl.to('#s1-girl', {{ y: -12, duration: 2.2, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, 0.1);
tl.to('#s1-boy', {{ y: -14, duration: 2.0, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, 0.3);
// Beat 1: highlight girl bubble at 0.9s
tl.to('#s1-b1', {{ scale: 1.05, backgroundColor: '#FEF9C3', duration: 0.3, yoyo: true, repeat: 1 }}, 0.95);
// Beat 2: highlight boy bubble at 2.4s
tl.to('#s1-b2', {{ scale: 1.05, backgroundColor: '#FEF9C3', duration: 0.3, yoyo: true, repeat: 1 }}, 2.40);
// Beat 3: pop giant "?" at 4.7s with punch zoom
tl.fromTo('#s1-qmark', {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(2)' }}, 4.70);
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, 4.70);
// Beat 4: gentle shake/pulse on headline at 6.5s
tl.to('#s1-hl', {{ scale: 1.04, duration: 0.35, yoyo: true, repeat: 1 }}, 6.40);
// Beat 5: reveal strict LTR map at 9.15s
tl.fromTo('#s1-reveal', {{ y: 36, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.5, ease: 'back.out(1.6)' }}, 9.15);

// ---- SCENE 2 (12.68..35.30) — PREREQ + LESSON 1 TO BE + LTR BRICKS ----
tl.to('#s1', {{ opacity: 0, duration: 0.20 }}, {S1_END} - 0.14);
tl.to('#s2', {{ opacity: 1, duration: 0.24 }}, {S1_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S1_END} - 0.06);
// Highlight Brick 1 (Subject) at 14.2s
tl.to('#s2-br1', {{ scale: 1.09, duration: 0.35, yoyo: true, repeat: 1 }}, 14.2);
// Pop Prereq card (What is Subject?) at 16.7s
tl.fromTo('#s2-p0', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 16.70);
// Pulse Bricks 2 & 3 at 20.8s
tl.to(['#s2-br2', '#s2-br3'], {{ scale: 1.08, duration: 0.32, yoyo: true, repeat: 1, stagger: 0.15 }}, 20.80);
// Pop Piece 1 (Lesson 1 to be) at 23.0s + glow Brick 2 at 26.3s
tl.fromTo('#s2-p1', {{ x: 54, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.4)' }}, 23.00);
tl.to('#s2-br2', {{ scale: 1.1, duration: 0.35, yoyo: true, repeat: 1 }}, 26.35);
// Pop Piece 2 (Verb + ing) at 30.2s + glow Brick 3 at 32.6s
tl.fromTo('#s2-p2', {{ x: -54, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.4)' }}, 30.20);
tl.to('#s2-br3', {{ scale: 1.1, duration: 0.35, yoyo: true, repeat: 1 }}, 32.65);

// ---- SCENE 3 (35.30..55.28) — TO BE + PRONOUNS (ZERO EMPTY START) ----
tl.to('#s2', {{ opacity: 0, duration: 0.20 }}, {S2_END} - 0.14);
tl.to('#s3', {{ opacity: 1, duration: 0.24 }}, {S2_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S2_END} - 0.06);
tl.fromTo('#s3-bridge', {{ scale: 0.92, y: -14 }}, {{ scale: 1, y: 0, duration: 0.4, ease: 'back.out(1.6)' }}, 35.50);
tl.fromTo('#s3-r1', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 39.40);
tl.fromTo('#s3-r2', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 42.45);
tl.to('#s3-is-pill', {{ scale: 1.12, duration: 0.32, yoyo: true, repeat: 1 }}, 46.50);
tl.fromTo('#s3-r3', {{ y: 34, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.5)' }}, 48.10);
tl.to('#s3-you-hl', {{ scale: 1.15, backgroundColor: '#FACC15', duration: 0.35, yoyo: true, repeat: 1 }}, 50.85);
tl.fromTo('#s3-sum', {{ scale: 0.9, y: 20, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.6)' }}, 52.80);

// ---- SCENE 4 (55.28..79.66) — EXAM TRAP + ANIMATED STRIKES + CONTRACTIONS ----
tl.to('#s3', {{ opacity: 0, duration: 0.20 }}, {S3_END} - 0.14);
tl.to('#s4', {{ opacity: 1, duration: 0.24 }}, {S3_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.05 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S3_END} - 0.06);
tl.to('#s4-hl', {{ scale: 1.04, duration: 0.3, yoyo: true, repeat: 1 }}, 56.20);
// Wrong 1 pops at 58.2s, red strike animates at 59.5s, caption pulses at 61.5s
tl.fromTo('#s4-w1', {{ x: 64, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 58.20);
tl.to('#s4-st1', {{ scaleX: 1, duration: 0.42, ease: 'power2.out' }}, 59.50);
tl.to('#s4-w1-cap', {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 1 }}, 61.50);
// Wrong 2 pops at 64.95s, red strike animates at 66.2s
tl.fromTo('#s4-w2', {{ x: -64, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 64.95);
tl.to('#s4-st2', {{ scaleX: 1, duration: 0.42, ease: 'power2.out' }}, 66.20);
// Correct pops at 69.65s, is & ing pulse at 71.5s
tl.fromTo('#s4-ok', {{ scale: 0.9, y: 26, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.6)' }}, 69.65);
tl.to(['#s4-ok-is', '#s4-ok-ing'], {{ scale: 1.12, duration: 0.3, yoyo: true, repeat: 1, stagger: 0.25 }}, 71.40);
// Contractions textbook note pops at 73.4s
tl.fromTo('#s4-short', {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 73.40);
tl.to('#s4-short', {{ scale: 1.03, duration: 0.3, yoyo: true, repeat: 1 }}, 76.20);

// ---- SCENE 5A (79.66..94.55) — STEP-BY-STEP LTR BUILD (I am studying English) ----
tl.to('#s4', {{ opacity: 0, duration: 0.20 }}, {S4_END} - 0.14);
tl.to('#s5a', {{ opacity: 1, duration: 0.24 }}, {S4_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S4_END} - 0.06);
tl.to('#s5a-img', {{ y: -12, duration: 2.4, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S4_END});
tl.fromTo('#s5a-card', {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 86.00);
tl.to('#s5a-w1', {{ opacity: 1, duration: 0.28 }}, 88.30);
tl.to('#s5a-w2', {{ opacity: 1, scale: 1.12, duration: 0.32, ease: 'back.out(2)' }}, 89.50);
tl.to('#s5a-w2', {{ scale: 1, duration: 0.2 }}, 89.95);
tl.to('#s5a-w3', {{ opacity: 1, duration: 0.32 }}, 91.10);
tl.to('#s5a-w4', {{ opacity: 1, duration: 0.28 }}, 92.60);
tl.fromTo('#s5a-tr', {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.5)' }}, 92.90);

// ---- SCENE 5B (94.55..101.00) — SARA (NEW STICKER!) ----
tl.to('#s5a', {{ opacity: 0, duration: 0.18 }}, {S5A_END} - 0.12);
tl.to('#s5b', {{ opacity: 1, duration: 0.22 }}, {S5A_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5A_END} - 0.06);
tl.to('#s5b-img', {{ y: -12, duration: 2.2, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, {S5A_END});
tl.fromTo('#s5b-card', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 97.20);
tl.fromTo('#s5b-tr', {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: 'back.out(1.5)' }}, 98.90);

// ---- SCENE 5C (101.00..106.66) — THEY ----
tl.to('#s5b', {{ opacity: 0, duration: 0.18 }}, {S5B_END} - 0.12);
tl.to('#s5c', {{ opacity: 1, duration: 0.22 }}, {S5B_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.4, ease: 'power2.out' }}, {S5B_END} - 0.06);
tl.to('#s5c-img', {{ y: -10, duration: 2.2, yoyo: true, repeat: 2, ease: 'sine.inOut' }}, {S5B_END});
tl.fromTo('#s5c-card', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, 103.65);
tl.fromTo('#s5c-tr', {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: 'back.out(1.5)' }}, 104.70);

// ---- SCENE 6 QUIZ (106.66..127.38) ----
tl.to('#s5c', {{ opacity: 0, duration: 0.20 }}, {S5C_END} - 0.14);
tl.to('#s6', {{ opacity: 1, duration: 0.24 }}, {S5C_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S5C_END} - 0.06);
tl.fromTo('#q-prompt-pill', {{ scale: 0.85 }}, {{ scale: 1, duration: 0.4, ease: 'back.out(1.8)' }}, 107.0);
tl.fromTo('#q-opt1', {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 109.90);
tl.fromTo('#q-opt2', {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 113.30);

// Exact 2.00s quiz countdown bar
tl.to('#q-timer-wrap', {{ opacity: 1, duration: 0.14 }}, {QP_S:.3f} - 0.14);
tl.fromTo('#q-timer-bar', {{ scaleX: 1 }}, {{ scaleX: 0, duration: {(QP_E - QP_S):.3f}, ease: 'none' }}, {QP_S:.3f});
tl.to('#q-timer-wrap', {{ opacity: 0, duration: 0.16 }}, {QP_E:.3f});

// Answer reveal + live pulse
tl.to('#q-opt1', {{ opacity: 0.44, duration: 0.32 }}, {QP_E:.3f});
tl.to('#q-m1', {{ opacity: 1, duration: 0.25 }}, {QP_E:.3f});
tl.to('#q-opt2', {{ backgroundColor: '#DCFCE7', scale: 1.03, duration: 0.38, ease: 'back.out(1.7)' }}, {QP_E:.3f});
tl.to('#q-m2', {{ opacity: 1, scale: 1.1, duration: 0.35, ease: 'back.out(2)' }}, {QP_E:.3f});
tl.fromTo('#q-ans', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.44, ease: 'back.out(1.5)' }}, {QP_E:.3f} + 0.18);
tl.fromTo('#camera-rig', {{ scale: 1.035 }}, {{ scale: 1.0, duration: 0.38, ease: 'power2.out' }}, {QP_E:.3f});
tl.to('#q-ans-sub', {{ scale: 1.04, duration: 0.32, yoyo: true, repeat: 1 }}, 123.40);

// ---- SCENE 7 OUTRO (127.38..DUR) — ZERO DEAD AIR, FRESH STICKERS! ----
tl.to('#s6', {{ opacity: 0, duration: 0.22 }}, {S6_END} - 0.14);
tl.to('#s7', {{ opacity: 1, duration: 0.26 }}, {S6_END} - 0.08);
tl.fromTo('#camera-rig', {{ scale: 1.04 }}, {{ scale: 1.0, duration: 0.42, ease: 'power2.out' }}, {S6_END} - 0.06);
tl.fromTo('#s7-done', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(1.7)' }}, 127.60);
tl.to('#s7-s1', {{ y: -12, duration: 2.2, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S6_END});
tl.to('#s7-s2', {{ y: -14, duration: 2.0, yoyo: true, repeat: 4, ease: 'sine.inOut' }}, {S6_END} + 0.3);
tl.fromTo('#s7-next', {{ y: 32, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 131.00);
tl.fromTo('#s7-cta', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 137.45);
tl.to('#s7-cta', {{ scale: 1.03, duration: 0.35, yoyo: true, repeat: 1 }}, 140.40);

// Native GSAP subtitle nodes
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

print("Built Part 13 v2 composition:", f"{PROJ}/index.html", "duration:", DUR)
