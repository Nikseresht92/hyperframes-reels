import os, json

PROJ = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d/intermediate/reel-grammar9-l1-part8-v3"
COMP_DIR = os.path.join(PROJ, "compositions")
os.makedirs(COMP_DIR, exist_ok=True)

# Shared @font-face CSS (relative assets/... paths per HyperFrames contract)
FONTS_CSS = """
@font-face {
  font-family: 'Andika';
  src: url('assets/fonts/Andika-Regular.ttf') format('truetype');
  font-weight: 400;
  font-style: normal;
}
@font-face {
  font-family: 'Andika';
  src: url('assets/fonts/Andika-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
}
@font-face {
  font-family: 'Vazirmatn';
  src: url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
}
@font-face {
  font-family: 'Vazirmatn';
  src: url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2');
  font-weight: 700;
  font-style: normal;
}
@font-face {
  font-family: 'Vazirmatn';
  src: url('assets/fonts/Vazirmatn-Black.woff2') format('woff2');
  font-weight: 900;
  font-style: normal;
}
"""

# Shared design tokens & flat sticker card styles (restoring Parts 1-4 & 7 identity)
BASE_SCENE_CSS = FONTS_CSS + """
#root {
  position: absolute;
  inset: 0;
  overflow: hidden;
  font-family: 'Vazirmatn', sans-serif;
  color: #10233F;
  direction: rtl;
}
.stage-wrap {
  position: absolute;
  inset: 0;
}
.pill-badge {
  position: absolute;
  left: 85px;
  right: 185px;
  top: 265px;
  display: flex;
  justify-content: center;
  z-index: 30;
}
.pill-inner {
  background: #FFC400;
  color: #10233F;
  border: 8px solid #10233F;
  border-radius: 999px;
  box-shadow: 0 8px 0 #FF4D7D, 10px 14px 0 rgba(16, 35, 63, 0.38);
  padding: 10px 44px 16px;
  font-weight: 900;
  font-size: 46px;
  white-space: nowrap;
}
.pill-inner.green {
  background: #00A651;
  color: #FFFFFF;
  box-shadow: 0 8px 0 #10233F, 10px 14px 0 rgba(16, 35, 63, 0.35);
}
.pill-inner.pink {
  background: #D81B60;
  color: #FFFFFF;
  box-shadow: 0 8px 0 #10233F, 10px 14px 0 rgba(16, 35, 63, 0.35);
}
.pill-inner.sky {
  background: #0077CC;
  color: #FFFFFF;
  box-shadow: 0 8px 0 #10233F, 10px 14px 0 rgba(16, 35, 63, 0.35);
}
.flat-card {
  background: #FFF9EC;
  border: 9px solid #10233F;
  border-radius: 44px;
  box-shadow: 14px 14px 0 rgba(16, 35, 63, 0.45);
  box-sizing: border-box;
  text-align: center;
  padding: 36px 40px;
}
.flat-card.ok {
  background: #E8F9EE;
  border-color: #00A651;
  box-shadow: 0 0 0 6px #00A651, 14px 14px 0 rgba(16, 35, 63, 0.45);
}
.flat-card.err {
  background: #FFF0F3;
  border-color: #D81B60;
  box-shadow: 0 0 0 6px #D81B60, 14px 14px 0 rgba(16, 35, 63, 0.45);
}
.en-row {
  direction: ltr;
  font-family: 'Andika', 'Vazirmatn', sans-serif;
  font-weight: 700;
  line-height: 1.2;
  white-space: nowrap;
  display: inline-flex;
  align-items: baseline;
  justify-content: center;
  gap: 18px;
}
.tok { display: inline-block; position: relative; }
.tok.subj { color: #1565C0; }
.tok.be   { color: #E53935; }
.tok.not  { color: #7B1FA2; }
.tok.comp { color: #B26A00; }
.tok.yes  { color: #007F73; }
.tok.no   { color: #D81B60; }
.tok.ink  { color: #10233F; }
.tok.strike {
  text-decoration: line-through;
  text-decoration-color: #FF4D3D;
  text-decoration-thickness: 10px;
}
.tok.ring {
  background: #FFE082;
  border-radius: 16px;
  padding: 0 12px;
  box-shadow: inset 0 -10px 0 #E64A19;
}
.tok-badge {
  position: absolute;
  left: 50%;
  top: -64px;
  margin-left: -28px;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  color: #FFFFFF;
  font-family: 'Vazirmatn', sans-serif;
  font-size: 34px;
  font-weight: 900;
  line-height: 50px;
  text-align: center;
  border: 5px solid #10233F;
}
.tok-badge.ok  { background: #00A651; }
.tok-badge.err { background: #FF4D3D; }
.fa-sub {
  font-family: 'Vazirmatn', sans-serif;
  font-weight: 700;
  font-size: 40px;
  color: #2C4663;
  margin-top: 16px;
}
.sub-bar {
  position: absolute;
  left: 85px;
  right: 185px;
  top: 1340px;
  display: flex;
  justify-content: center;
  z-index: 40;
}
.sub-pill {
  background: rgba(16, 35, 63, 0.88);
  color: #FFFFFF;
  border: 4px solid rgba(255, 255, 255, 0.25);
  border-radius: 26px;
  padding: 14px 32px 18px;
  font-family: 'Vazirmatn', sans-serif;
  font-weight: 700;
  font-size: 38px;
  line-height: 1.4;
  text-align: center;
  max-width: 820px;
}
.mascot-box {
  position: absolute;
  z-index: 35;
  pointer-events: none;
}
"""

def mascot_svg(emotion="happy", hoodie="#243B6B", w=220, h=260):
    """Faithful Prospect-9 Mascot SVG: big round head, signature hair tuft, navy hoodie, thick #10233F outline."""
    if emotion == "shy":
        eyes = """
          <path d="M84 106 Q92 98 100 106" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>
          <path d="M124 106 Q132 98 140 106" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>
          <circle cx="78" cy="118" r="9" fill="#FF8AA8" opacity="0.7"/>
          <circle cx="146" cy="118" r="9" fill="#FF8AA8" opacity="0.7"/>
        """
        mouth = '<ellipse cx="112" cy="130" rx="8" ry="10" fill="#10233F"/>'
        brows = '<path d="M78 88 L98 94 M146 88 L126 94" stroke="#10233F" stroke-width="5" stroke-linecap="round"/>'
    elif emotion == "thinking":
        eyes = """
          <circle cx="92" cy="106" r="8" fill="#10233F"/>
          <circle cx="132" cy="106" r="8" fill="#10233F"/>
          <circle cx="95" cy="102" r="2.5" fill="#FFFFFF"/>
          <circle cx="135" cy="102" r="2.5" fill="#FFFFFF"/>
        """
        mouth = '<path d="M100 130 Q112 126 124 130" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>'
        brows = '<path d="M80 90 Q92 84 102 90 M122 86 Q134 80 144 88" fill="none" stroke="#10233F" stroke-width="5" stroke-linecap="round"/>'
    elif emotion == "celebrate":
        eyes = """
          <path d="M83 106 Q92 94 101 106" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>
          <path d="M123 106 Q132 94 141 106" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>
        """
        mouth = '<path d="M94 122 Q112 146 130 122 Z" fill="#FF4D3D" stroke="#10233F" stroke-width="5" stroke-linejoin="round"/>'
        brows = '<path d="M80 86 Q92 78 102 86 M122 86 Q132 78 144 86" fill="none" stroke="#10233F" stroke-width="5" stroke-linecap="round"/>'
    else: # happy / confident
        eyes = """
          <circle cx="92" cy="106" r="8.5" fill="#10233F"/>
          <circle cx="132" cy="106" r="8.5" fill="#10233F"/>
          <circle cx="95" cy="103" r="3" fill="#FFFFFF"/>
          <circle cx="135" cy="103" r="3" fill="#FFFFFF"/>
        """
        mouth = '<path d="M96 124 Q112 140 128 124" fill="none" stroke="#10233F" stroke-width="6" stroke-linecap="round"/>'
        brows = '<path d="M80 90 Q92 84 102 90 M122 90 Q132 84 144 90" fill="none" stroke="#10233F" stroke-width="5" stroke-linecap="round"/>'

    return f"""
    <svg width="{w}" height="{h}" viewBox="0 0 224 260" xmlns="http://www.w3.org/2000/svg" data-layout-ignore="true">
      <ellipse cx="112" cy="246" rx="68" ry="12" fill="#10233F" opacity="0.28"/>
      <!-- Hoodie Body -->
      <path d="M56 178 Q56 154 112 154 Q168 154 168 178 L174 238 Q112 248 50 238 Z" fill="{hoodie}" stroke="#10233F" stroke-width="8" stroke-linejoin="round"/>
      <!-- Hoodie strings -->
      <line x1="98" y1="168" x2="96" y2="200" stroke="#FFC400" stroke-width="5" stroke-linecap="round"/>
      <line x1="126" y1="168" x2="128" y2="200" stroke="#FFC400" stroke-width="5" stroke-linecap="round"/>
      <!-- Arms -->
      <path d="M56 176 Q32 190 36 212" fill="none" stroke="{hoodie}" stroke-width="22" stroke-linecap="round"/>
      <path d="M56 176 Q32 190 36 212" fill="none" stroke="#10233F" stroke-width="7" stroke-linecap="round"/>
      <path d="M168 176 Q192 162 196 138" fill="none" stroke="{hoodie}" stroke-width="22" stroke-linecap="round"/>
      <path d="M168 176 Q192 162 196 138" fill="none" stroke="#10233F" stroke-width="7" stroke-linecap="round"/>
      <circle cx="196" cy="134" r="13" fill="#FFD9B8" stroke="#10233F" stroke-width="6"/>
      <!-- Head -->
      <circle cx="112" cy="106" r="56" fill="#FFD9B8" stroke="#10233F" stroke-width="8"/>
      <!-- Signature Hair Tuft -->
      <path d="M62 84 Q70 36 114 42 Q146 28 156 54 Q172 64 164 88 Q144 68 112 70 Q80 68 62 84 Z" fill="#1F2A44" stroke="#10233F" stroke-width="7" stroke-linejoin="round"/>
      {brows}
      {eyes}
      {mouth}
    </svg>
    """

def write_file(rel_path, content):
    full = os.path.join(PROJ, rel_path)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# ============================================================
# 1. index.html (Root composition: 1080x1920, 30fps, 178s)
# ============================================================
variables = [
    {"id": "brandHandle", "type": "string", "label": "Brand Handle", "default": "@Prospect.pro"},
    {"id": "lessonTag", "type": "string", "label": "Lesson Tag", "default": "گرامر نهم · درس ۱ · قسمت ۸"},
    {"id": "commentQuestion", "type": "string", "label": "Comment Question", "default": "Are there teachers?"},
    {"id": "bgTop", "type": "color", "label": "Backdrop Top", "default": "#00A651"},
    {"id": "bgBottom", "type": "color", "label": "Backdrop Bottom", "default": "#0088E8"},
]

index_html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl" data-composition-variables='{json.dumps(variables, ensure_ascii=False)}'>
<head>
  <meta charset="UTF-8" />
  <title>Prospect 9 - Grammar L1 Part 8 v3 (HyperFrames)</title>
  <script src="assets/vendor/gsap.min.js"></script>
  <style>
    {FONTS_CSS}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #00A651; }}
    #root {{
      position: relative;
      width: 1080px;
      height: 1920px;
      overflow: hidden;
    }}
    .bg-backdrop {{
      position: absolute;
      inset: 0;
      background: linear-gradient(155deg, var(--bgTop, #00A651) 0%, #00A07A 45%, var(--bgBottom, #0088E8) 100%);
      z-index: 0;
    }}
    .deco-layer {{
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
    }}
    .brand-bar {{
      position: absolute;
      left: 110px;
      right: 150px;
      top: 175px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      z-index: 60;
      pointer-events: none;
    }}
    .brand-chip {{
      background: rgba(16, 35, 63, 0.72);
      color: #FFFFFF;
      border: 4px solid rgba(255, 255, 255, 0.35);
      border-radius: 999px;
      padding: 6px 24px 10px;
      font-family: 'Vazirmatn', sans-serif;
      font-weight: 700;
      font-size: 28px;
    }}
    .brand-handle {{
      font-family: 'Andika', sans-serif;
      font-weight: 700;
      direction: ltr;
      background: rgba(255, 255, 255, 0.92);
      color: #10233F;
      border: 4px solid #10233F;
      border-radius: 999px;
      padding: 4px 22px 6px;
      font-size: 28px;
    }}
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="178" data-width="1080" data-height="1920" data-fps="30">
    <!-- Persistent BrightBackdrop + Deco matching Cover.tsx identity -->
    <div class="bg-backdrop" data-layout-ignore="true"></div>
    <svg class="deco-layer" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" data-layout-ignore="true">
      <circle cx="140" cy="310" r="95" fill="#FFFFFF" opacity="0.09" />
      <circle cx="940" cy="520" r="130" fill="#FFC400" opacity="0.11" />
      <circle cx="190" cy="1440" r="115" fill="#FFFFFF" opacity="0.08" />
      <rect x="820" y="1320" width="90" height="90" rx="24" fill="#FFFFFF" opacity="0.10" transform="rotate(18 865 1365)" />
      <polygon points="150,860 172,906 222,912 184,946 194,996 150,972 106,996 116,946 78,912 128,906" fill="#FFC400" opacity="0.16" />
      <polygon points="900,260 916,294 952,298 924,322 932,358 900,340 868,358 876,322 848,298 884,294" fill="#FFFFFF" opacity="0.16" />
    </svg>

    <!-- Persistent Top Header -->
    <div class="brand-bar" data-layout-ignore="true">
      <div class="brand-chip" data-var-text="lessonTag">گرامر نهم · درس ۱ · قسمت ۸</div>
      <div class="brand-handle" data-var-text="brandHandle">@Prospect.pro</div>
    </div>

    <!-- 7 Modular Sub-Compositions (Track 1: graphics) -->
    <div id="hook" data-composition-id="hook" data-composition-src="compositions/hook.html" data-start="0" data-duration="10" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="teach-yes-no" data-composition-id="teach-yes-no" data-composition-src="compositions/teach-yes-no.html" data-start="10" data-duration="27" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="checklist" data-composition-id="checklist" data-composition-src="compositions/checklist.html" data-start="37" data-duration="8" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="practice-pronouns" data-composition-id="practice-pronouns" data-composition-src="compositions/practice-pronouns.html" data-start="45" data-duration="63" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="teach-there" data-composition-id="teach-there" data-composition-src="compositions/teach-there.html" data-start="108" data-duration="28" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="practice-there" data-composition-id="practice-there" data-composition-src="compositions/practice-there.html" data-start="136" data-duration="18" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
    <div id="outro" data-composition-id="outro" data-composition-src="compositions/outro.html" data-start="154" data-duration="24" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:10;"></div>
  </div>
  <script>
    const mainTl = gsap.timeline({{ paused: true }});
    // Gentle continuous drift on decorative shapes
    mainTl.fromTo(".deco-layer", {{ y: 0 }}, {{ y: -24, duration: 89, ease: "sine.inOut" }}, 0);
    mainTl.to(".deco-layer", {{ y: 0, duration: 89, ease: "sine.inOut" }}, 89);
    window.__timelines = window.__timelines || {{}};
    window.__timelines["main"] = mainTl;
  </script>
</body>
</html>
"""
write_file("index.html", index_html)

# ============================================================
# 2. compositions/hook.html (0..10s: Common-mistake hook + main Q)
# ============================================================
hook_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
    .hook-card-wrap {{ position: absolute; left: 85px; right: 185px; top: 430px; z-index: 20; }}
    .hook-card-wrap2 {{ position: absolute; left: 85px; right: 185px; top: 810px; z-index: 20; }}
    .hook-q-wrap {{ position: absolute; left: 85px; right: 185px; top: 580px; z-index: 22; }}
    .hook-mascot {{ left: 120px; top: 1050px; }}
  </style>
  <div id="root" data-composition-id="hook" data-width="1080" data-height="1920">
    <div class="stage-wrap" id="hook-stage">
      <!-- Pill -->
      <div id="hook-pill" class="clip pill-badge" data-start="0" data-duration="9.8" data-track-index="1">
        <div id="hook-pill-in" class="pill-inner">کدوم جواب کوتاه درسته؟</div>
      </div>

      <!-- Wrong Option: Yes, she's. -->
      <div id="hook-wrong" class="clip hook-card-wrap" data-start="0.2" data-duration="4.5" data-track-index="2">
        <div id="hook-wrong-card" class="flat-card err">
          <div class="en-row" style="font-size: 76px;">
            <span class="tok yes">Yes,</span>
            <span class="tok strike" style="color:#1565C0;">she's.<span class="tok-badge err">×</span></span>
          </div>
          <div class="fa-sub" style="color:#D81B60;">تو Yes شکل کوتاه نمی‌آید!</div>
        </div>
      </div>

      <!-- Right Option: Yes, she is. -->
      <div id="hook-right" class="clip hook-card-wrap2" data-start="1.4" data-duration="3.3" data-track-index="3">
        <div id="hook-right-card" class="flat-card ok">
          <div class="en-row" style="font-size: 76px;">
            <span class="tok yes">Yes,</span>
            <span class="tok subj">she</span>
            <span class="tok be ring">is.<span class="tok-badge ok">✓</span></span>
          </div>
          <div class="fa-sub" style="color:#007F73;">فعل کامل: بله، هست</div>
        </div>
      </div>

      <!-- Main Lesson Question: Is she a student? -->
      <div id="hook-q" class="clip hook-q-wrap" data-start="4.8" data-duration="5.0" data-track-index="2">
        <div id="hook-q-card" class="flat-card">
          <div style="font-size:34px; font-weight:900; color:#3A506B; margin-bottom:14px;">سؤال راهنما</div>
          <div class="en-row" style="font-size: 76px;">
            <span class="tok be">Is</span>
            <span class="tok subj">she</span>
            <span class="tok comp">a student?</span>
          </div>
          <div class="fa-sub">آیا او یک دانش‌آموز است؟</div>
        </div>
      </div>

      <!-- Mascot reacting -->
      <div id="hook-mascot-shy" class="clip mascot-box hook-mascot" data-start="0.2" data-duration="4.5" data-track-index="4">
        <div id="hook-mascot-shy-in">{mascot_svg("shy")}</div>
      </div>
      <div id="hook-mascot-happy" class="clip mascot-box hook-mascot" data-start="4.8" data-duration="5.0" data-track-index="4">
        <div id="hook-mascot-happy-in">{mascot_svg("happy")}</div>
      </div>

      <!-- Subtitles -->
      <div id="hook-sub1" class="clip sub-bar" data-start="0.1" data-duration="4.5" data-track-index="5">
        <div id="hook-sub1-in" class="sub-pill">تو جواب کوتاه مثبت، Yes, she's غلطه! بیا فرمولش رو یاد بگیریم.</div>
      </div>
      <div id="hook-sub2" class="clip sub-bar" data-start="4.8" data-duration="5.0" data-track-index="5">
        <div id="hook-sub2-in" class="sub-pill">سؤال: Is she a student؟ جواب کوتاه چطور ساخته می‌شه؟</div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hook-pill-in", {{ opacity: 0, y: -30, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, 0.05);
    tl.fromTo("#hook-wrong-card", {{ opacity: 0, y: 40, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.4)" }}, 0.25);
    tl.fromTo("#hook-mascot-shy-in", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.25);
    tl.fromTo("#hook-right-card", {{ opacity: 0, y: 40, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)" }}, 1.45);
    tl.fromTo("#hook-sub1-in", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, 0.15);
    tl.to(["#hook-wrong-card", "#hook-right-card", "#hook-mascot-shy-in", "#hook-sub1-in"], {{ opacity: 0, y: -18, duration: 0.3, ease: "power2.in" }}, 4.35);

    tl.fromTo("#hook-q-card", {{ opacity: 0, y: 44, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }}, 4.85);
    tl.fromTo("#hook-mascot-happy-in", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 4.85);
    tl.fromTo("#hook-sub2-in", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, 4.85);
    // Gentle zoom push without handheld shake
    tl.fromTo("#hook-stage", {{ scale: 1 }}, {{ scale: 1.03, duration: 4.5, ease: "sine.inOut" }}, 5.0);
    window.__timelines = window.__timelines || {{}};
    window.__timelines["hook"] = tl;
  </script>
</template>
"""
write_file("compositions/hook.html", hook_html)

# ============================================================
# 3. compositions/teach-yes-no.html (10..37s, dur 27s)
# ============================================================
teach_yn_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
    .tyn-q-wrap {{ position: absolute; left: 85px; right: 185px; top: 360px; z-index: 20; }}
    .tyn-a-wrap {{ position: absolute; left: 85px; right: 185px; top: 720px; z-index: 22; }}
    .tyn-warn-wrap {{ position: absolute; left: 95px; right: 195px; top: 1040px; z-index: 24; }}
    .tyn-mascot {{ left: 110px; top: 1050px; }}
  </style>
  <div id="root" data-composition-id="teach-yes-no" data-width="1080" data-height="1920">
    <div class="stage-wrap" id="tyn-stage">
      <!-- Phase 1: Positive (0..13.5s) -->
      <div id="tyn-pill-pos" class="clip pill-badge" data-start="0" data-duration="13.4" data-track-index="1">
        <div id="tyn-pill-pos-in" class="pill-inner green">جواب مثبت (Yes)</div>
      </div>
      <!-- Phase 2: Negative (13.5..26.8s) -->
      <div id="tyn-pill-neg" class="clip pill-badge" data-start="13.5" data-duration="13.3" data-track-index="1">
        <div id="tyn-pill-neg-in" class="pill-inner pink">جواب منفی (No)</div>
      </div>

      <!-- Persistent Question Card -->
      <div id="tyn-q" class="clip tyn-q-wrap" data-start="0" data-duration="26.8" data-track-index="2">
        <div id="tyn-q-card" class="flat-card" style="padding: 28px 36px;">
          <div class="en-row" style="font-size: 68px;">
            <span class="tok be">Is</span>
            <span class="tok subj">she</span>
            <span class="tok comp">a student?</span>
          </div>
          <div class="fa-sub" style="font-size:34px; margin-top:8px;">آیا او یک دانش‌آموز است؟</div>
        </div>
      </div>

      <!-- Positive Answer Card -->
      <div id="tyn-pos-a" class="clip tyn-a-wrap" data-start="1.0" data-duration="12.4" data-track-index="3">
        <div id="tyn-pos-card" class="flat-card ok">
          <div class="en-row" style="font-size: 82px;">
            <span id="tyn-p-yes" class="tok yes">Yes</span>
            <span id="tyn-p-comma" class="tok ink" style="margin-left:-14px;">,</span>
            <span id="tyn-p-she" class="tok subj">she</span>
            <span id="tyn-p-is" class="tok be ring">is.<span class="tok-badge ok">✓</span></span>
          </div>
          <div id="tyn-p-fa" class="fa-sub" style="color:#007F73;">بله، هست.</div>
        </div>
      </div>

      <!-- Full-verb Rule Callout -->
      <div id="tyn-warn" class="clip tyn-warn-wrap" data-start="7.8" data-duration="5.5" data-track-index="4">
        <div id="tyn-warn-card" class="flat-card err" style="padding: 22px 30px;">
          <div style="font-size:38px; font-weight:900; color:#D81B60;">تو Yes فعل کامل می‌آید — شکل کوتاه ممنوع!</div>
          <div class="en-row" style="font-size:48px; margin-top:8px;">
            <span class="tok strike" style="color:#D81B60;">Yes, she's.</span>
            <span class="tok ink">→</span>
            <span class="tok yes">Yes, she is.</span>
          </div>
        </div>
      </div>

      <!-- Negative Answer Card -->
      <div id="tyn-neg-a" class="clip tyn-a-wrap" data-start="14.2" data-duration="12.6" data-track-index="3">
        <div id="tyn-neg-card" class="flat-card" style="border-color:#D81B60;">
          <div class="en-row" style="font-size: 80px;">
            <span id="tyn-n-no" class="tok no">No</span>
            <span id="tyn-n-comma" class="tok ink" style="margin-left:-14px;">,</span>
            <span id="tyn-n-she" class="tok subj">she</span>
            <span id="tyn-n-is" class="tok be">is</span><span id="tyn-n-nt" class="tok not" style="margin-left:-16px;">n't.</span>
          </div>
          <div id="tyn-n-fa" class="fa-sub" style="color:#D81B60;">نه، نیست. (not به فعل می‌چسبد)</div>
        </div>
      </div>

      <!-- Mascot guiding both phases -->
      <div id="tyn-m1" class="clip mascot-box tyn-mascot" data-start="0.2" data-duration="13.1" data-track-index="5">
        <div id="tyn-m1-in">{mascot_svg("happy", w=190, h=225)}</div>
      </div>
      <div id="tyn-m2" class="clip mascot-box tyn-mascot" data-start="13.5" data-duration="13.3" data-track-index="5">
        <div id="tyn-m2-in">{mascot_svg("thinking", w=190, h=225)}</div>
      </div>

      <!-- Subtitles -->
      <div id="tyn-sub1" class="clip sub-bar" data-start="0.2" data-duration="7.4" data-track-index="6">
        <div id="tyn-sub1-in" class="sub-pill">اگه مثبته: اول Yes، بعد کاما، بعد she و همان فعل سؤال، is.</div>
      </div>
      <div id="tyn-sub2" class="clip sub-bar" data-start="7.8" data-duration="5.5" data-track-index="6">
        <div id="tyn-sub2-in" class="sub-pill">تو Yes فعل کامل میاد؛ شکل کوتاه (she's) نمیاد.</div>
      </div>
      <div id="tyn-sub3" class="clip sub-bar" data-start="13.6" data-duration="13.1" data-track-index="6">
        <div id="tyn-sub3-in" class="sub-pill">اگه منفیه: No، کاما، she و is؛ بعد not به فعل می‌چسبه: isn't.</div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    // Phase 1: Positive
    tl.fromTo("#tyn-pill-pos-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 0.05);
    tl.fromTo("#tyn-q-card", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.1);
    tl.fromTo("#tyn-m1-in", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.25);
    tl.fromTo("#tyn-pos-card", {{ opacity: 0, y: 30, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }}, 1.05);
    // Slow deliberate token arrival
    tl.fromTo("#tyn-p-yes", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.65, ease: "power3.out" }}, 1.6);
    tl.fromTo("#tyn-p-comma", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 2.6);
    tl.fromTo("#tyn-p-she", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }}, 3.5);
    tl.fromTo("#tyn-p-is", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }}, 4.6);
    tl.fromTo("#tyn-p-fa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45 }}, 5.8);
    tl.fromTo("#tyn-warn-card", {{ opacity: 0, y: 32, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)" }}, 7.9);
    tl.fromTo("#tyn-sub1-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.25);
    tl.fromTo("#tyn-sub2-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 7.85);

    // Phase 2: Negative
    tl.fromTo("#tyn-pill-neg-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 13.55);
    tl.fromTo("#tyn-m2-in", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 13.6);
    tl.fromTo("#tyn-neg-card", {{ opacity: 0, y: 30, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }}, 14.3);
    tl.fromTo("#tyn-n-no", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.65, ease: "power3.out" }}, 15.0);
    tl.fromTo("#tyn-n-comma", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 16.0);
    tl.fromTo("#tyn-n-she", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }}, 17.0);
    tl.fromTo("#tyn-n-is", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }}, 18.2);
    tl.fromTo("#tyn-n-nt", {{ opacity: 0, x: 45, scale: 0.8 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.75, ease: "back.out(1.7)" }}, 19.8);
    tl.fromTo("#tyn-n-fa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45 }}, 21.2);
    tl.fromTo("#tyn-sub3-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 13.65);

    window.__timelines = window.__timelines || {{}};
    window.__timelines["teach-yes-no"] = tl;
  </script>
</template>
"""
write_file("compositions/teach-yes-no.html", teach_yn_html)

# ============================================================
# 4. compositions/checklist.html (37..45s, dur 8s)
# ============================================================
checklist_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
    .chk-wrap {{ position: absolute; left: 85px; right: 185px; top: 370px; z-index: 20; display: flex; flex-direction: column; gap: 28px; }}
    .chk-row {{
      display: flex;
      align-items: center;
      gap: 24px;
      text-align: right;
      padding: 28px 34px;
    }}
    .chk-num {{
      flex-shrink: 0;
      width: 72px;
      height: 72px;
      border-radius: 50%;
      background: #FFC400;
      color: #10233F;
      border: 6px solid #10233F;
      font-size: 40px;
      font-weight: 900;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .chk-txt {{ font-size: 40px; font-weight: 900; color: #10233F; line-height: 1.35; }}
  </style>
  <div id="root" data-composition-id="checklist" data-width="1080" data-height="1920">
    <div class="stage-wrap">
      <div id="chk-pill" class="clip pill-badge" data-start="0" data-duration="7.8" data-track-index="1">
        <div id="chk-pill-in" class="pill-inner">فرمول ۳ قدمی جواب کوتاه</div>
      </div>

      <div class="chk-wrap">
        <div id="chk-s1" class="clip" data-start="0.3" data-duration="7.5" data-track-index="2">
          <div id="chk-s1-in" class="flat-card chk-row">
            <div class="chk-num">۱</div>
            <div class="chk-txt">اول مشخص کن: جوابت <span style="color:#007F73;">مثبته</span> یا <span style="color:#D81B60;">منفی</span>؟</div>
          </div>
        </div>
        <div id="chk-s2" class="clip" data-start="2.0" data-duration="5.8" data-track-index="3">
          <div id="chk-s2-in" class="flat-card chk-row">
            <div class="chk-num">۲</div>
            <div class="chk-txt">مثبت ← <span class="en-row" style="font-size:42px; color:#007F73;">Yes,</span> &nbsp;|&nbsp; منفی ← <span class="en-row" style="font-size:42px; color:#D81B60;">No,</span></div>
          </div>
        </div>
        <div id="chk-s3" class="clip" data-start="4.0" data-duration="3.8" data-track-index="4">
          <div id="chk-s3-in" class="flat-card chk-row ok">
            <div class="chk-num" style="background:#00A651; color:#FFFFFF;">۳</div>
            <div class="chk-txt">اول <span style="color:#1565C0;">ضمیر</span>، بعد همان <span style="color:#E53935;">فعل to be</span> سؤال</div>
          </div>
        </div>
      </div>

      <div id="chk-sub" class="clip sub-bar" data-start="0.2" data-duration="7.6" data-track-index="5">
        <div id="chk-sub-in" class="sub-pill">پس هر بار: مثبت یا منفی، بعد کاما، بعد ضمیر و همان فعل سؤال!</div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#chk-pill-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 0.05);
    tl.fromTo("#chk-s1-in", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "back.out(1.3)" }}, 0.35);
    tl.fromTo("#chk-s2-in", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "back.out(1.3)" }}, 2.05);
    tl.fromTo("#chk-s3-in", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "back.out(1.3)" }}, 4.05);
    tl.fromTo("#chk-sub-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35 }}, 0.25);
    window.__timelines = window.__timelines || {{}};
    window.__timelines["checklist"] = tl;
  </script>
</template>
"""
write_file("compositions/checklist.html", checklist_html)

# ============================================================
# 5. compositions/practice-pronouns.html (45..108s, dur 63s)
#    4s Mascot Intro + 7 exercises * 8.4s each (~58.8s)
# ============================================================
ex_list = [
    ("ex1", "Yes", "با Yes جواب بده", "Is", "he", "a student?", "آیا او یک دانش‌آموز است؟", "Yes,", "he", "is.", ""),
    ("ex2", "No",  "با No جواب بده",  "Is", "it", "a pen?", "آیا این یک خودکار است؟", "No,", "it", "is", "n't."),
    ("ex3", "Yes", "با Yes جواب بده", "Are", "we", "students?", "آیا ما دانش‌آموز هستیم؟", "Yes,", "we", "are.", ""),
    ("ex4", "No",  "با No جواب بده",  "Are", "they", "teachers?", "آیا آن‌ها معلم هستند؟", "No,", "they", "are", "n't."),
    ("ex5", "Yes", "با Yes جواب بده", "Is", "it", "a book?", "آیا این یک کتاب است؟", "Yes,", "it", "is.", ""),
    ("ex6", "No",  "با No جواب بده",  "Are", "we", "teachers?", "آیا ما معلم هستیم؟", "No,", "we", "are", "n't."),
    ("ex7", "Yes", "با Yes جواب بده", "Are", "they", "students?", "آیا آن‌ها دانش‌آموز هستند؟", "Yes,", "they", "are.", ""),
]

pp_markup = []
pp_tweens = []

# Intro (0..4s)
pp_markup.append(f"""
  <div id="pp-intro-card" class="clip" style="position:absolute; left:110px; right:150px; top:480px; z-index:20;" data-start="0" data-duration="3.9" data-track-index="1">
    <div id="pp-intro-in" class="flat-card">
      <div style="font-size:66px; font-weight:900; color:#10233F;">نوبت تو!</div>
      <div style="font-size:40px; font-weight:700; color:#2C4663; margin-top:16px;">قبل از من جواب بده (۷ تمرین)</div>
    </div>
  </div>
  <div id="pp-intro-m" class="clip mascot-box" style="left:410px; top:860px;" data-start="0.1" data-duration="3.8" data-track-index="2">
    <div id="pp-intro-m-in">{mascot_svg("celebrate", w=260, h=300)}</div>
  </div>
""")
pp_tweens.append('tl.fromTo("#pp-intro-in", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.5)" }, 0.05);')
pp_tweens.append('tl.fromTo("#pp-intro-m-in", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }, 0.15);')

t_cur = 4.0
for idx, (eid, pol, pol_fa, q_be, q_sub, q_comp, q_fa, a_yn, a_sub, a_be, a_nt) in enumerate(ex_list, 1):
    dur = 8.4
    yn_cls = "yes" if pol == "Yes" else "no"
    pill_cls = "green" if pol == "Yes" else "pink"
    nt_html = f'<span class="tok not" style="margin-left:-16px;">{a_nt}</span>' if a_nt else ""
    pp_markup.append(f"""
      <div id="pp-{eid}-pill" class="clip pill-badge" data-start="{t_cur:.1f}" data-duration="{dur-0.15:.2f}" data-track-index="1">
        <div id="pp-{eid}-pill-in" class="pill-inner {pill_cls}">تمرین {idx} از ۷ · {pol_fa}</div>
      </div>
      <div id="pp-{eid}-q" class="clip" style="position:absolute; left:110px; right:150px; top:380px; z-index:20;" data-start="{t_cur:.1f}" data-duration="{dur-0.15:.2f}" data-track-index="2">
        <div id="pp-{eid}-q-in" class="flat-card">
          <div class="en-row" style="font-size: 72px;">
            <span class="tok be">{q_be}</span>
            <span class="tok subj">{q_sub}</span>
            <span class="tok comp">{q_comp}</span>
          </div>
          <div class="fa-sub">{q_fa}</div>
        </div>
      </div>
      <!-- Calm 2.5s "نوبت تو" (no countdown bar, no time pressure) -->
      <div id="pp-{eid}-turn" class="clip" style="position:absolute; left:210px; right:250px; top:790px; z-index:22;" data-start="{t_cur+2.2:.1f}" data-duration="2.5" data-track-index="3">
        <div id="pp-{eid}-turn-in" class="flat-card" style="background:#FFF3C4; padding:26px 32px;">
          <div style="font-size:48px; font-weight:900; color:#10233F;">نوبت تو...</div>
        </div>
      </div>
      <!-- Confirmed Answer Card -->
      <div id="pp-{eid}-ans" class="clip" style="position:absolute; left:110px; right:150px; top:780px; z-index:24;" data-start="{t_cur+4.8:.1f}" data-duration="{dur-4.95:.2f}" data-track-index="3">
        <div id="pp-{eid}-ans-in" class="flat-card ok">
          <div class="en-row" style="font-size: 82px;">
            <span class="tok {yn_cls}">{a_yn}</span>
            <span class="tok subj">{a_sub}</span>
            <span class="tok be">{a_be}</span>{nt_html}
          </div>
          <div class="fa-sub" style="color:#007F73;">آفرین! جواب کامل ✓</div>
        </div>
      </div>
      <div id="pp-{eid}-sub" class="clip sub-bar" data-start="{t_cur+4.9:.1f}" data-duration="{dur-5.05:.2f}" data-track-index="4">
        <div id="pp-{eid}-sub-in" class="sub-pill" style="direction:ltr; font-family:'Andika',sans-serif; font-size:44px;">{a_yn} {a_sub} {a_be}{a_nt}</div>
      </div>
    """)
    pp_tweens.append(f'tl.fromTo("#pp-{eid}-pill-in", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, {t_cur+0.05:.2f});')
    pp_tweens.append(f'tl.fromTo("#pp-{eid}-q-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {t_cur+0.1:.2f});')
    pp_tweens.append(f'tl.fromTo("#pp-{eid}-turn-in", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "power2.out" }}, {t_cur+2.25:.2f});')
    pp_tweens.append(f'tl.fromTo("#pp-{eid}-ans-in", {{ opacity: 0, y: 34, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)" }}, {t_cur+4.85:.2f});')
    pp_tweens.append(f'tl.fromTo("#pp-{eid}-sub-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {t_cur+4.95:.2f});')
    t_cur += dur

pp_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
  </style>
  <div id="root" data-composition-id="practice-pronouns" data-width="1080" data-height="1920">
    <div class="stage-wrap">
      {"".join(pp_markup)}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(pp_tweens)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["practice-pronouns"] = tl;
  </script>
</template>
"""
write_file("compositions/practice-pronouns.html", pp_html)

# ============================================================
# 6. compositions/teach-there.html (108..136s, dur 28s)
# ============================================================
teach_there_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
    .tt-q {{ position: absolute; left: 85px; right: 185px; top: 380px; z-index: 20; }}
    .tt-a {{ position: absolute; left: 85px; right: 185px; top: 760px; z-index: 22; }}
    .tt-m {{ left: 110px; top: 1050px; }}
  </style>
  <div id="root" data-composition-id="teach-there" data-width="1080" data-height="1920">
    <div class="stage-wrap">
      <div id="tt-pill" class="clip pill-badge" data-start="0" data-duration="27.8" data-track-index="1">
        <div id="tt-pill-in" class="pill-inner sky">سؤال‌های با there</div>
      </div>

      <!-- Intro Concept: there sits in the pronoun slot -->
      <div id="tt-rule" class="clip tt-q" data-start="0.2" data-duration="8.6" data-track-index="2">
        <div id="tt-rule-in" class="flat-card">
          <div style="font-size:40px; font-weight:900; color:#10233F; margin-bottom:20px;">روش عوض نمی‌شود!</div>
          <div class="en-row" style="font-size: 74px;">
            <span class="tok strike" style="color:#3A506B;">she</span>
            <span class="tok ink">→</span>
            <span class="tok subj ring">there</span>
          </div>
          <div class="fa-sub">there ضمیر نیست، فقط همان جای ضمیر می‌نشیند</div>
        </div>
      </div>

      <!-- Question: Is there a book? -->
      <div id="tt-qbox" class="clip tt-q" data-start="9.0" data-duration="18.8" data-track-index="2">
        <div id="tt-qbox-in" class="flat-card" style="padding:28px 36px;">
          <div class="en-row" style="font-size: 72px;">
            <span class="tok be">Is</span>
            <span class="tok subj">there</span>
            <span class="tok comp">a book?</span>
          </div>
          <div class="fa-sub">آیا یک کتاب وجود دارد؟</div>
        </div>
      </div>

      <!-- Positive: Yes, there is. -->
      <div id="tt-yes" class="clip tt-a" data-start="10.2" data-duration="8.5" data-track-index="3">
        <div id="tt-yes-in" class="flat-card ok">
          <div class="en-row" style="font-size: 78px;">
            <span class="tok yes">Yes,</span>
            <span class="tok subj">there</span>
            <span class="tok be">is.<span class="tok-badge ok">✓</span></span>
          </div>
          <div class="fa-sub" style="color:#007F73;">بله، وجود دارد.</div>
        </div>
      </div>

      <!-- Negative: No, there isn't. -->
      <div id="tt-no" class="clip tt-a" data-start="19.0" data-duration="8.8" data-track-index="3">
        <div id="tt-no-in" class="flat-card" style="border-color:#D81B60;">
          <div class="en-row" style="font-size: 76px;">
            <span class="tok no">No,</span>
            <span class="tok subj">there</span>
            <span class="tok be">is</span><span class="tok not" style="margin-left:-16px;">n't.</span>
          </div>
          <div class="fa-sub" style="color:#D81B60;">نه، وجود ندارد.</div>
        </div>
      </div>

      <!-- Mascot -->
      <div id="tt-m" class="clip mascot-box tt-m" data-start="0.2" data-duration="27.6" data-track-index="4">
        <div id="tt-m-in">{mascot_svg("happy", w=190, h=225)}</div>
      </div>

      <!-- Subtitles -->
      <div id="tt-sub1" class="clip sub-bar" data-start="0.2" data-duration="8.6" data-track-index="5">
        <div id="tt-sub1-in" class="sub-pill">تو سؤال‌های there روش عوض نمی‌شه؛ there همون جای ضمیر می‌شینه.</div>
      </div>
      <div id="tt-sub2" class="clip sub-bar" data-start="9.0" data-duration="9.7" data-track-index="5">
        <div id="tt-sub2-in" class="sub-pill">Is there a book؟ اگه مثبته: Yes, there is. (بله، وجود دارد)</div>
      </div>
      <div id="tt-sub3" class="clip sub-bar" data-start="19.0" data-duration="8.8" data-track-index="5">
        <div id="tt-sub3-in" class="sub-pill">اگه منفیه: No, there isn't. (نه، وجود ندارد)</div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#tt-pill-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 0.05);
    tl.fromTo("#tt-rule-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.25);
    tl.fromTo("#tt-m-in", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.25);
    tl.fromTo("#tt-qbox-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 9.05);
    tl.fromTo("#tt-yes-in", {{ opacity: 0, y: 36, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)" }}, 10.25);
    tl.fromTo("#tt-no-in", {{ opacity: 0, y: 36, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)" }}, 19.05);
    tl.fromTo("#tt-sub1-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.25);
    tl.fromTo("#tt-sub2-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 9.05);
    tl.fromTo("#tt-sub3-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 19.05);
    window.__timelines = window.__timelines || {{}};
    window.__timelines["teach-there"] = tl;
  </script>
</template>
"""
write_file("compositions/teach-there.html", teach_there_html)

# ============================================================
# 7. compositions/practice-there.html (136..154s, dur 18s)
# ============================================================
pt_ex = [
    ("t1", "No",  "با No جواب بده",  "Are", "there", "pens?",  "آیا خودکارهایی وجود دارند؟", "No,",  "there", "are", "n't."),
    ("t2", "Yes", "با Yes جواب بده", "Are", "there", "books?", "آیا کتاب‌هایی وجود دارند؟",  "Yes,", "there", "are.", ""),
]
pt_markup, pt_tweens = [], []
pt_markup.append(f"""
  <div id="pt-intro" class="clip" style="position:absolute; left:110px; right:150px; top:520px; z-index:20;" data-start="0" data-duration="2.0" data-track-index="1">
    <div id="pt-intro-in" class="flat-card">
      <div style="font-size:62px; font-weight:900; color:#10233F;">نوبت تو (تمرین there)</div>
    </div>
  </div>
""")
pt_tweens.append('tl.fromTo("#pt-intro-in", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.4)" }, 0.05);')

t_cur = 2.0
for idx, (eid, pol, pol_fa, q_be, q_sub, q_comp, q_fa, a_yn, a_sub, a_be, a_nt) in enumerate(pt_ex, 1):
    dur = 7.9
    yn_cls = "yes" if pol == "Yes" else "no"
    pill_cls = "green" if pol == "Yes" else "pink"
    nt_html = f'<span class="tok not" style="margin-left:-16px;">{a_nt}</span>' if a_nt else ""
    pt_markup.append(f"""
      <div id="pt-{eid}-pill" class="clip pill-badge" data-start="{t_cur:.1f}" data-duration="{dur-0.1:.2f}" data-track-index="1">
        <div id="pt-{eid}-pill-in" class="pill-inner {pill_cls}">تمرین there ({idx} از ۲) · {pol_fa}</div>
      </div>
      <div id="pt-{eid}-q" class="clip" style="position:absolute; left:110px; right:150px; top:380px; z-index:20;" data-start="{t_cur:.1f}" data-duration="{dur-0.1:.2f}" data-track-index="2">
        <div id="pt-{eid}-q-in" class="flat-card">
          <div class="en-row" style="font-size: 72px;">
            <span class="tok be">{q_be}</span>
            <span class="tok subj">{q_sub}</span>
            <span class="tok comp">{q_comp}</span>
          </div>
          <div class="fa-sub">{q_fa}</div>
        </div>
      </div>
      <div id="pt-{eid}-turn" class="clip" style="position:absolute; left:210px; right:250px; top:790px; z-index:22;" data-start="{t_cur+2.0:.1f}" data-duration="2.5" data-track-index="3">
        <div id="pt-{eid}-turn-in" class="flat-card" style="background:#FFF3C4; padding:26px 32px;">
          <div style="font-size:48px; font-weight:900; color:#10233F;">نوبت تو...</div>
        </div>
      </div>
      <div id="pt-{eid}-ans" class="clip" style="position:absolute; left:110px; right:150px; top:780px; z-index:24;" data-start="{t_cur+4.6:.1f}" data-duration="{dur-4.7:.2f}" data-track-index="3">
        <div id="pt-{eid}-ans-in" class="flat-card ok">
          <div class="en-row" style="font-size: 78px;">
            <span class="tok {yn_cls}">{a_yn}</span>
            <span class="tok subj">{a_sub}</span>
            <span class="tok be">{a_be}</span>{nt_html}
          </div>
          <div class="fa-sub" style="color:#007F73;">درسته! ✓</div>
        </div>
      </div>
    """)
    pt_tweens.append(f'tl.fromTo("#pt-{eid}-pill-in", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, {t_cur+0.05:.2f});')
    pt_tweens.append(f'tl.fromTo("#pt-{eid}-q-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {t_cur+0.1:.2f});')
    pt_tweens.append(f'tl.fromTo("#pt-{eid}-turn-in", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.35 }}, {t_cur+2.05:.2f});')
    pt_tweens.append(f'tl.fromTo("#pt-{eid}-ans-in", {{ opacity: 0, y: 34, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }}, {t_cur+4.65:.2f});')
    t_cur += dur

pt_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
  </style>
  <div id="root" data-composition-id="practice-there" data-width="1080" data-height="1920">
    <div class="stage-wrap">
      {"".join(pt_markup)}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(pt_tweens)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["practice-there"] = tl;
  </script>
</template>
"""
write_file("compositions/practice-there.html", pt_html)

# ============================================================
# 8. compositions/outro.html (154..178s, dur 24s)
# ============================================================
outro_html = f"""<template>
  <style>
    {BASE_SCENE_CSS}
    .out-box {{ position: absolute; left: 85px; right: 185px; top: 390px; z-index: 20; }}
    .out-m {{ left: 410px; top: 940px; }}
  </style>
  <div id="root" data-composition-id="outro" data-width="1080" data-height="1920">
    <div class="stage-wrap">
      <!-- Recap (0..8s) -->
      <div id="out-pill1" class="clip pill-badge" data-start="0" data-duration="7.9" data-track-index="1">
        <div id="out-pill1-in" class="pill-inner">جمع‌بندی طلایی</div>
      </div>
      <div id="out-recap" class="clip out-box" data-start="0.2" data-duration="7.7" data-track-index="2">
        <div id="out-recap-in" class="flat-card" style="text-align:right; line-height:1.7; font-size:38px; font-weight:900;">
          <div>۱. <span style="color:#007F73;">Yes,</span> یا <span style="color:#D81B60;">No,</span> + کاما</div>
          <div>۲. <span style="color:#1565C0;">ضمیر</span> (یا <span style="color:#1565C0;">there</span>) + همان <span style="color:#E53935;">فعل سؤال</span></div>
          <div>۳. تو <span style="color:#007F73;">Yes</span> همیشه فعل کامل؛ تو <span style="color:#D81B60;">No</span> معمولاً <span style="color:#7B1FA2;">n't</span></div>
        </div>
      </div>

      <!-- Comment Challenge (8..15.5s) -->
      <div id="out-pill2" class="clip pill-badge" data-start="8.0" data-duration="7.4" data-track-index="1">
        <div id="out-pill2-in" class="pill-inner pink">چالش کامنت!</div>
      </div>
      <div id="out-comment" class="clip out-box" data-start="8.2" data-duration="7.2" data-track-index="2">
        <div id="out-comment-in" class="flat-card">
          <div class="en-row" style="font-size: 70px; color:#10233F;" data-var-text="commentQuestion">Are there teachers?</div>
          <div class="fa-sub">آیا معلم‌هایی وجود دارند؟</div>
          <div style="margin-top:26px; font-size:40px; font-weight:900; color:#D81B60;">جواب منفی کوتاه رو تو کامنت بنویس!</div>
        </div>
      </div>

      <!-- Next Episode & Bye (15.5..23.8s) -->
      <div id="out-pill3" class="clip pill-badge" data-start="15.5" data-duration="8.3" data-track-index="1">
        <div id="out-pill3-in" class="pill-inner green">قسمت بعد</div>
      </div>
      <div id="out-next" class="clip out-box" data-start="15.7" data-duration="8.1" data-track-index="2">
        <div id="out-next-in" class="flat-card ok">
          <div style="font-size:46px; font-weight:900; color:#10233F;">you و اسم‌ها تو جواب چی می‌شن؟</div>
          <div style="font-size:58px; font-weight:900; color:#007F73; margin-top:22px;">می‌بینمت! 👋</div>
        </div>
      </div>
      <div id="out-m" class="clip mascot-box out-m" data-start="15.7" data-duration="8.1" data-track-index="3">
        <div id="out-m-in">{mascot_svg("celebrate", w=260, h=300)}</div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#out-pill1-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 0.05);
    tl.fromTo("#out-recap-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.25);
    tl.fromTo("#out-pill2-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 8.05);
    tl.fromTo("#out-comment-in", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.4)" }}, 8.25);
    tl.fromTo("#out-pill3-in", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.4)" }}, 15.55);
    tl.fromTo("#out-next-in", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }}, 15.75);
    tl.fromTo("#out-m-in", {{ opacity: 0, y: 50, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }}, 15.8);
    window.__timelines = window.__timelines || {{}};
    window.__timelines["outro"] = tl;
  </script>
</template>
"""
write_file("compositions/outro.html", outro_html)

# ============================================================
# 9. PLAN-V3.md documenting all v3 identity & HyperFrames updates
# ============================================================
plan_v3 = """# قسمت ۸ نسخه ۳ — HyperFrames (ترکیب پیشرفت‌های v2 + بازگشت هویت سری)

- **فرمت:** پروژه استاندارد HyperFrames (`1080×1920`, `30fps`, `178s` زیر سقف ۲:۵۹) با ۷ زیرکامپوزیشن ماژولار در `compositions/`.
- **اصلاحات هویتی نسبت به v2:**
  1. **بازگشت مسکات (`MascotCharacter`):** حضور در ۵ لحظه کلیدی (هوک اشتباه رایج با حالت `shy`، آموزش مثبت/منفی با `happy`/`thinking`، مقدمه تمرین با `celebrate`، آموزش `there` و خداحافظی «می‌بینمت!»).
  2. **هوک چالشی جدید (`compositions/hook.html`):** نمایش اشتباه رایج `Yes, she's.` با خط‌خوردگی و نشان `×` در برابر `Yes, she is.` با نشان `✓` پیش از ورود به سؤال راهنما.
  3. **بازگشت کارت‌های تخت و یکپارچه با کاور:** حذف نوار رنگین‌کمانی و لکه‌های نوری `CardFrame` و بازگشت به کارت کرم تخت `#FFF9EC` با حاشیه ضخیم `#10233F` و سایه سخت، به‌همراه پس‌زمینه یکدست و لایه سبک `Deco`.
  4. **تفکیک رنگ `NO` از `NOT`:** رنگ `NO` به `#D81B60` تغییر کرد تا با `NOT` (`#7B1FA2`) تداخل بصری نداشته باشد.
  5. **حفظ تمام نقاط قوت آموزشی v2:** بدون مفهوم پیچیده «واقعیت»، مکث واقعی ۲٫۵ ثانیه‌ای بدون نوار فشار زمانی در هر ۹ تمرین، حرکت آرام و خوانای توکن‌ها، و متغیرهای قابل ویرایش در HyperFrames Studio (`brandHandle`, `lessonTag`, `commentQuestion`, `bgTop`, `bgBottom`).
"""
write_file("PLAN-V3.md", plan_v3)
print("Successfully generated HyperFrames project for Part 8 v3!")
