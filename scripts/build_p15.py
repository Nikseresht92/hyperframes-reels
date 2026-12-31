import os, json

BASE = "/working_dir/c_1ef4152708632837/artifacts/file_generation/ttl=63d"
PROJ = os.path.join(BASE, "intermediate/reel-grammar9-l2-part15")
os.makedirs(PROJ, exist_ok=True)

with open(os.path.join(BASE, "intermediate/audio_p15/timing.json")) as f:
    T = json.load(f)

TOTAL_DUR = T["total_dur"]  # 156.27

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>سوالی کردن حالِ استمراری — Prospect 3 Lesson 2</title>
<style>
  @font-face {{
    font-family: 'Vazirmatn';
    src: url('assets/fonts/Vazirmatn-Regular.woff2') format('woff2');
    font-weight: 400;
  }}
  @font-face {{
    font-family: 'Vazirmatn';
    src: url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'Vazirmatn';
    src: url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2');
    font-weight: 800;
  }}
  @font-face {{
    font-family: 'Vazirmatn';
    src: url('assets/fonts/Vazirmatn-Black.woff2') format('woff2');
    font-weight: 900;
  }}
  @font-face {{
    font-family: 'Andika';
    src: url('assets/fonts/Andika-Regular.ttf') format('truetype');
    font-weight: 400;
  }}
  @font-face {{
    font-family: 'Andika';
    src: url('assets/fonts/Andika-Bold.ttf') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'Lalezar';
    src: url('assets/fonts/Lalezar-Regular.ttf') format('truetype');
    font-weight: 400;
  }}

  :root {{
    --bg: #FAF8F2;
    --ink: #0F172A;
    --muted: #475569;
    --emerald: #059669;
    --emerald-dark: #065F46;
    --emerald-soft: #D1FAE5;
    --teal: #0D9488;
    --gold: #F59E0B;
    --gold-soft: #FEF3C7;
    --gold-dark: #B45309;
    --sky: #0284C7;
    --sky-soft: #E0F2FE;
    --coral: #E11D48;
    --coral-soft: #FFE4E6;
    --violet: #7C3AED;
    --violet-soft: #EDE9FE;
    --card: #FFFFFF;
    --border: #E2E8F0;
    --shadow: 0 14px 34px rgba(15, 23, 42, 0.08);
    --shadow-lg: 0 22px 50px rgba(15, 23, 42, 0.12);
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background: var(--bg);
    color: var(--ink);
    font-family: 'Vazirmatn', sans-serif;
    -webkit-font-smoothing: antialiased;
  }}

  #root {{
    position: relative;
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background:
      radial-gradient(circle at 14% 12%, rgba(5, 150, 105, 0.10), transparent 36%),
      radial-gradient(circle at 88% 82%, rgba(245, 158, 11, 0.12), transparent 38%),
      radial-gradient(circle at 85% 18%, rgba(2, 132, 199, 0.07), transparent 30%),
      var(--bg);
  }}

  /* Subtle editorial dot grid */
  .bg-grid {{
    position: absolute;
    inset: 0;
    background-image: radial-gradient(rgba(15, 23, 42, 0.07) 1.5px, transparent 1.5px);
    background-size: 36px 36px;
    pointer-events: none;
  }}

  /* Ambient floating shapes */
  .orb {{
    position: absolute;
    border-radius: 999px;
    pointer-events: none;
    opacity: 0.45;
  }}
  .orb-1 {{ width: 220px; height: 220px; background: radial-gradient(circle, rgba(5,150,105,0.22), transparent 70%); top: 180px; left: -50px; }}
  .orb-2 {{ width: 260px; height: 260px; background: radial-gradient(circle, rgba(245,158,11,0.22), transparent 70%); bottom: 260px; right: -60px; }}

  /* Camera wrapper for punch/shake */
  .stage-cam {{
    position: absolute;
    inset: 0;
    transform-origin: 540px 960px;
  }}

  /* Evergreen Top Bar (Instagram safe zone) */
  .top-bar {{
    position: absolute;
    top: 96px;
    left: 64px;
    right: 64px;
    height: 76px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    z-index: 50;
  }}
  .pill {{
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 12px 24px;
    border-radius: 999px;
    font-size: 26px;
    font-weight: 800;
    background: rgba(255,255,255,0.92);
    border: 2.5px solid #E2E8F0;
    box-shadow: 0 6px 18px rgba(15,23,42,0.06);
    color: var(--ink);
  }}
  .pill-brand {{
    background: linear-gradient(135deg, #059669, #0D9488);
    color: #FFFFFF;
    border-color: #047857;
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 27px;
    direction: ltr;
    unicode-bidi: isolate;
    letter-spacing: 0.3px;
  }}
  .pill-topic {{
    background: #FEF3C7;
    border-color: #F59E0B;
    color: #92400E;
  }}

  /* Bottom progress bar */
  .prog-track {{
    position: absolute;
    bottom: 24px;
    left: 64px;
    right: 64px;
    height: 10px;
    border-radius: 999px;
    background: rgba(15,23,42,0.10);
    overflow: hidden;
    z-index: 60;
  }}
  .prog-fill {{
    width: 0%;
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #059669, #10B981, #F59E0B);
  }}

  /* Strict LTR utility */
  .ltr {{
    direction: ltr;
    unicode-bidi: isolate;
    font-family: 'Andika', sans-serif;
  }}

  /* Scene container — strictly inside safe zone */
  .scene {{
    position: absolute;
    top: 204px;
    left: 64px;
    right: 64px;
    bottom: 300px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    opacity: 0;
    pointer-events: none;
  }}

  .section-badge {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 12px 30px;
    border-radius: 999px;
    font-size: 30px;
    font-weight: 800;
    background: var(--emerald-soft);
    color: var(--emerald-dark);
    border: 3px solid #34D399;
    margin-bottom: 24px;
  }}
  .section-badge.red {{
    background: var(--coral-soft);
    color: #9F1239;
    border-color: #FB7185;
  }}
  .section-badge.gold {{
    background: var(--gold-soft);
    color: #92400E;
    border-color: #FBBF24;
  }}
  .section-badge.sky {{
    background: var(--sky-soft);
    color: #075985;
    border-color: #38BDF8;
  }}

  /* ================= SCENE 1: HOOK ================= */
  .s1-title {{
    font-size: 62px;
    font-weight: 900;
    line-height: 1.32;
    text-align: center;
    color: var(--ink);
    margin-top: 8px;
    margin-bottom: 18px;
  }}
  .s1-title .hl {{
    color: var(--emerald);
    background: linear-gradient(180deg, transparent 58%, rgba(16,185,129,0.24) 58%);
    padding: 0 10px;
    border-radius: 8px;
  }}
  .s1-sticker-wrap {{
    position: relative;
    width: 390px;
    height: 390px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 4px 0 16px;
  }}
  .s1-halo {{
    position: absolute;
    width: 340px;
    height: 340px;
    border-radius: 999px;
    background: radial-gradient(circle, #D1FAE5 0%, rgba(209,250,229,0.15) 70%);
    border: 4px dashed rgba(5,150,105,0.28);
  }}
  .s1-sticker {{
    position: relative;
    width: 360px;
    height: 360px;
    object-fit: contain;
    filter: drop-shadow(0 18px 26px rgba(15,23,42,0.16));
  }}
  .q-bubble {{
    width: 100%;
    max-width: 860px;
    background: var(--card);
    border: 3.5px solid #CBD5E1;
    border-radius: 30px;
    padding: 22px 32px;
    margin-bottom: 18px;
    box-shadow: var(--shadow);
    display: flex;
    align-items: center;
    gap: 18px;
    font-size: 34px;
    font-weight: 800;
    color: var(--ink);
    opacity: 0;
  }}
  .q-bubble.b1 {{ border-right: 12px solid var(--emerald); }}
  .q-bubble.b2 {{ border-right: 12px solid var(--sky); }}
  .q-mark-chip {{
    width: 56px;
    height: 56px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Lalezar', sans-serif;
    font-size: 40px;
    flex-shrink: 0;
  }}
  .b1 .q-mark-chip {{ background: var(--emerald-soft); color: var(--emerald-dark); }}
  .b2 .q-mark-chip {{ background: var(--sky-soft); color: #0369A1; }}

  .s1-yesno-tag {{
    display: inline-flex;
    align-items: center;
    gap: 14px;
    background: #0F172A;
    color: #FFFFFF;
    padding: 16px 34px;
    border-radius: 22px;
    font-size: 32px;
    font-weight: 800;
    margin-top: 6px;
    margin-bottom: 18px;
    opacity: 0;
  }}
  .s1-yesno-tag .en {{
    color: #34D399;
    font-family: 'Andika', sans-serif;
    font-weight: 700;
  }}

  .s1-teaser {{
    width: 100%;
    max-width: 880px;
    background: linear-gradient(135deg, #ECFDF5, #FEF3C7);
    border: 3.5px solid #059669;
    border-radius: 28px;
    padding: 24px 32px;
    text-align: center;
    font-size: 34px;
    font-weight: 900;
    color: #064E3B;
    box-shadow: var(--shadow);
    opacity: 0;
  }}
  .s1-teaser .tobe {{
    display: inline-block;
    background: #059669;
    color: #FFF;
    padding: 2px 16px;
    border-radius: 14px;
    margin: 0 6px;
    font-family: 'Andika', sans-serif;
    direction: ltr;
    unicode-bidi: isolate;
  }}

  /* ================= SCENE 2: RULE & KINETIC SWAP ================= */
  .s2-pos-card {{
    width: 100%;
    max-width: 880px;
    background: var(--card);
    border: 3.5px solid #CBD5E1;
    border-radius: 32px;
    padding: 30px 36px;
    text-align: center;
    box-shadow: var(--shadow);
    margin-bottom: 26px;
    opacity: 0;
  }}
  .s2-tag-mini {{
    display: inline-block;
    font-size: 25px;
    font-weight: 800;
    color: #475569;
    background: #F1F5F9;
    padding: 6px 20px;
    border-radius: 999px;
    margin-bottom: 14px;
  }}
  .s2-pos-en {{
    font-size: 56px;
    font-weight: 700;
    color: var(--ink);
    letter-spacing: 0.4px;
  }}
  .s2-pos-en .tok-is {{
    display: inline-block;
    background: var(--emerald-soft);
    color: var(--emerald-dark);
    padding: 2px 18px;
    border-radius: 16px;
    border: 3px solid #34D399;
  }}
  .s2-pos-fa {{
    font-size: 30px;
    font-weight: 700;
    color: var(--muted);
    margin-top: 12px;
  }}

  /* Lesson 1 Kinetic Recall Card */
  .s2-recall-card {{
    position: relative;
    width: 100%;
    max-width: 880px;
    background: #FFFBEB;
    border: 3.5px solid #F59E0B;
    border-radius: 32px;
    padding: 28px 36px 34px;
    box-shadow: var(--shadow);
    text-align: center;
    opacity: 0;
  }}
  .s2-recall-label {{
    display: inline-block;
    background: #FEF3C7;
    color: #92400E;
    border: 2px solid #F59E0B;
    font-size: 26px;
    font-weight: 800;
    padding: 6px 22px;
    border-radius: 999px;
    margin-bottom: 22px;
  }}
  .swap-stage {{
    position: relative;
    width: 780px;
    height: 150px;
    margin: 0 auto;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .swap-arc-svg {{
    position: absolute;
    top: -12px;
    left: 0;
    width: 780px;
    height: 120px;
    overflow: visible;
    pointer-events: none;
  }}
  .swap-word {{
    position: absolute;
    top: 56px;
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 54px;
    line-height: 1;
    padding: 12px 22px;
    border-radius: 20px;
    white-space: nowrap;
  }}
  .sw-subj {{ background: #F1F5F9; color: #0F172A; border: 3px solid #CBD5E1; }}
  .sw-be {{ background: #059669; color: #FFFFFF; border: 3px solid #047857; box-shadow: 0 10px 24px rgba(5,150,105,0.32); }}
  .sw-rest {{ background: #FFFFFF; color: #0F172A; border: 3px solid #E2E8F0; }}
  .sw-qmark {{
    background: #F59E0B;
    color: #FFFFFF;
    border: 3px solid #D97706;
    font-size: 56px;
    padding: 10px 24px;
    box-shadow: 0 10px 24px rgba(245,158,11,0.35);
    opacity: 0;
  }}
  .sw-dot {{
    position: absolute;
    top: 72px;
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 56px;
    color: #64748B;
  }}

  /* Hero Swap Stage (Present Continuous) */
  .s2-hero-card {{
    position: absolute;
    top: 420px;
    left: 0;
    right: 0;
    margin: 0 auto;
    width: 100%;
    max-width: 920px;
    background: #FFFFFF;
    border: 4px solid #059669;
    border-radius: 36px;
    padding: 36px 28px 40px;
    box-shadow: var(--shadow-lg);
    text-align: center;
    opacity: 0;
  }}
  .hero-swap-stage {{
    position: relative;
    width: 840px;
    height: 190px;
    margin: 12px auto 10px;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .hero-word {{
    position: absolute;
    top: 78px;
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 58px;
    line-height: 1;
    padding: 14px 24px;
    border-radius: 22px;
    white-space: nowrap;
  }}
  .hero-ing {{
    display: inline-block;
    color: #D97706;
    background: #FEF3C7;
    padding: 0 10px;
    border-radius: 12px;
    margin-left: 2px;
  }}
  .s2-hero-fa {{
    font-size: 36px;
    font-weight: 900;
    color: var(--emerald-dark);
    margin-top: 20px;
    opacity: 0;
  }}
  .s2-ing-lock {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    margin-top: 22px;
    background: #FEF3C7;
    border: 3px solid #F59E0B;
    color: #92400E;
    font-size: 30px;
    font-weight: 800;
    padding: 12px 28px;
    border-radius: 999px;
    opacity: 0;
  }}

  /* ================= SCENE 3: SUBJECT GROUPS ================= */
  .s3-stack {{
    width: 100%;
    max-width: 900px;
    display: flex;
    flex-direction: column;
    gap: 26px;
    margin-top: 10px;
  }}
  .grp-card {{
    background: var(--card);
    border-radius: 32px;
    padding: 28px 34px;
    border: 4px solid #CBD5E1;
    box-shadow: var(--shadow);
    opacity: 0;
    transform-origin: center center;
  }}
  .grp-card.g-is {{ border-color: #059669; }}
  .grp-card.g-are {{ border-color: #0284C7; }}
  .grp-card.g-am {{ border-color: #7C3AED; }}
  .grp-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 18px;
  }}
  .grp-badge {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 46px;
    padding: 6px 32px;
    border-radius: 20px;
    color: #FFF;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .g-is .grp-badge {{ background: #059669; }}
  .g-are .grp-badge {{ background: #0284C7; }}
  .g-am .grp-badge {{ background: #7C3AED; }}
  .grp-meta {{
    text-align: right;
  }}
  .grp-fa {{
    font-size: 32px;
    font-weight: 900;
    color: var(--ink);
  }}
  .grp-subjs {{
    font-family: 'Andika', sans-serif;
    font-size: 29px;
    font-weight: 700;
    color: var(--muted);
    margin-top: 4px;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .grp-ex {{
    background: #F8FAFC;
    border: 2.5px dashed #CBD5E1;
    border-radius: 22px;
    padding: 18px 26px;
    text-align: center;
    font-family: 'Andika', sans-serif;
    font-size: 44px;
    font-weight: 700;
    direction: ltr;
    unicode-bidi: isolate;
    opacity: 0;
  }}
  .g-is .grp-ex .be-hl {{ color: #059669; background: #D1FAE5; padding: 2px 14px; border-radius: 12px; }}
  .g-are .grp-ex .be-hl {{ color: #0284C7; background: #E0F2FE; padding: 2px 14px; border-radius: 12px; }}
  .g-am .grp-ex .be-hl {{ color: #7C3AED; background: #EDE9FE; padding: 2px 14px; border-radius: 12px; }}
  .ing-hl {{ color: #B45309; background: #FEF3C7; padding: 0 8px; border-radius: 10px; }}

  /* ================= SCENE 4: 3 EXAM TRAPS ================= */
  .s4-stack {{
    width: 100%;
    max-width: 900px;
    display: flex;
    flex-direction: column;
    gap: 26px;
    margin-top: 8px;
  }}
  .trap-card {{
    background: var(--card);
    border-radius: 30px;
    padding: 24px 30px;
    border: 3.5px solid #FDA4AF;
    box-shadow: var(--shadow);
    opacity: 0;
  }}
  .trap-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 14px;
  }}
  .trap-num {{
    background: #E11D48;
    color: #FFF;
    font-size: 26px;
    font-weight: 900;
    padding: 6px 20px;
    border-radius: 999px;
  }}
  .trap-reason {{
    background: #FFF1F2;
    color: #9F1239;
    border: 2px solid #FDA4AF;
    font-size: 26px;
    font-weight: 800;
    padding: 6px 20px;
    border-radius: 999px;
    opacity: 0;
  }}
  .trap-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 22px;
    border-radius: 20px;
    font-family: 'Andika', sans-serif;
    font-size: 40px;
    font-weight: 700;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .trap-wrong {{
    background: #FFF1F2;
    color: #BE123C;
    border: 2.5px solid #FDA4AF;
    margin-bottom: 12px;
  }}
  .trap-wrong .strike {{
    text-decoration: line-through;
    text-decoration-thickness: 4px;
    text-decoration-color: #E11D48;
  }}
  .trap-right {{
    background: #ECFDF5;
    color: #065F46;
    border: 2.5px solid #34D399;
    opacity: 0;
  }}
  .icon-badge {{
    font-family: 'Vazirmatn', sans-serif;
    font-size: 32px;
    font-weight: 900;
  }}

  /* ================= SCENE 5: 3 TEXTBOOK EXAMPLES ================= */
  .ex-sub {{
    position: absolute;
    top: 86px;
    left: 0;
    right: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    opacity: 0;
  }}
  .ex-sticker-box {{
    position: relative;
    width: 400px;
    height: 400px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 16px;
  }}
  .ex-halo {{
    position: absolute;
    width: 350px;
    height: 350px;
    border-radius: 999px;
    background: radial-gradient(circle, rgba(5,150,105,0.16), transparent 72%);
  }}
  .ex-sticker {{
    position: relative;
    width: 380px;
    height: 380px;
    object-fit: contain;
    filter: drop-shadow(0 18px 26px rgba(15,23,42,0.15));
  }}
  .vocab-pill {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    background: #FEF3C7;
    border: 3px solid #F59E0B;
    color: #92400E;
    padding: 10px 28px;
    border-radius: 999px;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 18px;
    opacity: 0;
  }}
  .vocab-pill .en {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    color: #B45309;
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .ex-fa-card {{
    width: 100%;
    max-width: 880px;
    background: var(--card);
    border: 3.5px solid #CBD5E1;
    border-radius: 28px;
    padding: 24px 32px;
    text-align: center;
    font-size: 36px;
    font-weight: 900;
    color: var(--ink);
    box-shadow: var(--shadow);
    margin-bottom: 20px;
    opacity: 0;
  }}
  .ex-hint-pill {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    background: #E0F2FE;
    border: 2.5px solid #38BDF8;
    color: #075985;
    padding: 10px 28px;
    border-radius: 999px;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 24px;
    opacity: 0;
  }}
  .tok-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 14px;
    direction: ltr;
    unicode-bidi: isolate;
    background: #FFFFFF;
    border: 4px solid #059669;
    border-radius: 30px;
    padding: 26px 32px;
    width: 100%;
    max-width: 900px;
    box-shadow: var(--shadow-lg);
  }}
  .tok {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 46px;
    padding: 10px 20px;
    border-radius: 18px;
    background: #F8FAFC;
    color: var(--ink);
    border: 2.5px solid #E2E8F0;
    opacity: 0;
  }}
  .tok.t-be {{ background: #059669; color: #FFF; border-color: #047857; }}
  .tok.t-ing {{ background: #FEF3C7; color: #92400E; border-color: #F59E0B; }}
  .tok.t-q {{ background: #F59E0B; color: #FFF; border-color: #D97706; padding: 10px 22px; }}

  /* ================= SCENE 6: QUIZ ================= */
  .q6-sticker {{
    width: 310px;
    height: 310px;
    object-fit: contain;
    filter: drop-shadow(0 16px 24px rgba(15,23,42,0.16));
    margin-bottom: 10px;
  }}
  .q6-prompt {{
    width: 100%;
    max-width: 880px;
    background: #FFFFFF;
    border: 3.5px solid #CBD5E1;
    border-radius: 28px;
    padding: 22px 30px;
    text-align: center;
    font-size: 35px;
    font-weight: 900;
    color: var(--ink);
    box-shadow: var(--shadow);
    margin-bottom: 22px;
    opacity: 0;
  }}
  .q6-opts {{
    position: relative;
    width: 100%;
    max-width: 880px;
    display: flex;
    flex-direction: column;
    gap: 20px;
    margin-bottom: 22px;
  }}
  .q6-opt {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #FFFFFF;
    border: 4px solid #CBD5E1;
    border-radius: 26px;
    padding: 22px 28px;
    box-shadow: var(--shadow);
    opacity: 0;
  }}
  .q6-opt-num {{
    width: 58px;
    height: 58px;
    border-radius: 18px;
    background: #F1F5F9;
    color: var(--ink);
    font-size: 34px;
    font-weight: 900;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .q6-opt-text {{
    font-family: 'Andika', sans-serif;
    font-size: 40px;
    font-weight: 700;
    color: var(--ink);
    direction: ltr;
    unicode-bidi: isolate;
  }}
  .q6-opt-status {{
    font-size: 38px;
    font-weight: 900;
    width: 54px;
    text-align: center;
    opacity: 0;
  }}

  /* Numeric countdown + timer bar */
  .timer-wrap {{
    width: 100%;
    max-width: 880px;
    display: flex;
    align-items: center;
    gap: 20px;
    opacity: 0;
  }}
  .timer-num-box {{
    position: relative;
    width: 78px;
    height: 78px;
    border-radius: 22px;
    background: #0F172A;
    color: #FBBF24;
    font-size: 46px;
    font-weight: 900;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 10px 24px rgba(15,23,42,0.22);
  }}
  .t-digit {{ position: absolute; opacity: 0; }}
  .timer-track {{
    flex: 1;
    height: 24px;
    border-radius: 999px;
    background: #E2E8F0;
    overflow: hidden;
    border: 2.5px solid #CBD5E1;
  }}
  .timer-fill {{
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, #F59E0B, #EF4444);
    border-radius: 999px;
  }}

  .q6-explain {{
    width: 100%;
    max-width: 880px;
    background: #ECFDF5;
    border: 3.5px solid #059669;
    border-radius: 26px;
    padding: 20px 30px;
    text-align: center;
    font-size: 32px;
    font-weight: 800;
    color: #064E3B;
    margin-top: 12px;
    box-shadow: var(--shadow);
    opacity: 0;
  }}

  /* Confetti burst layer */
  .confetti-layer {{
    position: absolute;
    inset: -60px;
    pointer-events: none;
    overflow: visible;
    z-index: 20;
  }}
  .conf-p {{
    position: absolute;
    left: 50%;
    top: 72%;
    width: 18px;
    height: 18px;
    border-radius: 5px;
    opacity: 0;
  }}

  /* ================= SCENE 7: CHEAT-SHEET & CHALLENGE ================= */
  .s7-sheet {{
    width: 100%;
    max-width: 900px;
    background: #FFFFFF;
    border: 4px solid #059669;
    border-radius: 34px;
    padding: 30px 32px;
    box-shadow: var(--shadow-lg);
    text-align: center;
    margin-bottom: 24px;
    opacity: 0;
  }}
  .s7-formula {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 12px;
    direction: ltr;
    unicode-bidi: isolate;
    margin-bottom: 22px;
  }}
  .f-chip {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 38px;
    padding: 12px 22px;
    border-radius: 18px;
  }}
  .f-be {{ background: #059669; color: #FFF; }}
  .f-sub {{ background: #F1F5F9; color: #0F172A; border: 2.5px solid #CBD5E1; }}
  .f-ing {{ background: #FEF3C7; color: #92400E; border: 2.5px solid #F59E0B; }}
  .f-q {{ background: #F59E0B; color: #FFF; }}
  .f-plus {{ font-family: 'Andika', sans-serif; font-weight: 700; font-size: 38px; color: #64748B; }}

  .s7-map-row {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    direction: ltr;
    unicode-bidi: isolate;
    flex-wrap: wrap;
  }}
  .map-pill {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    font-size: 27px;
    padding: 10px 18px;
    border-radius: 16px;
  }}
  .mp-am {{ background: #EDE9FE; color: #5B21B6; border: 2px solid #C4B5FD; }}
  .mp-is {{ background: #D1FAE5; color: #065F46; border: 2px solid #6EE7B7; }}
  .mp-are {{ background: #E0F2FE; color: #075985; border: 2px solid #7DD3FC; }}

  .s7-save {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    background: #0F172A;
    color: #FBBF24;
    font-size: 30px;
    font-weight: 900;
    padding: 14px 34px;
    border-radius: 999px;
    margin-bottom: 24px;
    opacity: 0;
  }}

  .s7-next {{
    width: 100%;
    max-width: 900px;
    background: linear-gradient(135deg, #EFF6FF, #ECFDF5);
    border: 3.5px solid #0284C7;
    border-radius: 28px;
    padding: 22px 30px;
    text-align: center;
    font-size: 32px;
    font-weight: 800;
    color: #0C4A6E;
    box-shadow: var(--shadow);
    margin-bottom: 24px;
    opacity: 0;
  }}
  .s7-next .en {{
    font-family: 'Andika', sans-serif;
    font-weight: 700;
    color: #059669;
    direction: ltr;
    unicode-bidi: isolate;
  }}

  .s7-challenge {{
    width: 100%;
    max-width: 900px;
    background: #FFFBEB;
    border: 4px solid #F59E0B;
    border-radius: 32px;
    padding: 26px 32px;
    text-align: center;
    box-shadow: var(--shadow-lg);
    opacity: 0;
  }}
  .s7-ch-tag {{
    display: inline-block;
    background: #F59E0B;
    color: #FFFFFF;
    font-size: 27px;
    font-weight: 900;
    padding: 6px 24px;
    border-radius: 999px;
    margin-bottom: 14px;
  }}
  .s7-ch-sent {{
    font-family: 'Andika', sans-serif;
    font-size: 50px;
    font-weight: 700;
    color: var(--ink);
    direction: ltr;
    unicode-bidi: isolate;
    margin-bottom: 12px;
  }}
  .s7-ch-blank {{
    display: inline-block;
    min-width: 120px;
    border-bottom: 6px solid #059669;
    color: #059669;
    margin-right: 10px;
  }}
  .s7-ch-ask {{
    font-size: 31px;
    font-weight: 800;
    color: #92400E;
  }}
</style>
</head>
<body>
<div id="root" data-composition-id="reel-part15" data-start="0" data-duration="{TOTAL_DUR}" data-width="1080" data-height="1920">
  <div class="bg-grid"></div>
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>

  <!-- Evergreen Top Bar -->
  <div class="top-bar">
    <div class="pill">پایه نهم • درس ۲</div>
    <div class="pill pill-brand">@Prospect.pro</div>
    <div class="pill pill-topic">سوالی کردن</div>
  </div>

  <div class="stage-cam" id="stageCam">

    <!-- ==================== SCENE 1: HOOK ==================== -->
    <div class="scene" id="scene1">
      <div class="s1-title">چطوری حالِ استمراری رو<br/><span class="hl">سوالی کنیم؟</span></div>
      <div class="s1-sticker-wrap">
        <div class="s1-halo"></div>
        <img class="s1-sticker" id="s1Boy" src="assets/stickers/hook_boy.png" alt="curious student" />
      </div>
      <div class="q-bubble b1" id="s1B1">
        <div class="q-mark-chip">؟</div>
        <div>«آیا الان در حالِ درس خوندنی؟»</div>
      </div>
      <div class="q-bubble b2" id="s1B2">
        <div class="q-mark-chip">؟</div>
        <div>«آیا در حالِ بازدید از تهرانی؟»</div>
      </div>
      <div class="s1-yesno-tag" id="s1Tag">
        <span>سوالِ بله / خیر</span>
        <span class="en">(Yes / No)</span>
      </div>
      <div class="s1-teaser" id="s1Teaser">
        فقط جایِ فعلِ <span class="tobe">to be</span> عوض می‌شه ➔ میاد اولِ جمله!
      </div>
    </div>

    <!-- ==================== SCENE 2: RULE & KINETIC SWAP ==================== -->
    <div class="scene" id="scene2">
      <div class="section-badge">قانونِ طلاییِ سوالی کردن</div>

      <!-- Phase 2A: Positive Recall -->
      <div class="s2-pos-card" id="s2Pos">
        <div class="s2-tag-mini">یادآوریِ جمله‌ی مثبت</div>
        <div class="s2-pos-en ltr">Ali <span class="tok-is">is</span> studying.</div>
        <div class="s2-pos-fa">علی الان در حالِ درس خوندنه.</div>
      </div>

      <!-- Phase 2B: Lesson 1 Kinetic Recall (He is happy. -> Is he happy?) -->
      <div class="s2-recall-card" id="s2Recall">
        <div class="s2-recall-label">یادت هست تو درسِ ۱ چطور سوالی می‌کردیم؟</div>
        <div class="swap-stage">
          <svg class="swap-arc-svg" viewBox="0 0 780 120">
            <defs>
              <marker id="arr1" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="20" refY="13" orient="auto">
                <path d="M 3 4 L 22 13 L 3 22 Q 9 13 3 4 Z" fill="#059669" />
              </marker>
            </defs>
            <path id="recallArc" d="M 294 52 Q 200 -20 124 44" fill="none" stroke="#059669" stroke-width="6.5" stroke-linecap="round" marker-end="url(#arr1)" stroke-dasharray="260" stroke-dashoffset="260" opacity="0" />
          </svg>
          <div class="swap-word sw-subj" id="recHe" style="left: 120px;">He</div>
          <div class="swap-word sw-be" id="recIs" style="left: 264px;">is</div>
          <div class="swap-word sw-rest" id="recHappy" style="left: 382px;">happy</div>
          <div class="sw-dot" id="recDot" style="left: 590px;">.</div>
          <div class="swap-word sw-qmark" id="recQ" style="left: 594px;">?</div>
        </div>
      </div>

      <!-- Phase 2C: Hero Present Continuous Swap -->
      <div class="s2-hero-card" id="s2Hero">
        <div class="s2-tag-mini" style="background:#ECFDF5;color:#065F46;border:2px solid #6EE7B7;">اینجا هم دقیقاً همونه!</div>
        <div class="hero-swap-stage">
          <svg class="swap-arc-svg" style="width:840px;height:140px;top:-10px;" viewBox="0 0 840 140">
            <defs>
              <marker id="arr2" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="23" refY="15" orient="auto">
                <path d="M 3 4 L 25 15 L 3 26 Q 10 15 3 4 Z" fill="#059669" />
              </marker>
            </defs>
            <path id="heroArc" d="M 278 72 Q 180 -14 96 62" fill="none" stroke="#059669" stroke-width="7.5" stroke-linecap="round" marker-end="url(#arr2)" stroke-dasharray="310" stroke-dashoffset="310" opacity="0" />
          </svg>
          <div class="hero-word sw-subj" id="hAli" style="left: 76px;">Ali</div>
          <div class="hero-word sw-be" id="hIs" style="left: 234px;">is</div>
          <div class="hero-word sw-rest" id="hStudy" style="left: 364px;">study<span class="hero-ing" id="hIng">ing</span></div>
          <div class="sw-dot" id="hDot" style="left: 696px; top: 96px;">.</div>
          <div class="hero-word sw-qmark" id="hQ" style="left: 706px;">?</div>
        </div>
        <div class="s2-hero-fa" id="s2HeroFa">آیا علی الان در حالِ درس خوندنه؟</div>
        <div class="s2-ing-lock" id="s2IngLock">🔒 <span class="ltr" style="font-weight:700;">-ing</span> آخرِ فعل همون‌جا می‌مونه!</div>
      </div>
    </div>

    <!-- ==================== SCENE 3: SUBJECT GROUPS ==================== -->
    <div class="scene" id="scene3">
      <div class="section-badge sky">کدوم کلمه میاد اولِ سوال؟</div>
      <div class="s3-stack">
        <div class="grp-card g-is" id="gIs">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">برای یک نفر (مفرد)</div>
              <div class="grp-subjs">He / She / It / Sara</div>
            </div>
            <div class="grp-badge">Is</div>
          </div>
          <div class="grp-ex" id="gIsEx"><span class="be-hl">Is</span> Sara read<span class="ing-hl">ing</span>?</div>
        </div>

        <div class="grp-card g-are" id="gAre">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">برای چند نفر یا you</div>
              <div class="grp-subjs">We / You / They / Ali &amp; Reza</div>
            </div>
            <div class="grp-badge">Are</div>
          </div>
          <div class="grp-ex" id="gAreEx"><span class="be-hl">Are</span> they read<span class="ing-hl">ing</span>?</div>
        </div>

        <div class="grp-card g-am" id="gAm">
          <div class="grp-top">
            <div class="grp-meta">
              <div class="grp-fa">فقط برای I (من)</div>
              <div class="grp-subjs">I</div>
            </div>
            <div class="grp-badge">Am</div>
          </div>
          <div class="grp-ex" id="gAmEx"><span class="be-hl">Am</span> I read<span class="ing-hl">ing</span>?</div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 4: 3 EXAM TRAPS ==================== -->
    <div class="scene" id="scene4">
      <div class="section-badge red">⚠️ ۳ تله‌ی معروفِ امتحان!</div>
      <div class="s4-stack">
        <!-- Trap 1 -->
        <div class="trap-card" id="t1Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۱</div>
            <div class="trap-reason" id="t1Why">با <span class="ltr">-ing</span> سراغِ <span class="ltr">Do / Does</span> نرو!</div>
          </div>
          <div class="trap-row trap-wrong">
            <span><span class="strike">Does</span> Reza reading?</span>
            <span class="icon-badge">❌</span>
          </div>
          <div class="trap-row trap-right" id="t1Fix">
            <span><strong>Is</strong> Reza reading?</span>
            <span class="icon-badge">✅</span>
          </div>
        </div>

        <!-- Trap 2 -->
        <div class="trap-card" id="t2Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۲</div>
            <div class="trap-reason" id="t2Why">فقط لحنِ سوالی کافی نیست!</div>
          </div>
          <div class="trap-row trap-wrong">
            <span><span class="strike">Ali is</span> studying?</span>
            <span class="icon-badge">❌</span>
          </div>
          <div class="trap-row trap-right" id="t2Fix">
            <span><strong>Is Ali</strong> studying?</span>
            <span class="icon-badge">✅</span>
          </div>
        </div>

        <!-- Trap 3 -->
        <div class="trap-card" id="t3Card">
          <div class="trap-head">
            <div class="trap-num">تله‌ی ۳</div>
            <div class="trap-reason" id="t3Why"><span class="ltr">-ing</span> رو جا ننداز!</div>
          </div>
          <div class="trap-row trap-wrong">
            <span>Are they <span class="strike">read</span>?</span>
            <span class="icon-badge">❌</span>
          </div>
          <div class="trap-row trap-right" id="t3Fix">
            <span>Are they read<span class="ing-hl">ing</span>?</span>
            <span class="icon-badge">✅</span>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 5: 3 TEXTBOOK EXAMPLES ==================== -->
    <div class="scene" id="scene5">
      <div class="section-badge" id="s5Badge">مثال‌های واقعی از کتابِ درسی</div>

      <!-- 5A: Is Sara reading a book? -->
      <div class="ex-sub" id="ex5A">
        <div class="ex-sticker-box">
          <div class="ex-halo"></div>
          <img class="ex-sticker" src="assets/stickers/sara_reading.png" alt="Sara reading" />
        </div>
        <div class="ex-fa-card" id="ex5AFa">«آیا سارا الان در حالِ کتاب خوندنه؟»</div>
        <div class="ex-hint-pill" id="ex5AHint">سارا (یک نفر) ➔ <span class="ltr" style="font-weight:700;">Is</span></div>
        <div class="tok-row">
          <span class="tok t-be" id="e5a1">Is</span>
          <span class="tok" id="e5a2">Sara</span>
          <span class="tok t-ing" id="e5a3">reading</span>
          <span class="tok" id="e5a4">a book</span>
          <span class="tok t-q" id="e5a5">?</span>
        </div>
      </div>

      <!-- 5B: Are you visiting Tehran? -->
      <div class="ex-sub" id="ex5B">
        <div class="ex-sticker-box">
          <div class="ex-halo" style="background:radial-gradient(circle, rgba(2,132,199,0.16), transparent 72%);"></div>
          <img class="ex-sticker" src="assets/stickers/tehran_tourist.png" alt="Visiting Tehran" />
        </div>
        <div class="vocab-pill" id="ex5BVoc">لغتِ کتاب: <span class="en">visit</span> = بازدید کردن</div>
        <div class="ex-fa-card" id="ex5BFa">«آیا الان در حالِ بازدید از تهرانی؟»</div>
        <div class="ex-hint-pill" id="ex5BHint">فاعل <span class="ltr" style="font-weight:700;">you</span> ➔ <span class="ltr" style="font-weight:700;">Are</span></div>
        <div class="tok-row">
          <span class="tok t-be" id="e5b1">Are</span>
          <span class="tok" id="e5b2">you</span>
          <span class="tok t-ing" id="e5b3">visiting</span>
          <span class="tok" id="e5b4">Tehran</span>
          <span class="tok t-q" id="e5b5">?</span>
        </div>
      </div>

      <!-- 5C: Are they traveling? -->
      <div class="ex-sub" id="ex5C">
        <div class="ex-sticker-box">
          <div class="ex-halo" style="background:radial-gradient(circle, rgba(245,158,11,0.18), transparent 72%);"></div>
          <img class="ex-sticker" src="assets/stickers/traveling_boys.png" alt="Traveling boys" />
        </div>
        <div class="vocab-pill" id="ex5CVoc">لغتِ کتاب: <span class="en">travel</span> = سفر کردن</div>
        <div class="ex-fa-card" id="ex5CFa">«آیا اونا الان در حالِ سفر کردنن؟»</div>
        <div class="ex-hint-pill" id="ex5CHint">چند نفر (<span class="ltr" style="font-weight:700;">they</span>) ➔ <span class="ltr" style="font-weight:700;">Are</span></div>
        <div class="tok-row">
          <span class="tok t-be" id="e5c1">Are</span>
          <span class="tok" id="e5c2">they</span>
          <span class="tok t-ing" id="e5c3">traveling</span>
          <span class="tok t-q" id="e5c4">?</span>
        </div>
      </div>
    </div>

    <!-- ==================== SCENE 6: INTERACTIVE QUIZ ==================== -->
    <div class="scene" id="scene6">
      <div class="section-badge gold">⚡ آزمونِ ۲ ثانیه‌ای!</div>
      <img class="q6-sticker" src="assets/stickers/sara_booking.png" alt="Sara booking online" />
      <div class="vocab-pill" id="q6Voc">لغتِ کتاب: <span class="en">book</span> = رزرو کردن</div>
      <div class="q6-prompt" id="q6Prompt">«آیا سارا الان در حالِ رزرو آنلاین کردنه؟»</div>

      <div class="q6-opts">
        <div class="confetti-layer" id="confettiBox"></div>
        <div class="q6-opt" id="q6Opt1">
          <div class="q6-opt-num">۱</div>
          <div class="q6-opt-text">Does Sara booking online?</div>
          <div class="q6-opt-status" id="q6St1">❌</div>
        </div>
        <div class="q6-opt" id="q6Opt2">
          <div class="q6-opt-num" id="q6Num2">۲</div>
          <div class="q6-opt-text">Is Sara booking online?</div>
          <div class="q6-opt-status" id="q6St2">✅</div>
        </div>
      </div>

      <div class="timer-wrap" id="q6Timer">
        <div class="timer-num-box">
          <span class="t-digit" id="td2">۲</span>
          <span class="t-digit" id="td1">۱</span>
        </div>
        <div class="timer-track"><div class="timer-fill" id="q6Fill"></div></div>
      </div>

      <div class="q6-explain" id="q6Explain">
        سارا (یک نفر) + <span class="ltr" style="font-weight:700;">-ing</span> ➔ سوال با <span class="ltr" style="font-weight:700;color:#059669;">Is</span> (بدونِ <span class="ltr" style="font-weight:700;color:#E11D48;">Does</span>)
      </div>
    </div>

    <!-- ==================== SCENE 7: CHEAT-SHEET & CHALLENGE ==================== -->
    <div class="scene" id="scene7">
      <div class="section-badge">فرمولِ شبِ امتحان</div>

      <div class="s7-sheet" id="s7Sheet">
        <div class="s7-formula">
          <span class="f-chip f-be">Am / Is / Are</span>
          <span class="f-plus">+</span>
          <span class="f-chip f-sub">Subject</span>
          <span class="f-plus">+</span>
          <span class="f-chip f-ing">V-ing</span>
          <span class="f-plus">+</span>
          <span class="f-chip f-q">?</span>
        </div>
        <div class="s7-map-row">
          <span class="map-pill mp-am">Am ➔ I</span>
          <span class="map-pill mp-is">Is ➔ He / She / It</span>
          <span class="map-pill mp-are">Are ➔ We / You / They</span>
        </div>
      </div>

      <div class="s7-save" id="s7Save">🔖 این ویدیو رو سیو کن که شبِ امتحان یادت نره!</div>

      <div class="s7-next" id="s7Next">
        ویدیوی بعدی: <strong>جواب کوتاه با <span class="en">Yes / No</span></strong> در حالِ استمراری
      </div>

      <div class="s7-challenge" id="s7Challenge">
        <div class="s7-ch-tag">چالشِ کامنت 💬</div>
        <div class="s7-ch-sent"><span class="s7-ch-blank">&nbsp;&nbsp;&nbsp;&nbsp;</span> you watching TV?</div>
        <div class="s7-ch-ask">اولِ این جمله <span class="ltr" style="font-weight:700;color:#E11D48;">Do</span> میاد یا <span class="ltr" style="font-weight:700;color:#059669;">Are</span>؟ تو کامنت بنویس!</div>
      </div>
    </div>

  </div><!-- /stage-cam -->

  <!-- Bottom Progress Bar -->
  <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
</div>

<script src="assets/vendor/gsap.min.js"></script>
<script>
  const TOTAL = {TOTAL_DUR};

  // Build deterministic 18-particle confetti burst for Quiz reveal
  const confBox = document.getElementById('confettiBox');
  const confColors = ['#059669','#10B981','#F59E0B','#0284C7','#7C3AED','#EC4899'];
  const confParticles = [];
  for (let i = 0; i < 18; i++) {{
    const el = document.createElement('div');
    el.className = 'conf-p';
    el.style.background = confColors[i % confColors.length];
    el.style.width = (18 + (i % 3) * 6) + 'px';
    el.style.height = (12 + (i % 2) * 9) + 'px';
    confBox.appendChild(el);
    const angle = (Math.PI * 2 * i) / 18;
    const dist = 160 + (i % 4) * 55;
    confParticles.push({{ el, dx: Math.cos(angle) * dist, dy: Math.sin(angle) * dist * 0.65 - 30, rot: (i % 2 ? 1 : -1) * (140 + i * 25) }});
  }}

  const tl = gsap.timeline({{ paused: true }});

  // Global bottom progress bar
  tl.to('#progFill', {{ width: '100%', duration: TOTAL, ease: 'none' }}, 0);

  // Subtle ambient orb drift
  tl.to('.orb-1', {{ x: 40, y: 60, duration: TOTAL, ease: 'sine.inOut' }}, 0);
  tl.to('.orb-2', {{ x: -45, y: -55, duration: TOTAL, ease: 'sine.inOut' }}, 0);

  // ==================== SCENE 1: HOOK (0.00 -> 14.93) ====================
  tl.set('#scene1', {{ opacity: 1 }}, 0);
  tl.from('#s1Boy', {{ scale: 0.85, y: 24, opacity: 0, duration: 0.55, ease: 'back.out(1.6)' }}, 0.05);
  tl.fromTo('#s1B1', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 0.40);
  tl.fromTo('#s1B2', {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 3.45);
  tl.fromTo('#s1Tag', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 7.21);
  tl.fromTo('#s1Teaser', {{ y: 26, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 10.03);
  tl.to('#scene1', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 14.62);

  // ==================== SCENE 2: RULE & KINETIC SWAP (14.93 -> 41.71) ====================
  tl.fromTo('#scene2', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 14.93);
  tl.fromTo('#s2Pos', {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 15.30);
  // Pulse "Ali is studying." when spoken at 17.18
  tl.to('#s2Pos', {{ scale: 1.03, duration: 0.22, yoyo: true, repeat: 1, ease: 'power1.inOut' }}, 17.18);

  // Phase 2B: Lesson 1 Kinetic Recall (21.34 -> 29.34)
  tl.fromTo('#s2Recall', {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 21.34);
  // Right at 25.75 ("is می‌اومد اولِ جمله و می‌شد: Is he happy?"): curved SVG arc draws + is jumps over He!
  tl.set('#recallArc', {{ opacity: 1 }}, 25.75);
  tl.to('#recallArc', {{ strokeDashoffset: 0, duration: 0.65, ease: 'power2.out' }}, 25.75);
  tl.to('#recIs', {{ x: -164, y: -26, duration: 0.35, ease: 'power2.out' }}, 25.95);
  tl.to('#recIs', {{ y: 0, duration: 0.28, ease: 'bounce.out' }}, 26.30);
  tl.to('#recHe', {{ x: 104, duration: 0.45, ease: 'power2.inOut' }}, 26.05);
  // Ensure deterministic text for seeking backward/forward:
  tl.call(() => {{
    const t = tl.time();
    document.getElementById('recIs').textContent = t >= 26.25 ? 'Is' : 'is';
    document.getElementById('recHe').textContent = t >= 26.25 ? 'he' : 'He';
  }}, null, 26.25);
  tl.to('#recDot', {{ opacity: 0, duration: 0.20 }}, 27.65);
  tl.fromTo('#recQ', {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(2.0)' }}, 27.85);

  // Phase 2C: Hero Present Continuous Swap (29.34 -> 41.71)
  tl.to('#s2Recall', {{ opacity: 0, scale: 0.94, duration: 0.32, ease: 'power2.in' }}, 29.34);
  tl.fromTo('#s2Hero', {{ y: 30, scale: 0.95, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 29.60);

  // Hero curved arc + kinetic swap at 33.28 -> lands at 35.25 ("Is Ali studying?")
  tl.set('#heroArc', {{ opacity: 1 }}, 33.28);
  tl.to('#heroArc', {{ strokeDashoffset: 0, duration: 0.72, ease: 'power2.out' }}, 33.28);
  tl.to('#hIs', {{ x: -168, y: -38, duration: 0.42, ease: 'power2.out' }}, 33.65);
  tl.to('#hAli', {{ x: 120, duration: 0.50, ease: 'power2.inOut' }}, 33.80);
  tl.to('#hIs', {{ y: 0, duration: 0.32, ease: 'bounce.out' }}, 34.07);
  tl.to('#hDot', {{ opacity: 0, duration: 0.18 }}, 34.85);
  tl.fromTo('#hQ', {{ scale: 0.3, y: -30, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.42, ease: 'back.out(2.2)' }}, 35.15);

  // Mid-scene camera punch on hero landing (35.25)!
  tl.to('#stageCam', {{ scale: 1.032, duration: 0.14, ease: 'power2.out' }}, 35.25);
  tl.to('#stageCam', {{ scale: 1.0, duration: 0.28, ease: 'power2.inOut' }}, 35.39);

  // Hero Persian translation (36.66) + -ing lock pulse (39.22)
  tl.fromTo('#s2HeroFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'power2.out' }}, 36.66);
  tl.to('#hIng', {{ scale: 1.18, duration: 0.22, yoyo: true, repeat: 1, ease: 'power1.inOut' }}, 39.22);
  tl.fromTo('#s2IngLock', {{ y: 18, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.40, ease: 'back.out(1.6)' }}, 39.22);

  tl.to('#scene2', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 41.40);

  // ==================== SCENE 3: SUBJECT GROUPS (41.71 -> 65.40) ====================
  tl.fromTo('#scene3', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 41.71);

  // Card 1: Is (45.63)
  tl.fromTo('#gIs', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 45.63);
  tl.fromTo('#gIsEx', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 51.48);

  // Card 2: Are (52.98) + Spotlight dim Card 1
  tl.to('#gIs', {{ opacity: 0.46, scale: 0.97, duration: 0.35 }}, 52.98);
  tl.fromTo('#gAre', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 52.98);
  tl.fromTo('#gAreEx', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 60.01);

  // Card 3: Am (61.35) + Spotlight dim Card 2
  tl.to('#gAre', {{ opacity: 0.46, scale: 0.97, duration: 0.35 }}, 61.35);
  tl.fromTo('#gAm', {{ y: 28, opacity: 0, scale: 0.95 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 61.35);
  tl.fromTo('#gAmEx', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.5)' }}, 64.20);

  // Restore all 3 briefly before exit
  tl.to(['#gIs', '#gAre'], {{ opacity: 1, scale: 1, duration: 0.25 }}, 64.80);
  tl.to('#scene3', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 65.10);

  // ==================== SCENE 4: 3 EXAM TRAPS (65.40 -> 91.89) ====================
  tl.fromTo('#scene4', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 65.40);

  // Trap 1 (69.26) + shake
  tl.fromTo('#t1Card', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 69.26);
  tl.to('#t1Card', {{ x: -12, duration: 0.06, yoyo: true, repeat: 3 }}, 69.50);
  tl.fromTo('#t1Why', {{ scale: 0.85, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 71.92);
  tl.fromTo('#t1Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 75.42);

  // Trap 2 (77.78) + dim Trap 1 + shake
  tl.to('#t1Card', {{ opacity: 0.56, duration: 0.30 }}, 77.78);
  tl.fromTo('#t2Card', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 77.78);
  tl.to('#t2Card', {{ x: -12, duration: 0.06, yoyo: true, repeat: 3 }}, 78.02);
  tl.fromTo('#t2Why', {{ scale: 0.85, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 79.40);
  tl.fromTo('#t2Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 83.58);

  // Trap 3 (85.42) + dim Trap 2 + shake
  tl.to('#t2Card', {{ opacity: 0.56, duration: 0.30 }}, 85.42);
  tl.fromTo('#t3Card', {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 85.42);
  tl.to('#t3Card', {{ x: -12, duration: 0.06, yoyo: true, repeat: 3 }}, 85.66);
  tl.fromTo('#t3Why', {{ scale: 0.85, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 87.40);
  tl.fromTo('#t3Fix', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.5)' }}, 89.60);

  tl.to(['#t1Card', '#t2Card'], {{ opacity: 1, duration: 0.25 }}, 91.15);
  tl.to('#scene4', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 91.58);

  // ==================== SCENE 5: 3 TEXTBOOK EXAMPLES (91.89 -> 119.52) ====================
  tl.fromTo('#scene5', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 91.89);

  // 5A: Is Sara reading a book? (91.89 -> 102.23)
  tl.fromTo('#ex5A', {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 92.00);
  tl.fromTo('#ex5AFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 94.43);
  tl.fromTo('#ex5AHint', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 97.99);
  tl.fromTo(['#e5a1','#e5a2','#e5a3','#e5a4','#e5a5'],
    {{ y: 18, scale: 0.86, opacity: 0 }},
    {{ y: 0, scale: 1, opacity: 1, duration: 0.28, stagger: 0.14, ease: 'back.out(1.6)' }},
    100.10
  );
  tl.to('#ex5A', {{ opacity: 0, x: -30, duration: 0.28 }}, 101.95);

  // 5B: Are you visiting Tehran? (102.23 -> 111.28)
  tl.fromTo('#ex5B', {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.38, ease: 'power2.out' }}, 102.23);
  tl.fromTo('#ex5BVoc', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 102.57);
  tl.fromTo('#ex5BFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 104.65);
  tl.fromTo('#ex5BHint', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 107.37);
  tl.fromTo(['#e5b1','#e5b2','#e5b3','#e5b4','#e5b5'],
    {{ y: 18, scale: 0.86, opacity: 0 }},
    {{ y: 0, scale: 1, opacity: 1, duration: 0.28, stagger: 0.14, ease: 'back.out(1.6)' }},
    109.40
  );
  tl.to('#ex5B', {{ opacity: 0, x: -30, duration: 0.28 }}, 111.00);

  // 5C: Are they traveling? (111.28 -> 119.52)
  tl.fromTo('#ex5C', {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.38, ease: 'power2.out' }}, 111.28);
  tl.fromTo('#ex5CVoc', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.6)' }}, 111.51);
  tl.fromTo('#ex5CFa', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.36 }}, 113.79);
  tl.fromTo('#ex5CHint', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 116.09);
  tl.fromTo(['#e5c1','#e5c2','#e5c3','#e5c4'],
    {{ y: 18, scale: 0.86, opacity: 0 }},
    {{ y: 0, scale: 1, opacity: 1, duration: 0.28, stagger: 0.15, ease: 'back.out(1.6)' }},
    117.55
  );

  tl.to('#scene5', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 119.20);

  // ==================== SCENE 6: INTERACTIVE QUIZ (119.52 -> 144.61) ====================
  tl.fromTo('#scene6', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 119.52);
  tl.fromTo('#q6Voc', {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.34, ease: 'back.out(1.5)' }}, 120.52);
  tl.fromTo('#q6Prompt', {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38 }}, 122.64);
  tl.fromTo('#q6Opt1', {{ x: 32, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 126.79);
  tl.fromTo('#q6Opt2', {{ x: 32, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.38, ease: 'back.out(1.4)' }}, 129.35);

  // Numeric Countdown 2 -> 1 + Timer Bar (132.63 -> 134.63)
  tl.fromTo('#q6Timer', {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.20 }}, 132.45);
  tl.fromTo('#td2', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'back.out(1.8)' }}, 132.63);
  tl.to('#td2', {{ opacity: 0, scale: 0.7, duration: 0.14 }}, 133.50);
  tl.fromTo('#td1', {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'back.out(1.8)' }}, 133.63);
  tl.to('#q6Fill', {{ width: '0%', duration: 2.00, ease: 'none' }}, 132.63);
  tl.to('#q6Timer', {{ opacity: 0, duration: 0.18 }}, 134.55);

  // Correct Answer Reveal (134.63): Option 2 turns emerald + Camera Punch + Confetti Burst!
  tl.to('#q6Opt1', {{ opacity: 0.45, borderColor: '#FDA4AF', backgroundColor: '#FFF1F2', duration: 0.30 }}, 134.63);
  tl.to('#q6St1', {{ opacity: 1, duration: 0.22 }}, 134.63);
  tl.to('#q6Opt2', {{ borderColor: '#059669', backgroundColor: '#ECFDF5', scale: 1.03, duration: 0.32, ease: 'back.out(1.6)' }}, 134.63);
  tl.to('#q6Num2', {{ backgroundColor: '#059669', color: '#FFFFFF', duration: 0.25 }}, 134.63);
  tl.to('#q6St2', {{ opacity: 1, scale: 1.15, duration: 0.28, ease: 'back.out(2.0)' }}, 134.63);

  // Camera punch on correct answer
  tl.to('#stageCam', {{ scale: 1.03, duration: 0.14, ease: 'power2.out' }}, 134.63);
  tl.to('#stageCam', {{ scale: 1.0, duration: 0.28, ease: 'power2.inOut' }}, 134.77);

  // Confetti burst
  confParticles.forEach((p, idx) => {{
    tl.fromTo(p.el,
      {{ x: 0, y: 0, scale: 0.4, rotation: 0, opacity: 1 }},
      {{ x: p.dx, y: p.dy, scale: 1.15, rotation: p.rot, opacity: 0, duration: 1.15, ease: 'power2.out' }},
      134.65 + (idx % 3) * 0.02
    );
  }});

  // Staged Explanation (138.68)
  tl.fromTo('#q6Explain', {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 138.68);
  tl.to('#scene6', {{ opacity: 0, y: -24, duration: 0.32, ease: 'power2.in' }}, 144.30);

  // ==================== SCENE 7: CHEAT-SHEET, TEASER & CHALLENGE (144.61 -> 156.27) ====================
  tl.fromTo('#scene7', {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }}, 144.61);
  tl.fromTo('#s7Sheet', {{ scale: 0.94, y: 20, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.4)' }}, 144.75);
  tl.fromTo('#s7Save', {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.38, ease: 'back.out(1.6)' }}, 145.30);
  tl.to('#s7Save', {{ scale: 1.05, duration: 0.28, yoyo: true, repeat: 1 }}, 146.10);
  tl.fromTo('#s7Next', {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.4)' }}, 147.75);
  tl.fromTo('#s7Challenge', {{ y: 24, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.48, ease: 'back.out(1.5)' }}, 151.89);

  // Deterministic seek function for HyperFrames (handles dynamic text swaps cleanly)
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

  tl.eventCallback('onUpdate', () => {{
    updateDynamicText(tl.time());
  }});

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

# Also build the Emerald Reels Cover (1080x1920) matching Lesson 2 emerald family
COVER_DIR = os.path.join(BASE, "intermediate/part15-cover")
os.makedirs(COVER_DIR, exist_ok=True)
cover_html = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>Cover — سوالی کردن حالِ استمراری</title>
<style>
  @font-face { font-family: 'Vazirmatn'; src: url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight: 700; }
  @font-face { font-family: 'Vazirmatn'; src: url('assets/fonts/Vazirmatn-Bold.woff2') format('woff2'); font-weight: 800; }
  @font-face { font-family: 'Vazirmatn'; src: url('assets/fonts/Vazirmatn-Black.woff2') format('woff2'); font-weight: 900; }
  @font-face { font-family: 'Andika'; src: url('assets/fonts/Andika-Bold.ttf') format('truetype'); font-weight: 700; }
  @font-face { font-family: 'Lalezar'; src: url('assets/fonts/Lalezar-Regular.ttf') format('truetype'); font-weight: 400; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1920px; overflow: hidden;
    font-family: 'Vazirmatn', sans-serif;
    background: linear-gradient(155deg, #064E3B 0%, #047857 42%, #0D9488 100%);
    color: #FFFFFF;
  }
  .wrap {
    position: relative; width: 1080px; height: 1920px;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    padding: 120px 72px;
  }
  .grid {
    position: absolute; inset: 0;
    background-image: radial-gradient(rgba(255,255,255,0.12) 2px, transparent 2px);
    background-size: 40px 40px;
  }
  .glow {
    position: absolute; width: 820px; height: 820px; border-radius: 999px;
    background: radial-gradient(circle, rgba(251,191,36,0.22), transparent 68%);
    top: 520px; left: 130px;
  }
  .center-card {
    position: relative; z-index: 2;
    width: 920px;
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(12px);
    border: 4px solid rgba(255,255,255,0.28);
    border-radius: 48px;
    padding: 58px 46px 64px;
    text-align: center;
    box-shadow: 0 30px 70px rgba(0,0,0,0.32);
  }
  .top-pill {
    display: inline-block;
    background: #FBBF24; color: #064E3B;
    font-size: 34px; font-weight: 900;
    padding: 12px 36px; border-radius: 999px;
    margin-bottom: 32px;
  }
  .main-title {
    font-family: 'Lalezar', sans-serif;
    font-size: 112px; line-height: 1.15;
    color: #FFFFFF;
    text-shadow: 0 10px 26px rgba(0,0,0,0.30);
    margin-bottom: 18px;
  }
  .sub-title {
    font-size: 52px; font-weight: 900;
    color: #FEF3C7;
    margin-bottom: 38px;
  }
  .formula {
    display: inline-flex; align-items: center; gap: 14px;
    direction: ltr; unicode-bidi: isolate;
    background: #FFFFFF; color: #064E3B;
    padding: 20px 36px; border-radius: 26px;
    font-family: 'Andika', sans-serif; font-weight: 700; font-size: 42px;
    box-shadow: 0 14px 32px rgba(0,0,0,0.22);
    margin-bottom: 34px;
  }
  .formula .q {
    background: #F59E0B; color: #FFF; padding: 2px 18px; border-radius: 14px;
  }
  .brand {
    font-family: 'Andika', sans-serif; font-weight: 700; font-size: 34px;
    direction: ltr; unicode-bidi: isolate;
    color: #A7F3D0; letter-spacing: 0.6px;
  }
</style>
</head>
<body>
<div class="wrap" data-composition-id="cover-p15" data-start="0" data-duration="1" data-width="1080" data-height="1920">
  <div class="grid"></div>
  <div class="glow"></div>
  <div class="center-card">
    <div class="top-pill">گرامر پایه نهم • درس ۲</div>
    <div class="main-title">سوالی کردن</div>
    <div class="sub-title">حالِ استمراری (Yes / No)</div>
    <div class="formula">Am / Is / Are + S + V-ing <span class="q">?</span></div>
    <div class="brand">@Prospect.pro</div>
  </div>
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

print("Built reel-grammar9-l2-part15/index.html and part15-cover/index.html successfully!")
