#!/usr/bin/env python3
"""
Upgraded V2 Generator for @Prospect.pro Grade 9 Lesson 2 — Spelling Rules for -ing (Classroom Mode, 138.02s)
All 6-Role Studio Audit Fixes Applied:
- Director: Balanced Scene 2 framing (no empty void during vowels) + dynamic beat pacing in Scene 5
- Set Designer: Zero-overlap Scene 1 stamp + high-contrast white/red-bordered error pills in Scene 5
- Animator: Part-6-grade letter-tile kinetic motion on ALL verbs (write, live, make -e ejection; sit, run, swim consonant cloning; magnetic squash/stretch + starburst / x2 comic bursts)
- Editor: Beat-by-beat token reveals inside Scene 5 traps & Scene 6 cheat sheet (zero >3s static holds)
- Teacher: Replaced 'visit' (hidden 2-syllable CVC trap) with 'work -> working'; added 'خونده نمی‌شه' tag under silent 'e'
- Beginner: Persian-first 'قانون ساندویچی حروف' headline, 'با اینکه ساندویچیه قفل می‌شه' note on w/x/y, and non-spoiler '۳ حرف آخرش رو چک کن' clue on final challenge
"""
import json, os, re, shutil

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate"
PROJ = f"{BASE}/reel-grammar9-l2-part18-explore"
OUT_HTML = f"{PROJ}/index.html"
TIMING_RAW = json.load(open(f"{BASE}/audio_p18_exp/timing.json", encoding="utf-8"))
TIMING = {c["name"]: c for c in TIMING_RAW["clips"]}
TOTAL_DUR = float(TIMING_RAW["total_dur"])

s1 = TIMING["exp18_01_hook"]["start"]
s2 = TIMING["exp18_02_rule1"]["start"]
s3 = TIMING["exp18_03_rule2"]["start"]
s4 = TIMING["exp18_04_rule3"]["start"]
s5 = TIMING["exp18_05_traps"]["start"]
s6 = TIMING["exp18_06_cta"]["start"]

SUBS = [
    # Scene 1: Double-Trap Shock + 90-sec Open Loop (0.00 -> 10.352)
    (0.00, 2.70, 'توی امتحان، خیلی‌ها <span class="en-inline">write + ing</span> رو اینجوری می‌نویسن:'),
    (2.75, 4.25, 'یا با <span class="en-inline">e</span> نگه می‌دارن (<span class="en-inline">writeing</span>&#x200F;)'),
    (4.30, 5.90, 'یا <span class="en-inline">t</span> رو <span class="fa-hi">دوبل</span> می‌کنن (<span class="en-inline">writting</span>&#x200F;)'),
    (5.95, 7.10, 'ولی <span class="fa-hi">هر دوتاش غلطه!</span>'),
    (7.15, 10.35, 'توی <span class="fa-hi">۹۰ ثانیه</span> ۳ قانونش رو یک‌بار برای همیشه یاد بگیر'),

    # Scene 2: Vowels + Rule 1 + Micro-Open Loop (10.552 -> 25.649)
    (10.55, 12.50, 'اول <span class="fa-hi">۵ حرف صدادار</span> رو یادت باشه:'),
    (12.55, 14.85, '<span class="en-inline" style="font-size:42px;">a , e , i , o , u</span>'),
    (14.90, 19.15, 'قانون اول: بیشتر فعل‌ها <span class="fa-hi">هیچ تغییری</span> نمی‌کنن و فقط <span class="en-inline">-ing</span> می‌گیرن'),
    (19.20, 20.80, 'مثل <span class="en-inline">speak</span> ← <span class="en-inline">speaking</span>'),
    (20.85, 22.35, 'و <span class="en-inline">work</span> ← <span class="en-inline">working</span>'),
    (22.40, 25.65, 'این ساده‌ش بود، ولی <span class="fa-hi">تله اصلی</span> از قانون دوم شروع می‌شه!'),

    # Scene 3: Rule 2 Drop Silent -e + Hook Payoff (25.849 -> 42.575)
    (25.85, 31.25, 'قانون دوم: تک <span class="en-inline">e</span> ناخوانا آخر فعل، قبل از <span class="en-inline">-ing</span> <span class="fa-hi">حذف</span> می‌شه'),
    (31.30, 35.15, 'معمای اول حل شد: <span class="en-inline">write</span> ← <span class="en-inline">writing</span> (فقط با <span class="fa-hi">یک t</span>&#x200F;)'),
    (35.20, 36.98, 'مثل <span class="en-inline">live</span> ← <span class="en-inline">living</span>'),
    (37.00, 38.65, 'و <span class="en-inline">make</span> ← <span class="en-inline">making</span>'),
    (38.70, 42.57, 'فقط دوتا <span class="en-inline">e</span> مثل <span class="en-inline">see</span> حذف نمی‌شه ← <span class="en-inline">seeing</span>'),

    # Scene 4: Rule 3 CVC Sandwich + Myth-Buster Loop (42.775 -> 65.309)
    (42.77, 47.45, 'قانون سوم (<span class="fa-hi">ساندویچی</span>): توی فعل کوتاه یک‌بخشی،'),
    (47.50, 51.45, '۳ حرف آخرش <span class="fa-hi">بی‌صدا + صدادار + بی‌صدا</span> بود، حرف آخر دوبل می‌شه'),
    (51.50, 55.90, 'مثل <span class="en-inline">sit</span>: ۱ صدادار وسط ۲ بی‌صدا ← <span class="en-inline">sitting</span>'),
    (55.95, 57.52, 'مثل <span class="en-inline">run</span> ← <span class="en-inline">running</span>'),
    (57.55, 59.15, 'و <span class="en-inline">swim</span> ← <span class="en-inline">swimming</span>'),
    (59.20, 65.30, 'فکر می‌کنی همه‌شون دوبل می‌شن؟ <span class="fa-hi">نه!</span> این ۳ تله رو نبینی نمره‌ت می‌پره'),

    # Scene 5: 3 Rapid-Fire Exam Traps (65.509 -> 80.107)
    (65.51, 70.10, 'تله ۱: <span class="fa-hi">دوتا صدادار</span> کنار هم مثل <span class="en-inline">read</span> دوبل نمی‌شه ← <span class="en-inline">reading</span>'),
    (70.15, 75.85, 'تله ۲: <span class="en-inline">w , x , y</span> <span class="fa-hi">هیچ‌وقت دوبل نمی‌شن</span> ← <span class="en-inline">playing</span> و <span class="en-inline">fixing</span>'),
    (75.90, 80.10, 'تله ۳: <span class="en-inline">y</span> موقع <span class="en-inline">-ing</span> <span class="fa-hi">هرگز حذف نمی‌شه</span> ← <span class="en-inline">studying</span>'),

    # Scene 6: Saveable Cheat Sheet + Comment Challenge + Follow CTA (80.307 -> 95.216)
    (80.31, 82.45, 'این <span class="fa-hi">خلاصه شب امتحان</span> رو همین الان <span class="fa-hi">سیو کن</span>!'),
    (82.50, 86.85, 'عادی فقط <span class="en-inline">-ing</span> • تک <span class="en-inline">e</span> حذف • ساندویچی دوبل'),
    (86.90, 90.95, 'حالا نوبت توئه: املای درست <span class="en-inline">stop + ing</span> کدومه؟ <span class="en-inline">A, B, C</span>'),
    (91.00, 95.22, '<span class="fa-hi">کامنت کن</span>، بفرست برای هم‌کلاسیت و فالو کن برای تله‌های حال استمراری'),
]
sub_divs = "\n".join(
    f'  <div class="sub-item" id="sub-{i}">{txt}</div>'
    for i, (_, _, txt) in enumerate(SUBS)
)
sub_js = "\n".join(
    f'  tl.to("#sub-{i}", {{opacity:1, y:0, duration:0.18, ease:"power2.out"}}, {st:.3f});\n'
    f'  tl.to("#sub-{i}", {{opacity:0, y:8, duration:0.16, ease:"power2.in"}}, {en:.3f});'
    for i, (st, en, _) in enumerate(SUBS)
)

HTML = f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>@Prospect.pro — Spelling Rules for -ing (V2)</title>
<script src="assets/js/gsap.min.js"></script>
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
  font-family:'Vazirmatn',sans-serif;
  background:#0F172A;
  -webkit-font-smoothing:antialiased;
}}
#stage {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#camera-rig {{ position:absolute; inset:0; width:1080px; height:1920px; transform-origin:540px 960px; }}
.scene {{ position:absolute; inset:0; width:1080px; height:1920px; overflow:hidden; opacity:0; }}

/* Spider-Verse Pop-Art Comic Book Palettes */
.bg-hazard {{ background:radial-gradient(circle at 50% 36%, #FF3D7F 0%, #E11D48 48%, #7F0931 86%, #3B061B 100%); }}
.bg-blue   {{ background:radial-gradient(circle at 50% 36%, #38BDF8 0%, #2563EB 52%, #1E3A8A 100%); }}
.bg-purple {{ background:radial-gradient(circle at 50% 38%, #C084FC 0%, #9333EA 50%, #4C1D95 100%); }}
.bg-teal   {{ background:radial-gradient(circle at 50% 36%, #22D3EE 0%, #0891B2 48%, #0E4D64 84%, #06283D 100%); }}
.bg-orange {{ background:radial-gradient(circle at 50% 36%, #FBBF24 0%, #EA580C 52%, #7C2D12 100%); }}
.bg-green  {{ background:radial-gradient(circle at 50% 38%, #34D399 0%, #059669 52%, #064E3B 100%); }}

/* Layered Comic Studio Textures */
.tex-vignette {{ position:absolute; inset:0; pointer-events:none; background:radial-gradient(ellipse at 50% 44%, transparent 54%, rgba(10,10,22,0.38) 100%); }}
.comic-frame {{
  position:absolute; top:22px; left:20px; right:20px; bottom:262px; pointer-events:none; z-index:3;
  border:4px solid rgba(255,255,255,0.22); border-radius:36px;
  box-shadow:inset 0 0 0 3px rgba(17,17,17,0.18);
}}
.comic-benday {{
  position:absolute; inset:-96px; pointer-events:none; opacity:0.22;
  background-image:
    radial-gradient(circle, rgba(17,17,17,0.38) 4.2px, transparent 4.8px),
    radial-gradient(circle, rgba(255,255,255,0.55) 2.6px, transparent 3.1px);
  background-size:32px 32px, 32px 32px;
  background-position:0 0, 16px 16px;
  -webkit-mask-image:radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0.22) 28%, rgba(0,0,0,1) 82%);
  mask-image:radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0.22) 28%, rgba(0,0,0,1) 82%);
}}
.comic-slash {{
  position:absolute; left:-140px; right:-140px; top:38%; height:360px; pointer-events:none;
  transform:rotate(-8deg);
  background:linear-gradient(180deg, rgba(255,255,255,0.13) 0%, rgba(255,255,255,0.03) 100%);
  border-top:5px solid rgba(17,17,17,0.14);
  border-bottom:5px solid rgba(17,17,17,0.14);
}}
.comic-burst.gold {{
  position:absolute; left:50%; top:46%; width:2300px; height:2300px; transform:translate(-50%,-50%);
  pointer-events:none; opacity:0.17;
  background:repeating-conic-gradient(from 6deg, #FDE047 0deg 7deg, transparent 7deg 20deg);
}}
.tex-grid {{ position:absolute; inset:-96px; pointer-events:none; opacity:0.15; background-image:linear-gradient(to right, rgba(255,255,255,0.58) 2px, transparent 2px), linear-gradient(to bottom, rgba(255,255,255,0.58) 2px, transparent 2px); background-size:60px 60px; }}
.tex-dots {{ position:absolute; inset:-96px; pointer-events:none; opacity:0.19; background-image:radial-gradient(rgba(255,255,255,0.90) 3.8px, transparent 4.3px); background-size:36px 36px; }}
.tex-bands {{ position:absolute; inset:-220px; pointer-events:none; opacity:0.15; background:repeating-linear-gradient(-26deg, #FFFFFF 0px, #FFFFFF 38px, transparent 38px, transparent 104px); }}
.tex-ripples {{ position:absolute; inset:0; pointer-events:none; }}
.rc {{ position:absolute; left:50%; top:48%; transform:translate(-50%,-50%); border-radius:50%; border:4px solid rgba(255,255,255,0.18); }}
.rc-dash {{ border-style:dashed; border-color:rgba(253,224,71,0.34); }}

/* Studio Poster Scene 1 Lighting */
.hk-bloom {{ position:absolute; left:50%; top:66%; width:900px; height:900px; transform:translate(-50%,-50%); border-radius:50%; pointer-events:none; background:radial-gradient(circle, rgba(253,224,71,0.28) 0%, rgba(244,63,94,0.10) 45%, transparent 72%); }}
.hk-sheen {{ position:absolute; inset:-240px; pointer-events:none; background:linear-gradient(122deg, transparent 36%, rgba(255,255,255,0.09) 46%, rgba(255,255,255,0.02) 52%, transparent 62%); }}
.hk-halo {{ position:relative; width:365px; height:365px; display:flex; align-items:center; justify-content:center; }}
.hk-halo-ring {{
  position:absolute; inset:10px; border-radius:50%;
  background:radial-gradient(circle, rgba(253,224,71,0.34) 0%, rgba(255,255,255,0.08) 60%, transparent 74%);
  border:4px dashed rgba(253,224,71,0.62);
}}
.hazard-tape {{
  position:absolute; left:-60px; right:-60px; height:26px; z-index:20;
  background:repeating-linear-gradient(-45deg, #FACC15 0px, #FACC15 26px, #111827 26px, #111827 52px);
  border-top:4px solid #111111; border-bottom:4px solid #111111;
  box-shadow:0 6px 16px rgba(0,0,0,0.4);
}}

/* Persistent Chrome */
.progress-track {{ position:absolute; top:0; left:0; right:0; height:11px; background:rgba(0,0,0,0.30); z-index:95; }}
#progress-fill {{ height:100%; width:0%; background:#FACC15; }}
.top-watermark {{
  position:absolute; top:40px; left:0; right:0; z-index:85;
  display:flex; justify-content:center; align-items:center; gap:10px;
  color:rgba(255,255,255,0.70); font-size:26px; font-weight:700;
  text-shadow:0 2px 6px rgba(0,0,0,0.3); pointer-events:none;
}}
.top-watermark .wm-handle {{ font-family:'Andika',sans-serif; font-weight:700; direction:ltr; unicode-bidi:isolate; }}
.bottom-bar {{ position:absolute; bottom:246px; left:-40px; right:-40px; height:11px; background:#FACC15; border-top:3.5px solid #111111; border-bottom:3.5px solid #111111; transform:rotate(-1.1deg); z-index:80; opacity:0.94; }}

/* Live Subtitles */
#sub-wrap {{ position:absolute; bottom:285px; left:40px; right:40px; z-index:88; display:flex; justify-content:center; pointer-events:none; }}
.sub-item {{
  position:absolute; bottom:0;
  background:rgba(15,23,42,0.95); color:#FFFFFF;
  font-size:37px; font-weight:700; line-height:1.38; text-align:center;
  padding:14px 28px; border-radius:22px;
  border:3.5px solid rgba(255,255,255,0.22);
  box-shadow:0 10px 26px rgba(0,0,0,0.44);
  max-width:990px; opacity:0; transform:translateY(8px);
}}
.en-inline {{ direction:ltr; unicode-bidi:isolate; display:inline-block; font-family:'Andika',sans-serif; font-weight:700; color:#FACC15; margin:0 4px; }}
.fa-hi {{ color:#FACC15; font-weight:900; }}

/* Scene Headers */
.kicker {{
  position:absolute; top:102px; left:50%; transform:translateX(-50%);
  background:#FACC15; color:#111111; font-size:33px; font-weight:900;
  padding:9px 34px; border-radius:999px; border:4px solid #111111;
  box-shadow:0 6px 0 #111111; white-space:nowrap;
  display:inline-flex; align-items:center; gap:10px; z-index:10;
}}
.headline {{
  position:absolute; top:180px; left:30px; right:30px; text-align:center;
  color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:80px; line-height:1.10;
  text-shadow:0 7px 0 #111111, 0 14px 26px rgba(0,0,0,0.40); z-index:10;
}}

/* Safe Content Stage (y: 300px -> 1470px) */
.stage-col {{
  position:absolute; top:300px; left:44px; right:44px; height:1170px;
  display:flex; flex-direction:column; align-items:center; justify-content:center; gap:20px;
  z-index:12;
}}

/* Comic Cards & Tabs */
.card {{
  position:relative; background:#FFFFFF; border:6px solid #111111; border-radius:30px;
  box-shadow:0 11px 0 #111111, 0 20px 34px rgba(0,0,0,0.32);
  padding:24px 26px; width:100%;
}}
.card-tab {{
  position:absolute; top:-26px; right:30px;
  background:#111827; color:#FACC15; font-size:28px; font-weight:900;
  padding:6px 24px; border-radius:16px; border:4px solid #111111;
  box-shadow:0 4px 0 #111111;
}}
.vocab-pill {{
  display:inline-flex; align-items:center; gap:12px;
  background:#FEF9C3; color:#111827; font-size:32px; font-weight:900;
  padding:7px 24px; border-radius:999px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111;
}}
.speech-bubble {{
  background:#FFFFFF; color:#111827; font-size:31px; font-weight:900;
  padding:14px 24px; border-radius:24px; border:5px solid #111111;
  box-shadow:0 7px 0 #111111; text-align:center;
}}

/* Part-6-Inspired Tactile Letter Tiles (Strict LTR) */
.ltr {{ direction:ltr; unicode-bidi:isolate; font-family:'Andika',sans-serif; font-weight:700; display:inline-block; }}
.ltr-row {{ direction:ltr; unicode-bidi:isolate; display:flex; align-items:center; justify-content:center; gap:10px; flex-wrap:nowrap; }}
.tile {{
  direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:56px; line-height:1;
  min-width:72px; height:84px; padding:0 14px;
  display:inline-flex; align-items:center; justify-content:center;
  border-radius:20px; border:5px solid #111111; box-shadow:0 7px 0 #111111;
  background:#F8FAFC; color:#0F172A; transform-origin:center center;
}}
.tile-sm {{ font-size:44px; min-width:52px; height:66px; padding:0 10px; border-radius:15px; border-width:4px; box-shadow:0 5px 0 #111111; }}
.tile-xs {{ font-size:36px; min-width:42px; height:54px; padding:0 8px; border-radius:13px; border-width:3.5px; box-shadow:0 4px 0 #111111; }}
.t-dark   {{ background:#111827; color:#FFFFFF; }}
.t-vowel  {{ background:#38BDF8; color:#0F172A; }}
.t-ing    {{ background:#FACC15; color:#111111; padding:0 20px; }}
.t-drop   {{ background:#EF4444; color:#FFFFFF; }}
.t-clone  {{ background:#7C3AED; color:#FFFFFF; }}
.t-ok     {{ background:#16A34A; color:#FFFFFF; }}

.wblock {{
  direction:ltr; unicode-bidi:isolate;
  font-family:'Andika',sans-serif; font-weight:700; font-size:44px;
  display:inline-flex; align-items:center; justify-content:center;
  padding:8px 20px; border-radius:18px; border:4.5px solid #111111;
  box-shadow:0 6px 0 #111111; white-space:nowrap;
}}
.wb-subj {{ background:#111827; color:#FFFFFF; }}
.wb-be   {{ background:#38BDF8; color:#0F172A; }}
.wb-ing  {{ background:#FACC15; color:#111111; }}
.wb-ok   {{ background:#16A34A; color:#FFFFFF; }}
/* High-Contrast Set Designer Error Pill (White + Red Border + Crisp Red Slash) */
.wb-err-clean {{
  background:#FFFFFF; color:#0F172A;
  border:5px solid #DC2626; box-shadow:0 6px 0 #991B1B;
}}

/* Comic Impact Burst Badges (starburst / x2) */
.comic-burst-tag {{
  position:absolute; pointer-events:none; z-index:25; opacity:0;
  background:#FACC15; color:#111111; font-family:'Andika',sans-serif; font-weight:700;
  font-size:32px; padding:4px 16px; border-radius:14px; border:4px solid #111111;
  box-shadow:0 5px 0 #111111; direction:ltr; unicode-bidi:isolate;
}}

/* Red Pen Strike */
.pen-strike {{ position:relative; display:inline-block; }}
.pen-strike svg {{ position:absolute; left:-8px; right:-8px; top:-6px; bottom:-6px; width:calc(100% + 16px); height:calc(100% + 12px); overflow:visible; pointer-events:none; }}

/* Zero-Overlap Scene 1 Stamp (sits cleanly in its own dedicated slot below cards!) */
.err-stamp-bar {{
  background:#DC2626; color:#FFFFFF; font-family:'Lalezar',sans-serif; font-size:56px;
  padding:8px 42px; border-radius:22px; border:5px solid #FFFFFF;
  box-shadow:0 9px 0 #111111, 0 18px 34px rgba(0,0,0,0.45);
  white-space:nowrap; opacity:0;
}}
.hk-vs-badge {{
  position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); z-index:18;
  width:56px; height:56px; border-radius:50%;
  background:#FACC15; color:#111111; border:4px solid #111111; box-shadow:0 5px 0 #111111;
  display:flex; align-items:center; justify-content:center; font-size:27px; font-weight:900;
}}
.duo-row {{ width:100%; display:flex; align-items:center; justify-content:center; gap:20px; }}
.sticker-img {{ object-fit:contain; filter:drop-shadow(0 16px 22px rgba(0,0,0,0.38)); pointer-events:none; }}
.cvc-tag {{
  font-size:23px; font-weight:900; padding:3px 10px; border-radius:10px;
  border:3px solid #111111; margin-top:7px; text-align:center;
}}
.trap-row {{
  background:#FFFFFF; border:5px solid #111111; border-radius:24px;
  box-shadow:0 8px 0 #111111; padding:16px 20px; width:100%;
  display:flex; flex-direction:column; gap:10px; opacity:0;
}}
.cheat-row {{
  display:flex; align-items:center; justify-content:space-between; gap:14px;
  background:#F8FAFC; border:4px solid #111111; border-radius:18px;
  padding:12px 18px; font-size:30px; font-weight:900; color:#0F172A; opacity:0;
}}
.opt-pill {{
  flex:1; background:#FFFFFF; border:5px solid #111111; border-radius:22px;
  box-shadow:0 7px 0 #111111; padding:12px 10px;
  display:flex; flex-direction:column; align-items:center; gap:5px; opacity:0;
}}
.opt-letter {{
  width:44px; height:44px; border-radius:50%; background:#111827; color:#FACC15;
  font-family:'Andika',sans-serif; font-weight:700; font-size:28px;
  display:flex; align-items:center; justify-content:center; border:3px solid #111111;
}}
.opt-word {{ font-family:'Andika',sans-serif; font-weight:700; font-size:38px; color:#0F172A; direction:ltr; unicode-bidi:isolate; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="prospect-p18-ing-explore" data-start="0" data-width="1080" data-height="1920" data-duration="{TOTAL_DUR:.2f}">
  <div id="camera-rig">

    <!-- ==================== SCENE 1: STUDIO POSTER DOUBLE-TRAP HOOK ==================== -->
    <div class="scene bg-hazard" id="sc1" style="opacity:1;">
      <div class="comic-benday drift-a"></div>
      <div class="hk-bloom"></div>
      <div class="hk-sheen"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <div class="hazard-tape" style="top:1488px; transform:rotate(-1.2deg);"></div>

      <svg style="position:absolute; top:220px; left:72px; z-index:6;" width="48" height="48" viewBox="0 0 48 48">
        <path d="M24 2 L29 19 L46 24 L29 29 L24 46 L19 29 L2 24 L19 19 Z" fill="#FDE047" stroke="#111111" stroke-width="3"/>
      </svg>
      <svg style="position:absolute; top:350px; right:64px; z-index:6;" width="40" height="40" viewBox="0 0 48 48">
        <path d="M24 2 L29 19 L46 24 L29 29 L24 46 L19 29 L2 24 L19 19 Z" fill="#FDE047" stroke="#111111" stroke-width="3"/>
      </svg>

      <div class="kicker">درس دوم • املای <span class="ltr" style="font-size:34px;">-ing</span></div>
      <div class="headline">املای <span class="ltr" style="font-size:78px; color:#FACC15;">-ing</span> رو<br/><span style="color:#FACC15;">غلط ننویس!</span></div>

      <div class="stage-col" style="top:340px; height:1125px; gap:18px;">
        <!-- Hero Prompt Pill -->
        <div class="ltr-row" style="background:#111827; padding:12px 28px; border-radius:26px; border:5px solid #FACC15; box-shadow:0 8px 0 #111111;">
          <span class="wblock wb-subj" style="font-size:48px; background:#FFFFFF; color:#111827;">write</span>
          <span style="color:#FACC15; font-size:48px; font-weight:900;">+</span>
          <span class="wblock wb-ing" style="font-size:48px;">ing</span>
          <span style="color:#FFFFFF; font-size:48px; font-weight:900;">=</span>
          <span class="wblock wb-be" style="font-size:48px;">?</span>
        </div>

        <!-- Double-Trap Option Cards (100% unobstructed!) -->
        <div style="position:relative; width:100%; display:flex; gap:24px; align-items:stretch;">
          <div class="card" id="hk-opt-a" style="flex:1; padding:20px 16px; text-align:center;">
            <div style="font-family:'Andika',sans-serif; font-weight:700; font-size:28px; color:#E11D48; margin-bottom:4px;">A</div>
            <div class="pen-strike">
              <span class="ltr" style="font-size:52px; color:#0F172A;">writ<span style="color:#DC2626;">e</span>ing</span>
              <svg viewBox="0 0 240 70" preserveAspectRatio="none">
                <path id="hk-strike-a" d="M6 56 L234 14" stroke="#DC2626" stroke-width="6.5" stroke-linecap="round" fill="none" stroke-dasharray="250" stroke-dashoffset="250"/>
              </svg>
            </div>
            <div style="font-size:27px; font-weight:700; color:#475569; margin-top:6px;">نگه داشتنِ <span class="ltr" style="color:#DC2626; font-size:29px;">e</span></div>
          </div>

          <div class="hk-vs-badge">یا</div>

          <div class="card" id="hk-opt-b" style="flex:1; padding:20px 16px; text-align:center;">
            <div style="font-family:'Andika',sans-serif; font-weight:700; font-size:28px; color:#E11D48; margin-bottom:4px;">B</div>
            <div class="pen-strike">
              <span class="ltr" style="font-size:52px; color:#0F172A;">wri<span style="color:#DC2626;">tt</span>ing</span>
              <svg viewBox="0 0 240 70" preserveAspectRatio="none">
                <path id="hk-strike-b" d="M6 56 L234 14" stroke="#DC2626" stroke-width="6.5" stroke-linecap="round" fill="none" stroke-dasharray="250" stroke-dashoffset="250"/>
              </svg>
            </div>
            <div style="font-size:27px; font-weight:700; color:#475569; margin-top:6px;">دوبل کردنِ <span class="ltr" style="color:#DC2626; font-size:29px;">t</span></div>
          </div>
        </div>

        <!-- Dedicated Zero-Overlap Stamp Slot -->
        <div style="min-height:82px; display:flex; align-items:center; justify-content:center;">
          <div class="err-stamp-bar" id="hk-stamp">هر دوتاش غلطه!</div>
        </div>

        <!-- Hero Sticker in Dashed Spotlight Halo -->
        <div class="hk-halo">
          <div class="hk-halo-ring" id="hk-ring"></div>
          <img class="sticker-img" id="st-1" src="assets/stickers/s1_hook.png" style="width:355px; height:355px; z-index:4;" />
          <div id="hk-bub" class="speech-bubble" style="position:absolute; top:26px; left:-138px; z-index:8; font-size:29px; padding:10px 22px; background:#FEF9C3; white-space:nowrap;">کدومش؟!</div>
        </div>

        <!-- Teaser Pill -->
        <div id="hk-teaser" style="opacity:0; background:#FACC15; color:#111111; font-size:33px; font-weight:900; padding:10px 32px; border-radius:999px; border:5px solid #111111; box-shadow:0 7px 0 #111111;">
          کل قوانین املای <span class="ltr" style="font-size:35px;">-ing</span> در ۲ دقیقه
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 2: 5 VOWELS RECALL + RULE 1 ==================== -->
    <div class="scene bg-blue" id="sc2">
      <div class="tex-grid drift-b"></div>
      <div class="comic-slash"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>

      <div class="kicker">یادآوری + قانون اول</div>
      <div class="headline">حالت عادی: فقط <span class="ltr" style="color:#FACC15; font-size:78px;">+ ing</span></div>

      <div class="stage-col" style="gap:20px;">
        <!-- 5 Vowels Spotlight Card -->
        <div class="card" id="s2-vowels-card" style="padding:26px 24px 22px; text-align:center;">
          <div class="card-tab">یادآوری سریع</div>
          <div style="font-size:33px; font-weight:900; color:#0F172A; margin-bottom:16px;">۵ حرف صدادار انگلیسی (<span class="ltr" style="color:#2563EB; font-size:33px;">Vowels</span>&#x200F;)</div>
          <div class="ltr-row" style="gap:16px;">
            <div class="tile t-vowel" id="vw-a">a</div>
            <div class="tile t-vowel" id="vw-e">e</div>
            <div class="tile t-vowel" id="vw-i">i</div>
            <div class="tile t-vowel" id="vw-o">o</div>
            <div class="tile t-vowel" id="vw-u">u</div>
          </div>
        </div>

        <!-- Duo Header: Guide Sticker visible early (zero empty void!) + Rule Pill -->
        <div class="duo-row" id="s2-rule-row" style="position:relative;">
          <img class="sticker-img" id="st-2" src="assets/stickers/s2_vowels.png" style="width:265px; height:265px;" />
          <div id="s2-vw-bub" class="speech-bubble" style="position:absolute; left:24px; top:76px; width:560px; background:#FEF9C3; z-index:6;">این ۵ حرف صدادار رو همیشه یادت باشه!</div>
          <div id="s2-rule-box" style="display:flex; flex-direction:column; gap:14px; flex:1; opacity:0;">
            <div class="speech-bubble" style="background:#FEF9C3;">بیشتر فعل‌ها هیچ تغییری ندارن!</div>
            <div class="ltr-row" style="background:#111827; padding:12px 20px; border-radius:22px; border:5px solid #FACC15; box-shadow:0 7px 0 #111111;">
              <span style="color:#FFFFFF; font-size:33px; font-weight:900;">فعل</span>
              <span style="color:#FACC15; font-size:36px; font-weight:900;">+</span>
              <span class="wblock wb-ing" style="font-size:36px; padding:5px 18px;">ing</span>
            </div>
          </div>
        </div>

        <!-- Example 1: speak -> speaking -->
        <div class="card" id="s2-ex1" style="opacity:0; padding:20px 24px; display:flex; flex-direction:column; align-items:center; gap:12px;">
          <div class="vocab-pill"><span class="ltr" style="font-size:33px; color:#2563EB;">speak</span> <span>← صحبت کردن</span></div>
          <div class="ltr-row" style="position:relative; gap:8px;">
            <div class="tile tile-sm t-dark" id="s2-ex1-base" style="min-width:185px;">speak</div>
            <div class="tile tile-sm t-ing" id="s2-ex1-ing" style="opacity:0;">ing</div>
            <svg id="s2-sp1" width="54" height="54" viewBox="0 0 60 60" style="position:absolute; top:-32px; right:-54px; opacity:0; pointer-events:none; z-index:25;"><path d="M30 2 L36 20 L56 16 L42 30 L56 44 L36 40 L30 58 L24 40 L4 44 L18 30 L4 16 L24 20 Z" fill="#FACC15" stroke="#111111" stroke-width="4" stroke-linejoin="round"/></svg>
          </div>
        </div>

        <!-- Example 2: work -> working (Teacher fix: zero 2-syllable CVC confusion!) -->
        <div class="card" id="s2-ex2" style="opacity:0; padding:20px 24px; display:flex; flex-direction:column; align-items:center; gap:12px;">
          <div class="vocab-pill"><span class="ltr" style="font-size:33px; color:#2563EB;">work</span> <span>← کار کردن</span></div>
          <div class="ltr-row" style="position:relative; gap:8px;">
            <div class="tile tile-sm t-dark" id="s2-ex2-base" style="min-width:185px;">work</div>
            <div class="tile tile-sm t-ing" id="s2-ex2-ing" style="opacity:0;">ing</div>
            <svg id="s2-sp2" width="54" height="54" viewBox="0 0 60 60" style="position:absolute; top:-32px; right:-54px; opacity:0; pointer-events:none; z-index:25;"><path d="M30 2 L36 20 L56 16 L42 30 L56 44 L36 40 L30 58 L24 40 L4 44 L18 30 L4 16 L24 20 Z" fill="#FACC15" stroke="#111111" stroke-width="4" stroke-linejoin="round"/></svg>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 3: RULE 2 (DROP SILENT -e) ==================== -->
    <div class="scene bg-purple" id="sc3">
      <div class="tex-dots drift-a"></div>
      <div class="comic-slash"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>

      <div class="kicker">قانون دوم • حذف <span class="ltr" style="font-size:34px;">e</span> ناخوانا</div>
      <div class="headline">حرف <span class="ltr" style="color:#FACC15; font-size:78px;">e</span> آخر رو حذف کن!</div>

      <div class="stage-col" style="gap:20px;">
        <!-- Hero Kinetic Ejection Card: write -> writing -->
        <div class="card" id="s3-hero" style="padding:30px 22px 24px; display:flex; flex-direction:column; align-items:center; gap:16px;">
          <div class="card-tab">حل معمای اول</div>
          <div class="vocab-pill" id="s3-v1" style="opacity:0;"><span class="ltr" style="font-size:33px; color:#7C3AED;">write</span> <span>← نوشتن</span></div>

          <div class="ltr-row" style="position:relative; gap:8px; min-height:112px; margin-top:26px; align-items:flex-start;">
            <div class="tile t-dark" id="w-w">w</div>
            <div class="tile t-dark" id="w-r">r</div>
            <div class="tile t-dark" id="w-i">i</div>
            <div class="tile t-dark" id="w-t">t</div>
            <div style="position:relative; width:136px; height:116px; display:flex; align-items:flex-start; justify-content:flex-start;">
              <div id="w-e-wrap" style="position:absolute; left:0; top:0; display:flex; flex-direction:column; align-items:center;">
                <div class="tile t-drop" id="w-e">e</div>
                <div style="font-size:21px; font-weight:900; color:#DC2626; background:#FEE2E2; border:2.5px solid #DC2626; border-radius:8px; padding:2px 8px; margin-top:6px; white-space:nowrap;">خونده نمی‌شه</div>
              </div>
              <div class="tile t-ing" id="w-ing" style="position:absolute; left:0; top:0; opacity:0;">ing</div>
              <svg id="s3-pop" width="58" height="58" viewBox="0 0 60 60" style="position:absolute; top:-42px; left:10px; opacity:0; pointer-events:none; z-index:25;"><path d="M30 2 L36 20 L56 16 L42 30 L56 44 L36 40 L30 58 L24 40 L4 44 L18 30 L4 16 L24 20 Z" fill="#F43F5E" stroke="#111111" stroke-width="4" stroke-linejoin="round"/><circle cx="30" cy="30" r="8" fill="#FACC15" stroke="#111111" stroke-width="3"/></svg>
              <div id="w-ghost-e" style="position:absolute; top:-48px; left:24px; display:inline-flex; align-items:center; gap:6px; opacity:0; pointer-events:none; z-index:24;">
                <svg width="36" height="32" viewBox="0 0 36 32" style="overflow:visible;">
                  <path d="M4 28 Q 10 6, 30 8" fill="none" stroke="#DC2626" stroke-width="3.5" stroke-dasharray="5 4" stroke-linecap="round"/>
                  <polygon points="34,8 25,3 26,13" fill="#DC2626"/>
                </svg>
                <span style="background:#FEE2E2; color:#DC2626; border:3px dashed #DC2626; border-radius:10px; padding:1px 10px; font-size:22px; font-weight:900; white-space:nowrap;"><span class="ltr" style="text-decoration:line-through; font-size:24px;">e</span> حذف شد</span>
              </div>
            </div>
          </div>

          <div id="s3-one-t" style="opacity:0; background:#DCFCE7; color:#14532D; border:4px solid #16A34A; border-radius:18px; padding:7px 22px; font-size:30px; font-weight:900;">
            فقط <span style="color:#16A34A;">یک</span> <span class="ltr" style="font-size:32px; color:#16A34A;">t</span> داره (نه <span class="ltr" style="font-size:30px; color:#DC2626; text-decoration:line-through;">writting</span>&#x200F;)
          </div>
        </div>

        <!-- Real Kinetic Letter-Tile Ejection on live AND make too! -->
        <div style="width:100%; display:flex; gap:18px;">
          <div class="card" id="s3-ex2" style="flex:1; opacity:0; padding:18px 12px; text-align:center;">
            <div style="font-size:27px; font-weight:900; color:#475569; margin-bottom:10px;"><span class="ltr" style="color:#7C3AED; font-size:29px;">live</span> ← زندگی کردن</div>
            <div class="ltr-row" style="gap:6px;">
              <span class="tile tile-sm t-dark" style="min-width:102px;">liv</span>
              <div style="position:relative; width:104px; height:66px;">
                <span class="tile tile-sm t-drop" id="lv-e" style="position:absolute; left:0; top:0;">e</span>
                <span class="tile tile-sm t-ing" id="lv-ing" style="position:absolute; left:0; top:0; opacity:0; padding:0 14px;">ing</span>
              </div>
            </div>
          </div>
          <div class="card" id="s3-ex3" style="flex:1; opacity:0; padding:18px 12px; text-align:center;">
            <div style="font-size:27px; font-weight:900; color:#475569; margin-bottom:10px;"><span class="ltr" style="color:#7C3AED; font-size:29px;">make</span> ← درست کردن</div>
            <div class="ltr-row" style="gap:6px;">
              <span class="tile tile-sm t-dark" style="min-width:112px;">mak</span>
              <div style="position:relative; width:104px; height:66px;">
                <span class="tile tile-sm t-drop" id="mk-e" style="position:absolute; left:0; top:0;">e</span>
                <span class="tile tile-sm t-ing" id="mk-ing" style="position:absolute; left:0; top:0; opacity:0; padding:0 14px;">ing</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Duo Footer: Sticker + Double-ee Exception -->
        <div class="duo-row">
          <img class="sticker-img" id="st-3" src="assets/stickers/s3_writer.png" style="width:285px; height:285px;" />
          <div class="card" id="s3-exc" style="flex:1; opacity:0; background:#FEF9C3; padding:18px 20px; text-align:center;">
            <div style="font-size:29px; font-weight:900; color:#92400E; margin-bottom:10px;">تبصره: دوتا <span class="ltr" style="color:#B45309; font-size:31px;">ee</span> حذف نمی‌شه!</div>
            <div class="ltr-row" style="gap:10px;">
              <span class="wblock wb-subj" style="font-size:38px; padding:6px 16px;">see</span>
              <span style="font-size:36px; font-weight:900; color:#111827;">→</span>
              <span class="wblock wb-ok" style="font-size:38px; padding:6px 18px;">seeing</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 4: RULE 3 (CVC DOUBLE CONSONANT) ==================== -->
    <div class="scene bg-teal" id="sc4">
      <div class="tex-ripples">
        <div class="rc" style="width:520px; height:520px;"></div>
        <div class="rc rc-dash" style="width:820px; height:820px;"></div>
        <div class="rc" style="width:1120px; height:1120px;"></div>
      </div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>

      <div class="kicker">قانون سوم • دوبل شدن حرف آخر</div>
      <div class="headline">قانون <span style="color:#FACC15;">ساندویچی</span> حروف</div>

      <div class="stage-col" style="gap:18px;">
        <!-- Beginner-Friendly Persian Formula Bar -->
        <div class="card" id="s4-formula" style="padding:18px 20px; text-align:center;">
          <div style="font-size:29px; font-weight:900; color:#0F172A; margin-bottom:12px;">فعل کوتاه یک‌بخشی با <span style="color:#0891B2;">۱ صدادار وسط ۲ بی‌صدا</span> (<span class="ltr" style="font-size:28px; color:#0891B2;">C-V-C</span>&#x200F;)</div>
          <div class="ltr-row" style="gap:12px;">
            <div id="cvc-c1" style="background:#111827; color:#FFFFFF; padding:9px 20px; border-radius:16px; border:4px solid #111111; font-size:29px; font-weight:900;">بی‌صدا</div>
            <span style="font-size:32px; font-weight:900; color:#0F172A;">+</span>
            <div id="cvc-v" style="background:#38BDF8; color:#0F172A; padding:9px 20px; border-radius:16px; border:4px solid #111111; font-size:29px; font-weight:900;">۱ صدادار</div>
            <span style="font-size:32px; font-weight:900; color:#0F172A;">+</span>
            <div id="cvc-c2" style="background:#111827; color:#FFFFFF; padding:9px 20px; border-radius:16px; border:4px solid #111111; font-size:29px; font-weight:900;">بی‌صدا</div>
          </div>
        </div>

        <!-- Hero Letter-Cloning Card: sit -> sitting -->
        <div class="card" id="s4-hero" style="padding:26px 22px 22px; display:flex; flex-direction:column; align-items:center; gap:14px;">
          <div class="card-tab">حرف آخر × ۲</div>
          <div class="vocab-pill" id="s4-v1" style="opacity:0;"><span class="ltr" style="font-size:33px; color:#0E7490;">sit</span> <span>← نشستن</span></div>

          <div class="ltr-row" style="position:relative; gap:10px; align-items:flex-start; padding-top:34px;">
            <div style="display:flex; flex-direction:column; align-items:center;">
              <div class="tile t-dark" id="sit-s">s</div>
              <div class="cvc-tag" id="tag-s" style="background:#E2E8F0; color:#0F172A; opacity:0;">بی‌صدا</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center;">
              <div class="tile t-vowel" id="sit-i">i</div>
              <div class="cvc-tag" id="tag-i" style="background:#BAE6FD; color:#0F172A; opacity:0;">صدادار</div>
            </div>
            <div style="position:relative; display:flex; flex-direction:column; align-items:center;">
              <svg width="92" height="38" viewBox="0 0 92 38" style="position:absolute; top:-34px; left:34px; overflow:visible; pointer-events:none; z-index:22;">
                <path id="sit-copy-arc" d="M 4 32 Q 44 -6, 80 26" fill="none" stroke="#7C3AED" stroke-width="5.5" stroke-linecap="round" stroke-dasharray="120" stroke-dashoffset="120"/>
                <polygon id="sit-copy-head" points="86,32 72,29 81,18" fill="#7C3AED" style="opacity:0;"/>
              </svg>
              <div class="tile t-dark" id="sit-t1">t</div>
              <div class="cvc-tag" id="tag-t1" style="background:#E2E8F0; color:#0F172A; opacity:0;">بی‌صدا</div>
            </div>
            <div style="position:relative; display:flex; flex-direction:column; align-items:center;">
              <div class="tile t-clone" id="sit-t2" style="opacity:0;">t</div>
              <div class="cvc-tag" id="tag-t2" style="background:#EDE9FE; color:#5B21B6; opacity:0;">دوبل ×۲</div>
              <div class="comic-burst-tag" id="s4-x2" style="top:-52px; left:-4px; font-size:27px; background:#7C3AED; color:#FFFFFF;">×۲</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center;">
              <div class="tile t-ing" id="sit-ing" style="opacity:0;">ing</div>
            </div>
          </div>
          <!-- Visual Sandwich Bracket connecting left C & right C around middle V -->
          <div id="sit-sandwich" style="opacity:0; display:flex; flex-direction:column; align-items:center; margin-top:-6px; width:100%; direction:ltr;">
            <svg width="236" height="22" viewBox="0 0 236 22" style="margin-right:226px; overflow:visible;">
              <path id="sit-sand-path" d="M 14 2 L 14 16 L 222 16 L 222 2" fill="none" stroke="#0891B2" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="260" stroke-dashoffset="260"/>
            </svg>
            <div style="direction:rtl; background:#CFFAFE; color:#0E7490; border:3px solid #0891B2; border-radius:999px; padding:2px 18px; font-size:23px; font-weight:900; margin-top:3px; margin-right:226px;">ساندویچِ ۱ صدادار وسط ۲ بی‌صدا!</div>
          </div>
        </div>

        <!-- Duo Bottom: Runner Sticker + Real Kinetic Cloning on run & swim! -->
        <div class="duo-row" style="align-items:center;">
          <img class="sticker-img" id="st-4" src="assets/stickers/s4_runner.png" style="width:270px; height:270px;" />
          <div style="flex:1; display:flex; flex-direction:column; gap:14px;">
            <div class="card" id="s4-run" style="opacity:0; padding:14px 18px; display:flex; align-items:center; justify-content:space-between;">
              <div style="font-size:27px; font-weight:900; color:#475569;">دویدن</div>
              <div class="ltr-row" style="gap:5px;">
                <span class="tile tile-xs t-dark">r</span>
                <span class="tile tile-xs t-vowel">u</span>
                <span class="tile tile-xs t-dark">n</span>
                <span class="tile tile-xs t-clone" id="run-n2" style="opacity:0;">n</span>
                <span class="tile tile-xs t-ing" id="run-ing" style="opacity:0; padding:0 12px;">ing</span>
              </div>
            </div>
            <div class="card" id="s4-swim" style="opacity:0; padding:14px 18px; display:flex; align-items:center; justify-content:space-between;">
              <div style="font-size:27px; font-weight:900; color:#475569;">شنا کردن</div>
              <div class="ltr-row" style="gap:4px;">
                <span class="tile tile-xs t-dark" style="min-width:64px;">sw</span>
                <span class="tile tile-xs t-vowel">i</span>
                <span class="tile tile-xs t-dark">m</span>
                <span class="tile tile-xs t-clone" id="sw-m2" style="opacity:0;">m</span>
                <span class="tile tile-xs t-ing" id="sw-ing" style="opacity:0; padding:0 12px;">ing</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5: 3 BIG EXAM TRAPS ==================== -->
    <div class="scene bg-orange" id="sc5">
      <div class="tex-bands drift-b"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>
      <div class="hazard-tape" style="top:1488px; transform:rotate(1.1deg);"></div>

      <div class="kicker">هشدار امتحانی</div>
      <div class="headline">این <span style="color:#FEF08A;">۳ تله</span> رو نخوری!</div>

      <div class="stage-col" style="top:305px; height:1155px; gap:16px;">
        <div class="duo-row">
          <img class="sticker-img" id="st-5" src="assets/stickers/s5_traps.png" style="width:225px; height:225px;" />
          <div class="speech-bubble" style="flex:1; background:#FEF9C3;">هر فعلی رو <span style="color:#DC2626;">الکی دوبل نکن!</span></div>
        </div>

        <!-- Trap 1: 2 Vowels together (beat-by-beat reveals + high-contrast white/red error pill) -->
        <div class="trap-row" id="tr-1">
          <div style="font-size:29px; font-weight:900; color:#C2410C;">۱. دوتا صدادار کنار هم ← دوبل نداریم!</div>
          <div class="ltr-row" style="justify-content:space-around;">
            <div id="tr1-a" style="opacity:0; display:flex; flex-direction:column; align-items:center; gap:4px;">
              <span class="wblock wb-ok" style="font-size:36px; padding:5px 15px;">r<span id="tr1-ea" style="display:inline-block; background:#FACC15; color:#111111; border-radius:8px; padding:0 5px; margin:0 2px;">ea</span>ding</span>
              <span style="font-size:20px; font-weight:900; color:#15803D; background:#DCFCE7; border:2px solid #16A34A; border-radius:8px; padding:1px 10px;">۲ صدادار</span>
            </div>
            <div id="tr1-b" style="opacity:0; display:flex; flex-direction:column; align-items:center; gap:4px;">
              <span class="wblock wb-ok" style="font-size:36px; padding:5px 15px;">b<span id="tr1-oo" style="display:inline-block; background:#FACC15; color:#111111; border-radius:8px; padding:0 5px; margin:0 2px;">oo</span>king</span>
              <span style="font-size:20px; font-weight:900; color:#15803D; background:#DCFCE7; border:2px solid #16A34A; border-radius:8px; padding:1px 10px;">۲ صدادار</span>
            </div>
            <div class="pen-strike" id="tr1-c" style="opacity:0;">
              <span class="wblock wb-err-clean" style="font-size:36px; padding:6px 16px;">rea<span style="color:#DC2626;">dd</span>ing</span>
              <svg viewBox="0 0 210 66" preserveAspectRatio="none">
                <path id="tr-st1" d="M6 56 L204 10" stroke="#DC2626" stroke-width="6.5" stroke-linecap="round" fill="none" stroke-dasharray="230" stroke-dashoffset="230"/>
              </svg>
            </div>
          </div>
        </div>

        <!-- Trap 2: w / x / y never double (with beginner sandwich-lock insight!) -->
        <div class="trap-row" id="tr-2">
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
            <div style="font-size:29px; font-weight:900; color:#C2410C;">۲. حروف <span class="ltr" style="color:#111827; font-size:31px;">w , x , y</span> دوبل نمی‌شن!</div>
            <div style="display:inline-flex; align-items:center; gap:7px; font-size:22px; font-weight:900; color:#1E293B; background:#FEF9C3; border:3px solid #111111; border-radius:12px; padding:3px 12px; white-space:nowrap;">
              <svg id="tr2-lock" width="24" height="24" viewBox="0 0 24 24" style="flex-shrink:0; opacity:0;">
                <path d="M7 11V7a5 5 0 0 1 10 0v4" fill="none" stroke="#111111" stroke-width="2.6" stroke-linecap="round"/>
                <rect x="4" y="11" width="16" height="11" rx="3" fill="#FACC15" stroke="#111111" stroke-width="2.6"/>
                <circle cx="12" cy="16.5" r="1.8" fill="#111111"/>
              </svg>
              <span>با اینکه ساندویچیه، قفله!</span>
            </div>
          </div>
          <div class="ltr-row" style="justify-content:space-around;">
            <span class="wblock wb-ok" id="tr2-a" style="opacity:0; font-size:36px; padding:5px 15px;">pla<span style="display:inline-block; background:#FACC15; color:#111111; border:3px solid #111111; border-radius:9px; padding:0 6px; margin:0 2px;">y</span>ing</span>
            <span class="wblock wb-ok" id="tr2-b" style="opacity:0; font-size:36px; padding:5px 15px;">fi<span style="display:inline-block; background:#FACC15; color:#111111; border:3px solid #111111; border-radius:9px; padding:0 6px; margin:0 2px;">x</span>ing</span>
            <div class="pen-strike" id="tr2-c" style="opacity:0;">
              <span class="wblock wb-err-clean" style="font-size:36px; padding:6px 16px;">pla<span style="color:#DC2626;">yy</span>ing</span>
              <svg viewBox="0 0 210 66" preserveAspectRatio="none">
                <path id="tr-st2" d="M6 56 L204 10" stroke="#DC2626" stroke-width="6.5" stroke-linecap="round" fill="none" stroke-dasharray="230" stroke-dashoffset="230"/>
              </svg>
            </div>
          </div>
        </div>

        <!-- Trap 3: y is NEVER dropped -->
        <div class="trap-row" id="tr-3">
          <div style="font-size:29px; font-weight:900; color:#C2410C;">۳. حرف <span class="ltr" style="color:#111827; font-size:31px;">y</span> موقع <span class="ltr" style="font-size:29px;">-ing</span> هرگز حذف نمی‌شه!</div>
          <div class="ltr-row" style="justify-content:space-around;">
            <span class="wblock wb-subj" id="tr3-a" style="opacity:0; font-size:37px; padding:6px 16px;">stud<span style="color:#38BDF8;">y</span></span>
            <span style="font-size:36px; font-weight:900; color:#111827;">→</span>
            <span class="wblock wb-ok" id="tr3-b" style="opacity:0; font-size:37px; padding:6px 16px;">stud<span style="color:#FDE047;">y</span>ing</span>
            <div class="pen-strike" id="tr3-c" style="opacity:0;">
              <span class="wblock wb-err-clean" style="font-size:36px; padding:6px 16px;">stud<span style="color:#DC2626;">ii</span>ng</span>
              <svg viewBox="0 0 210 66" preserveAspectRatio="none">
                <path id="tr-st3" d="M6 56 L204 10" stroke="#DC2626" stroke-width="6.5" stroke-linecap="round" fill="none" stroke-dasharray="230" stroke-dashoffset="230"/>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: CHEAT SHEET + COMMENT CHALLENGE ==================== -->
    <div class="scene bg-green" id="sc6">
      <div class="comic-burst gold"></div>
      <div class="tex-dots drift-a"></div>
      <div class="tex-vignette"></div>
      <div class="comic-frame"></div>

      <div class="kicker">تقلب‌نامه + چالش کامنتی</div>
      <div class="headline">سیو کن و <span style="color:#FACC15;">جواب بده!</span></div>

      <div class="stage-col" style="gap:18px;">
        <!-- Saveable 3-Line Cheat Sheet (revealed 1-by-1 beat-by-beat!) -->
        <div class="card" id="s6-cheat" style="padding:26px 22px 18px; display:flex; flex-direction:column; gap:11px;">
          <div class="card-tab">خلاصه شب امتحان</div>
          <div class="cheat-row" id="ch-1">
            <span>۱. حالت عادی ← فقط <span class="ltr" style="color:#059669; font-size:30px;">+ ing</span></span>
            <span class="ltr" style="background:#FEF9C3; padding:4px 14px; border-radius:12px; border:3px solid #111111; font-size:30px;">speaking</span>
          </div>
          <div class="cheat-row" id="ch-2">
            <span>۲. تک <span class="ltr" style="color:#7C3AED; font-size:30px;">e</span> ناخوانا ← حذف <span class="ltr" style="font-size:28px;">e</span></span>
            <span class="ltr" style="background:#EDE9FE; padding:4px 14px; border-radius:12px; border:3px solid #111111; font-size:30px;">writing</span>
          </div>
          <div class="cheat-row" id="ch-3">
            <span>۳. کوتاهِ ساندویچی ← دوبل (جز <span class="ltr" style="font-size:27px;">w,x,y</span>&#x200F;)</span>
            <span class="ltr" style="background:#CFFAFE; padding:4px 14px; border-radius:12px; border:3px solid #111111; font-size:30px;">sitting</span>
          </div>
        </div>

        <!-- Merged 3-Option Comment Challenge (ZERO Spoiler + Beginner Clue!) -->
        <div class="card" id="s6-chal" style="opacity:0; background:#FEF9C3; padding:22px 22px; display:flex; flex-direction:column; gap:14px;">
          <div class="duo-row" style="gap:16px;">
            <img class="sticker-img" id="st-6" src="assets/stickers/s6_cta.png" style="width:200px; height:200px;" />
            <div style="flex:1; display:flex; flex-direction:column; gap:9px; align-items:center;">
              <div style="font-size:33px; font-weight:900; color:#111827; text-align:center;">املای درستِ کدوم گزینه‌ست؟</div>
              <div class="ltr-row" style="background:#111827; padding:9px 22px; border-radius:20px; border:4px solid #111111;">
                <span class="ltr" style="font-size:42px; color:#FFFFFF;">stop</span>
                <span style="font-size:38px; color:#FACC15; font-weight:900;">+</span>
                <span class="ltr" style="font-size:42px; color:#FACC15;">ing</span>
                <span style="font-size:38px; color:#FFFFFF; font-weight:900;">= ?</span>
              </div>
              <div style="background:#FFFFFF; color:#0F766E; border:3px solid #0F766E; border-radius:999px; padding:3px 18px; font-size:25px; font-weight:900;">
                سرنخ: ۳ حرف آخرش رو چک کن!
              </div>
            </div>
          </div>

          <div style="display:flex; gap:14px; width:100%; direction:ltr;">
            <div class="opt-pill" id="op-a"><div class="opt-letter">A</div><div class="opt-word">stoping</div></div>
            <div class="opt-pill" id="op-b"><div class="opt-letter">B</div><div class="opt-word">stopping</div></div>
            <div class="opt-pill" id="op-c"><div class="opt-letter">C</div><div class="opt-word">stopeing</div></div>
          </div>

          <div id="s6-cta-bar" style="opacity:0; background:#111827; color:#FACC15; font-size:30px; font-weight:900; padding:11px 20px; border-radius:18px; text-align:center; border:4px solid #111111;">
            کامنت کن • بفرست برای هم‌کلاسیت • فالو برای ویدیوی بعد
          </div>
        </div>
      </div>
    </div>

  </div><!-- /camera-rig -->

  <!-- Persistent Minimal Chrome -->
  <div class="progress-track"><div id="progress-fill"></div></div>
  <div class="top-watermark"><span class="wm-handle">@Prospect.pro</span><span>• پایه نهم</span></div>
  <div class="bottom-bar"></div>
  <div id="sub-wrap">
{sub_divs}
  </div>
</div>

<script>
const TOTAL = {TOTAL_DUR:.2f};
const tl = gsap.timeline({{ paused:true }});

// Progress bar + ultra-calm ambient drift (zero visual distraction during teaching)
tl.to("#progress-fill", {{ width:"100%", duration:TOTAL, ease:"none" }}, 0);
tl.to(".drift-a", {{ x:16, y:12, duration:TOTAL, ease:"none" }}, 0);
tl.to(".drift-b", {{ x:-14, y:10, duration:TOTAL, ease:"none" }}, 0);

// Stickers stay calm & steady during lesson (no bobbing competition with letter tiles)

function switchScene(prev, next, at, mode="rise") {{
  tl.to(prev, {{ opacity:0, duration:0.22, ease:"power2.in" }}, at - 0.12);
  if (mode === "punch") {{
    tl.fromTo(next, {{ opacity:0, scale:1.10 }}, {{ opacity:1, scale:1, duration:0.30, ease:"back.out(1.4)", immediateRender:false }}, at);
  }} else if (mode === "whip") {{
    tl.fromTo(next, {{ opacity:0, x:180 }}, {{ opacity:1, x:0, duration:0.32, ease:"power3.out", immediateRender:false }}, at);
  }} else if (mode === "drop") {{
    tl.fromTo(next, {{ opacity:0, y:-90 }}, {{ opacity:1, y:0, duration:0.34, ease:"back.out(1.3)", immediateRender:false }}, at);
  }} else {{
    tl.fromTo(next, {{ opacity:0, y:50 }}, {{ opacity:1, y:0, duration:0.32, ease:"power2.out", immediateRender:false }}, at);
  }}
}}

// ===== SCENE 1: HOOK (0.00 -> 10.352) — Explore Whisper Word-Synced =====
tl.to("#hk-ring", {{ rotation:90, duration:10.4, ease:"none" }}, 0);
tl.to("#hk-opt-a", {{ scale:1.06, y:-6, duration:0.24, yoyo:true, repeat:1, ease:"power2.out" }}, 3.02);
tl.to("#hk-opt-b", {{ scale:1.06, y:-6, duration:0.24, yoyo:true, repeat:1, ease:"power2.out" }}, 4.30);
tl.to("#hk-strike-a", {{ strokeDashoffset:0, duration:0.24, ease:"power2.out" }}, 5.98);
tl.to("#hk-strike-b", {{ strokeDashoffset:0, duration:0.24, ease:"power2.out" }}, 6.12);
tl.to("#hk-bub", {{ opacity:0, scale:0.6, duration:0.16, ease:"power2.in" }}, 6.12);
tl.fromTo("#hk-stamp", {{ opacity:0, scale:1.8, rotation:-12 }}, {{ opacity:1, scale:1, rotation:-4.2, duration:0.28, ease:"back.out(1.8)", immediateRender:false }}, 6.28);
tl.to("#camera-rig", {{ x:-7, duration:0.05, yoyo:true, repeat:5, ease:"none" }}, 6.08);
tl.to("#camera-rig", {{ x:0, duration:0.05 }}, 6.42);
tl.fromTo("#hk-teaser", {{ opacity:0, y:24, scale:0.9 }}, {{ opacity:1, y:0, scale:1, duration:0.30, ease:"back.out(1.6)", immediateRender:false }}, 7.16);

// ===== SCENE 2: 5 VOWELS + RULE 1 (10.552 -> 25.649) — Explore Whisper Word-Synced =====
tl.set(["#s2-vowels-card", "#s2-rule-row"], {{ y:190 }}, {s2 - 0.15:.3f});
tl.set("#s2-vowels-card", {{ scale:1.04 }}, {s2 - 0.15:.3f});
switchScene("#sc1", "#sc2", {s2:.3f}, "rise");
const vowels = ["#vw-a","#vw-e","#vw-i","#vw-o","#vw-u"];
const vwTimes = [12.61, 13.09, 13.57, 14.03, 14.30];
tl.to(vowels, {{ opacity:0.32, duration:0.16 }}, 12.35);
vowels.forEach((v, i) => {{
  tl.to(v, {{ opacity:1, scale:1.22, backgroundColor:"#FACC15", duration:0.18, ease:"back.out(2)" }}, vwTimes[i]);
  tl.to(v, {{ scale:1.0, backgroundColor:"#38BDF8", duration:0.16 }}, vwTimes[i] + 0.28);
}});
tl.to(vowels, {{ opacity:1, scale:1, duration:0.18 }}, 14.70);

// One-focal-point: glide vowels up AND dim vowels card when Rule 1 starts (14.93)
tl.to("#s2-vw-bub", {{ opacity:0, scale:0.85, duration:0.20, ease:"power2.in" }}, 14.80);
tl.to(["#s2-vowels-card", "#s2-rule-row"], {{ y:0, scale:1, duration:0.38, ease:"power3.out" }}, 14.90);
tl.to("#s2-vowels-card", {{ opacity:0.32, duration:0.28 }}, 15.05);
tl.fromTo("#s2-rule-box", {{ opacity:0, x:-36 }}, {{ opacity:1, x:0, duration:0.32, ease:"back.out(1.4)", immediateRender:false }}, 15.05);

// Ex 1: speak (19.25) -> speaking (19.98)
tl.fromTo("#s2-ex1", {{ opacity:0, y:24 }}, {{ opacity:1, y:0, duration:0.24, ease:"power2.out", immediateRender:false }}, 19.20);
tl.fromTo("#s2-ex1-ing", {{ opacity:0, x:70, scaleX:1.18, scaleY:0.86 }}, {{ opacity:1, x:0, scaleX:1, scaleY:1, duration:0.28, ease:"back.out(1.8)", immediateRender:false }}, 19.95);
tl.fromTo("#s2-sp1", {{ opacity:0, scale:0.4, rotation:-12 }}, {{ opacity:1, scale:1, rotation:6, duration:0.18, ease:"back.out(2)", immediateRender:false }}, 20.08);
tl.to("#s2-sp1", {{ opacity:0, scale:0.7, duration:0.18 }}, 20.55);

// Ex 2: dim speak card -> work (20.86) -> working (21.54)
tl.to("#s2-ex1", {{ opacity:0.35, duration:0.22 }}, 20.75);
tl.fromTo("#s2-ex2", {{ opacity:0, y:24 }}, {{ opacity:1, y:0, duration:0.24, ease:"power2.out", immediateRender:false }}, 20.85);
tl.fromTo("#s2-ex2-ing", {{ opacity:0, x:70, scaleX:1.18, scaleY:0.86 }}, {{ opacity:1, x:0, scaleX:1, scaleY:1, duration:0.28, ease:"back.out(1.8)", immediateRender:false }}, 21.52);
tl.fromTo("#s2-sp2", {{ opacity:0, scale:0.4, rotation:-12 }}, {{ opacity:1, scale:1, rotation:6, duration:0.18, ease:"back.out(2)", immediateRender:false }}, 21.65);
tl.to("#s2-sp2", {{ opacity:0, scale:0.7, duration:0.18 }}, 22.15);

// ===== SCENE 3: RULE 2 DROP SILENT -e (25.849 -> 42.575) — Explore Whisper Word-Synced =====
tl.set("#s3-hero", {{ y:155, scale:1.05 }}, {s3 - 0.15:.3f});
switchScene("#sc2", "#sc3", {s3:.3f}, "whip");
// write (32.79)
tl.fromTo("#s3-v1", {{ opacity:0, scale:0.85 }}, {{ opacity:1, scale:1, duration:0.24, ease:"back.out(1.6)", immediateRender:false }}, 32.70);
// e ejects (33.15 -> 33.65)
tl.to("#w-e-wrap", {{ scaleY:0.78, scaleX:1.16, y:10, duration:0.14, ease:"power2.inOut" }}, 33.10);
tl.to("#w-e-wrap", {{ y:-135, x:60, rotation:32, scaleX:0.55, scaleY:0.55, opacity:0, duration:0.40, ease:"power2.in" }}, 33.32);
tl.fromTo("#s3-pop", {{ opacity:0, scale:0.4, rotation:-14 }}, {{ opacity:1, scale:1.05, rotation:8, duration:0.18, ease:"back.out(2.2)", immediateRender:false }}, 33.38);
tl.to("#s3-pop", {{ opacity:0, y:-20, duration:0.20 }}, 33.90);
// writing (33.83)
tl.fromTo("#w-ing", {{ opacity:0, x:80, scale:0.82 }}, {{ opacity:1, x:0, scale:1, duration:0.30, ease:"back.out(1.7)", immediateRender:false }}, 33.75);
tl.fromTo("#w-ghost-e", {{ opacity:0, y:10 }}, {{ opacity:1, y:0, duration:0.24, ease:"power2.out", immediateRender:false }}, 33.85);
tl.to(["#w-w","#w-r","#w-i","#w-t","#w-ing"], {{ y:-10, duration:0.12, stagger:0.03, yoyo:true, repeat:1, ease:"sine.inOut" }}, 33.95);
// 'فقط با یک t' (34.31)
tl.to("#w-t", {{ backgroundColor:"#16A34A", scale:1.14, duration:0.22, yoyo:true, repeat:1 }}, 34.30);
tl.fromTo("#s3-one-t", {{ opacity:0, y:14 }}, {{ opacity:1, y:0, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 34.31);

// One-focal-point: glide & dim write hero -> live (35.65) -> living (36.59)
tl.to("#s3-hero", {{ y:0, scale:1, opacity:0.34, duration:0.34, ease:"power3.out" }}, 35.20);
tl.fromTo("#s3-ex2", {{ opacity:0, y:22 }}, {{ opacity:1, y:0, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 35.40);
tl.to("#lv-e", {{ y:-75, x:32, rotation:28, scale:0.5, opacity:0, duration:0.32, ease:"power2.in" }}, 36.15);
tl.fromTo("#lv-ing", {{ opacity:0, x:50, scale:0.8 }}, {{ opacity:1, x:0, scale:1, duration:0.28, ease:"back.out(1.7)", immediateRender:false }}, 36.48);

// Dim live -> make (37.03) -> making (37.87)
tl.to("#s3-ex2", {{ opacity:0.34, duration:0.20 }}, 36.98);
tl.fromTo("#s3-ex3", {{ opacity:0, y:22 }}, {{ opacity:1, y:0, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 37.03);
tl.to("#mk-e", {{ y:-75, x:32, rotation:28, scale:0.5, opacity:0, duration:0.32, ease:"power2.in" }}, 37.48);
tl.fromTo("#mk-ing", {{ opacity:0, x:50, scale:0.8 }}, {{ opacity:1, x:0, scale:1, duration:0.28, ease:"back.out(1.7)", immediateRender:false }}, 37.80);

// Dim make -> exception see (38.73 -> 41.85)
tl.to("#s3-ex3", {{ opacity:0.34, duration:0.22 }}, 38.68);
tl.fromTo("#s3-exc", {{ opacity:0, scale:0.88 }}, {{ opacity:1, scale:1, duration:0.30, ease:"back.out(1.5)", immediateRender:false }}, 39.20);
tl.to("#s3-exc", {{ scale:1.05, duration:0.20, yoyo:true, repeat:1, ease:"power2.out" }}, 41.70);

// ===== SCENE 4: RULE 3 CVC DOUBLE (42.775 -> 65.309) — Explore Whisper Word-Synced =====
switchScene("#sc3", "#sc4", {s4:.3f}, "whip");
// 'بی‌صدا (48.31)، صدادار (48.80)، بی‌صدا (49.30)'
tl.to(["#cvc-c1","#cvc-v","#cvc-c2"], {{ opacity:0.30, duration:0.16 }}, 48.05);
tl.to("#cvc-c1", {{ opacity:1, scale:1.12, duration:0.18 }}, 48.30);
tl.to("#cvc-c1", {{ opacity:0.42, scale:1, duration:0.14 }}, 48.72);
tl.to("#cvc-v",  {{ opacity:1, scale:1.14, duration:0.18 }}, 48.80);
tl.to("#cvc-v",  {{ opacity:0.42, scale:1, duration:0.14 }}, 49.22);
tl.to("#cvc-c2", {{ opacity:1, scale:1.12, duration:0.18 }}, 49.30);
tl.to(["#cvc-c1","#cvc-v","#cvc-c2"], {{ opacity:1, scale:1, duration:0.20 }}, 49.90);

// One-focal-point: dim formula bar when sit starts (51.52)
tl.to("#s4-formula", {{ opacity:0.34, duration:0.26 }}, 51.45);
tl.fromTo("#s4-v1", {{ opacity:0, scale:0.85 }}, {{ opacity:1, scale:1, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 51.60);
// 'یک صدادار (52.82) وسط دوتا بی‌صدا (53.60)'
tl.to("#sit-i", {{ scale:1.16, y:-8, duration:0.18, yoyo:true, repeat:1 }}, 52.80);
tl.to("#tag-i", {{ opacity:1, duration:0.16 }}, 52.80);
tl.to(["#sit-s","#sit-t1"], {{ scale:1.14, y:-6, duration:0.18, yoyo:true, repeat:1 }}, 53.55);
tl.to(["#tag-s","#tag-t1"], {{ opacity:1, duration:0.16 }}, 53.55);
tl.to("#sit-sandwich", {{ opacity:1, duration:0.14 }}, 53.70);
tl.to("#sit-sand-path", {{ strokeDashoffset:0, duration:0.30, ease:"power2.out" }}, 53.75);
// 'پس t دوبل می‌شه (54.40) و می‌شه sitting (55.42)'
tl.to("#sit-copy-arc", {{ strokeDashoffset:0, duration:0.26, ease:"power2.out" }}, 54.35);
tl.to("#sit-copy-head", {{ opacity:1, duration:0.10 }}, 54.58);
tl.fromTo("#sit-t2", {{ opacity:0, scale:0.3, x:-28 }}, {{ opacity:1, scale:1, x:0, duration:0.28, ease:"back.out(2.0)", immediateRender:false }}, 54.50);
tl.fromTo("#s4-x2", {{ opacity:0, scale:0.4, rotation:-12 }}, {{ opacity:1, scale:1.06, rotation:6, duration:0.18, ease:"back.out(2.2)", immediateRender:false }}, 54.55);
tl.to("#s4-x2", {{ opacity:0, y:-16, duration:0.18 }}, 55.10);
tl.to("#tag-t2", {{ opacity:1, duration:0.18 }}, 54.58);
tl.fromTo("#sit-ing", {{ opacity:0, x:55 }}, {{ opacity:1, x:0, duration:0.28, ease:"back.out(1.7)", immediateRender:false }}, 55.28);
tl.to("#camera-rig", {{ scale:1.03, duration:0.15, yoyo:true, repeat:1, ease:"power2.out" }}, 55.38);
tl.to(["#sit-s","#sit-i","#sit-t1","#sit-t2","#sit-ing"], {{ y:-9, duration:0.11, stagger:0.03, yoyo:true, repeat:1, ease:"sine.inOut" }}, 55.48);

// Dim sit hero -> run (56.00) -> running (57.16)
tl.to("#s4-hero", {{ opacity:0.32, duration:0.22 }}, 55.92);
tl.fromTo("#s4-run", {{ opacity:0, x:-36 }}, {{ opacity:1, x:0, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 56.00);
tl.fromTo("#run-n2", {{ opacity:0, scale:0.3, x:-16 }}, {{ opacity:1, scale:1, x:0, duration:0.24, ease:"back.out(2.0)", immediateRender:false }}, 56.72);
tl.fromTo("#run-ing", {{ opacity:0, x:36 }}, {{ opacity:1, x:0, duration:0.24, ease:"back.out(1.7)", immediateRender:false }}, 57.08);

// Dim run -> swim (57.59) -> swimming (58.47)
tl.to("#s4-run", {{ opacity:0.32, duration:0.20 }}, 57.52);
tl.fromTo("#s4-swim", {{ opacity:0, x:-36 }}, {{ opacity:1, x:0, duration:0.24, ease:"back.out(1.5)", immediateRender:false }}, 57.59);
tl.fromTo("#sw-m2", {{ opacity:0, scale:0.3, x:-16 }}, {{ opacity:1, scale:1, x:0, duration:0.24, ease:"back.out(2.0)", immediateRender:false }}, 58.12);
tl.fromTo("#sw-ing", {{ opacity:0, x:36 }}, {{ opacity:1, x:0, duration:0.24, ease:"back.out(1.7)", immediateRender:false }}, 58.42);

// Myth-Buster micro-shake on 'نه!' (61.43)
tl.to("#camera-rig", {{ x:-6, duration:0.05, yoyo:true, repeat:5, ease:"none" }}, 61.43);
tl.to("#camera-rig", {{ x:0, duration:0.05 }}, 61.75);

// ===== SCENE 5: 3 RAPID-FIRE EXAM TRAPS (65.509 -> 80.107) — Explore Whisper Word-Synced =====
switchScene("#sc4", "#sc5", {s5:.3f}, "punch");
// Trap 1: 65.85 | read (67.91) | دوبل نمی‌شه (68.25) | reading (69.37)
tl.fromTo("#tr-1", {{ opacity:0, y:26 }}, {{ opacity:1, y:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 65.80);
tl.fromTo("#tr1-a", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 67.85);
tl.to("#tr1-ea", {{ scale:1.28, y:-4, duration:0.20, yoyo:true, repeat:1, ease:"power2.out" }}, 68.00);
tl.fromTo("#tr1-b", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 68.05);
tl.fromTo("#tr1-c", {{ opacity:0, scale:0.85 }}, {{ opacity:1, scale:1, duration:0.20, immediateRender:false }}, 68.18);
tl.to("#tr-st1", {{ strokeDashoffset:0, duration:0.24, ease:"power2.out" }}, 68.25);
tl.to("#tr1-a", {{ scale:1.08, duration:0.18, yoyo:true, repeat:1 }}, 69.35);

// Trap 2: dim Trap 1 at 70.12 | w,x,y lock (71.19) | دوبل نمی‌شن (72.49) | playing (73.89) | fixing (75.09)
tl.to("#tr-1", {{ opacity:0.30, duration:0.22 }}, 70.10);
tl.fromTo("#tr-2", {{ opacity:0, y:26 }}, {{ opacity:1, y:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 70.19);
tl.fromTo("#tr2-lock", {{ opacity:0, scale:2.0, rotation:-16 }}, {{ opacity:1, scale:1, rotation:0, duration:0.28, ease:"back.out(2.0)", immediateRender:false }}, 71.19);
tl.fromTo("#tr2-c", {{ opacity:0, scale:0.85 }}, {{ opacity:1, scale:1, duration:0.20, immediateRender:false }}, 72.35);
tl.to("#tr-st2", {{ strokeDashoffset:0, duration:0.24, ease:"power2.out" }}, 72.49);
tl.fromTo("#tr2-a", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 73.60);
tl.fromTo("#tr2-b", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 74.85);

// Trap 3: dim Trap 2 at 75.88 | حذف نمی‌شه (78.25) | study (79.09) -> studying (79.61)
tl.to("#tr-2", {{ opacity:0.30, duration:0.22 }}, 75.85);
tl.fromTo("#tr-3", {{ opacity:0, y:26 }}, {{ opacity:1, y:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 75.93);
tl.fromTo("#tr3-c", {{ opacity:0, scale:0.85 }}, {{ opacity:1, scale:1, duration:0.20, immediateRender:false }}, 78.05);
tl.to("#tr-st3", {{ strokeDashoffset:0, duration:0.24, ease:"power2.out" }}, 78.25);
tl.fromTo("#tr3-a", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 79.00);
tl.fromTo("#tr3-b", {{ opacity:0, scale:0.8 }}, {{ opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)", immediateRender:false }}, 79.55);

// ===== SCENE 6: SAVEABLE CHEAT SHEET + COMMENT CHALLENGE (80.307 -> 96.07) — Explore Whisper Word-Synced =====
switchScene("#sc5", "#sc6", {s6:.3f}, "drop");
tl.fromTo("#ch-1", {{ opacity:0, x:30 }}, {{ opacity:1, x:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 82.53);
tl.fromTo("#ch-2", {{ opacity:0, x:30 }}, {{ opacity:1, x:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 83.85);
tl.fromTo("#ch-3", {{ opacity:0, x:30 }}, {{ opacity:1, x:0, duration:0.26, ease:"back.out(1.4)", immediateRender:false }}, 85.41);

// One-focal-point: dim cheat sheet right at 'حالا نوبت توئه' (86.93)
tl.to("#s6-cheat", {{ opacity:0.32, duration:0.26 }}, 86.85);
tl.fromTo("#s6-chal", {{ opacity:0, y:34, scale:0.94 }}, {{ opacity:1, y:0, scale:1, duration:0.32, ease:"back.out(1.5)", immediateRender:false }}, 86.93);
tl.fromTo("#op-a", {{ opacity:0, y:16 }}, {{ opacity:1, y:0, duration:0.20, ease:"back.out(1.7)", immediateRender:false }}, 89.79);
tl.fromTo("#op-b", {{ opacity:0, y:16 }}, {{ opacity:1, y:0, duration:0.20, ease:"back.out(1.7)", immediateRender:false }}, 90.13);
tl.fromTo("#op-c", {{ opacity:0, y:16 }}, {{ opacity:1, y:0, duration:0.20, ease:"back.out(1.7)", immediateRender:false }}, 90.49);
tl.fromTo("#s6-cta-bar", {{ opacity:0, y:16 }}, {{ opacity:1, y:0, duration:0.24, ease:"power2.out", immediateRender:false }}, 91.03);
// Equal-weight non-spoiling A -> B -> C scan pulse + gentle CTA glow
tl.to(["#op-a","#op-b","#op-c"], {{ scale:1.06, y:-6, duration:0.20, stagger:0.24, yoyo:true, repeat:1, ease:"sine.inOut" }}, 92.00);
tl.to("#s6-cta-bar", {{ scale:1.03, duration:0.40, yoyo:true, repeat:2, ease:"sine.inOut" }}, 91.60);

// ===== LIVE SUBTITLES =====
{sub_js}

window.__timelines = {{ 'prospect-p18-ing-explore': tl }};
window.__hf = {{
  duration: TOTAL,
  fps: 30,
  width: 1080,
  height: 1920,
  seek(t) {{ tl.time(t); }}
}};
</script>
</body>
</html>
'''

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(HTML)

banned = ["طلایی", "بی‌نقص", "جادویی", "نداره", "قسمت"]
found_banned = [w for w in banned if w in HTML]
headlines = re.findall(r'class="headline"[^>]*>(.*?)</div>', HTML, re.S)
kasre_in_hl = [h for h in headlines if "\u0650" in h]
print(f"Wrote {OUT_HTML} ({len(HTML)} bytes, TOTAL_DUR={TOTAL_DUR}s)")
print("Banned words found:", found_banned)
print("Kasre in Lalezar headlines:", kasre_in_hl)
assert not found_banned, f"Banned words present: {found_banned}"
assert not kasre_in_hl, f"Kasre in headlines: {kasre_in_hl}"
print("AUTOMATED HYGIENE AUDIT: 100% PASS")
