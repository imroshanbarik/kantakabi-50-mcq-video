# -*- coding: utf-8 -*-
"""
Renders 252 crisp 1280x720 slides for କାନ୍ତକବି ଲକ୍ଷ୍ମୀକାନ୍ତ ମହାପାତ୍ର
using Lohit Odia (verified 100% accurate Odia conjunct shaping)
and an emerald-teal-royal-indigo dark neon-grid classroom theme.
"""
import html, os, sys, time
from playwright.sync_api import sync_playwright

BASE_DIR = "/home/antigravity/kk_video"
sys.path.insert(0, BASE_DIR)
from mcqs_data import (
    MCQS, INTRO_TITLE, INTRO_BADGE, HEADER_PILL, HEADER_SUB, TEACHER_NAME,
    OUTRO_LINE_1, OUTRO_LINE_2, OUTRO_LINE_3, to_odia_num
)

SLIDES_DIR = os.path.join(BASE_DIR, "slides")
os.makedirs(SLIDES_DIR, exist_ok=True)

SHARED_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1280px; height: 720px; overflow: hidden;
  background: #07101C; color: #F1F5F9;
  font-family: "Lohit Odia", "Noto Sans", sans-serif;
  -webkit-font-smoothing: antialiased;
}
.canvas {
  position: relative; width: 1280px; height: 720px;
  background-color: #07101C;
  background-image:
    radial-gradient(ellipse 75% 48% at 50% -10%, rgba(20, 184, 166, 0.20), transparent 65%),
    radial-gradient(ellipse 55% 40% at 92% 8%, rgba(99, 102, 241, 0.19), transparent 60%),
    radial-gradient(ellipse 50% 45% at 8% 95%, rgba(16, 185, 129, 0.13), transparent 60%),
    linear-gradient(to right, rgba(148, 163, 184, 0.055) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(148, 163, 184, 0.055) 1px, transparent 1px);
  background-size: 100% 100%, 100% 100%, 100% 100%, 38px 38px, 38px 38px;
  display: flex; flex-direction: column;
}
.top-stripe { height: 5px; width: 100%; background: linear-gradient(90deg, #10B981 0%, #06B6D4 50%, #818CF8 100%); flex-shrink: 0; }
.header {
  display: flex; align-items: center; justify-content: space-between;
  padding: 15px 40px 11px 40px;
  border-bottom: 1px solid rgba(148, 163, 184, 0.14);
  background: rgba(12, 22, 38, 0.72); flex-shrink: 0;
}
.header-left { display: flex; align-items: center; gap: 14px; }
.chapter-pill {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.22), rgba(6, 182, 212, 0.12));
  border: 1px solid rgba(52, 211, 153, 0.5);
  color: #6EE7B7; font-size: 15px; font-weight: 700;
  padding: 6px 15px 8px 15px; line-height: 1.45; border-radius: 999px;
}
.header-title { font-size: 22px; font-weight: 700; color: #F8FAFC; line-height: 1.35; }
.header-sub { font-size: 13px; color: #94A3B8; line-height: 1.4; }
.header-right { display: flex; align-items: center; gap: 14px; }
.teacher-pill {
  display: flex; align-items: center; gap: 10px;
  background: rgba(30, 41, 59, 0.85);
  border: 1px solid rgba(45, 212, 191, 0.34);
  padding: 6px 16px 6px 8px; border-radius: 999px;
}
.teacher-avatar {
  width: 32px; height: 32px; border-radius: 50%;
  background: linear-gradient(135deg, #10B981, #0EA5E9);
  display: flex; align-items: center; justify-content: center;
  font-size: 15px; font-weight: 700; color: white;
}
.teacher-info { display: flex; flex-direction: column; line-height: 1.28; }
.teacher-role { font-size: 10.5px; color: #5EEAD4; font-weight: 700; }
.teacher-name { font-size: 14.5px; color: #F1F5F9; font-weight: 700; }
.counter-pill {
  background: linear-gradient(135deg, rgba(20, 184, 166, 0.25), rgba(99, 102, 241, 0.25));
  border: 1px solid rgba(45, 212, 191, 0.5);
  color: #CCFBF1; font-size: 18px; font-weight: 700;
  padding: 8px 18px 9px 18px; line-height: 1.4; border-radius: 12px;
  min-width: 150px; text-align: center;
}
.progress-track { height: 5px; width: 100%; background: rgba(30, 41, 59, 0.9); flex-shrink: 0; }
.progress-fill { height: 100%; background: linear-gradient(90deg, #10B981 0%, #06B6D4 55%, #A78BFA 100%); }
.main { flex: 1; display: flex; flex-direction: column; padding: 20px 42px 14px 42px; gap: 16px; min-height: 0; }
.q-card {
  background: linear-gradient(180deg, rgba(16, 30, 52, 0.95) 0%, rgba(12, 22, 40, 0.96) 100%);
  border: 1.5px solid rgba(45, 212, 191, 0.34);
  border-radius: 20px; padding: 18px 28px 22px 28px;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.06);
  display: flex; flex-direction: column; gap: 10px;
}
.q-meta-row { display: flex; align-items: center; justify-content: space-between; }
.q-badge {
  background: rgba(20, 184, 166, 0.18); border: 1px solid rgba(45, 212, 191, 0.5);
  color: #5EEAD4; font-size: 16px; font-weight: 700;
  padding: 5px 15px 7px 15px; line-height: 1.45; border-radius: 999px;
}
.status-chip { font-size: 15px; font-weight: 700; padding: 6px 16px 8px 16px; line-height: 1.48; border-radius: 999px; }
.status-ask { background: rgba(99, 102, 241, 0.2); border: 1px solid rgba(129, 140, 248, 0.45); color: #C7D2FE; }
.status-think { background: rgba(245, 158, 11, 0.22); border: 1px solid rgba(251, 191, 36, 0.6); color: #FDE68A; }
.status-ans { background: rgba(16, 185, 129, 0.22); border: 1px solid rgba(52, 211, 153, 0.6); color: #6EE7B7; }
.q-text { font-size: 30px; font-weight: 700; line-height: 1.54; color: #FFFFFF; }
.q-text.compact { font-size: 25.5px; line-height: 1.48; }
.q-text.xcompact { font-size: 23px; line-height: 1.45; }
.options-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 13px; }
.opt {
  display: flex; align-items: center; gap: 15px;
  background: rgba(15, 26, 46, 0.92);
  border: 1.5px solid rgba(148, 163, 184, 0.24);
  border-radius: 16px; padding: 14px 20px; min-height: 74px;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
}
.opt.compact { padding: 12px 16px; min-height: 68px; gap: 12px; }
.opt-key {
  width: 44px; height: 44px; border-radius: 12px;
  background: rgba(24, 38, 60, 0.95);
  border: 1.5px solid rgba(94, 234, 212, 0.45);
  color: #5EEAD4; font-size: 23px; font-weight: 700;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.opt-text { font-size: 23px; font-weight: 600; color: #E2E8F0; line-height: 1.38; flex: 1; }
.opt-text.compact { font-size: 19.5px; line-height: 1.36; }
.opt.correct {
  background: linear-gradient(135deg, rgba(6, 78, 59, 0.95) 0%, rgba(4, 120, 87, 0.65) 100%);
  border: 2.5px solid #34D399;
  box-shadow: 0 0 28px rgba(16, 185, 129, 0.32), inset 0 1px 0 rgba(167, 243, 208, 0.25);
}
.opt.correct .opt-key { background: #10B981; border-color: #6EE7B7; color: #022C22; }
.opt.correct .opt-text { color: #FFFFFF; font-weight: 700; }
.opt-check {
  width: 32px; height: 32px; border-radius: 50%;
  background: #10B981; color: #022C22;
  display: flex; align-items: center; justify-content: center;
  font-size: 19px; font-weight: 900; flex-shrink: 0;
}
.opt.dim { opacity: 0.42; border-color: rgba(148, 163, 184, 0.14); }
.bottom-zone { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; }
.prompt-bar {
  width: 100%; background: rgba(15, 23, 42, 0.72);
  border: 1px dashed rgba(45, 212, 191, 0.42);
  border-radius: 16px; padding: 18px 28px;
  display: flex; align-items: center; justify-content: space-between;
  color: #CBD5E1; font-size: 20px; font-weight: 600; line-height: 1.45;
}
.prompt-wave { display: flex; align-items: center; gap: 5px; }
.wave-bar { width: 5px; border-radius: 3px; background: #2DD4BF; }
.timer-card {
  width: 100%;
  background: linear-gradient(135deg, rgba(120, 53, 15, 0.44), rgba(15, 23, 42, 0.90));
  border: 2px solid rgba(251, 191, 36, 0.58);
  border-radius: 18px; padding: 14px 32px;
  display: flex; align-items: center; justify-content: space-between;
  box-shadow: 0 0 28px rgba(245, 158, 11, 0.18);
}
.timer-left { display: flex; flex-direction: column; gap: 4px; }
.timer-heading { font-size: 24px; font-weight: 700; color: #FDE68A; line-height: 1.4; }
.timer-sub { font-size: 16px; color: #E2E8F0; line-height: 1.45; }
.timer-circle { position: relative; width: 82px; height: 82px; }
.timer-circle svg { transform: rotate(-90deg); }
.timer-num { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-size: 36px; font-weight: 700; color: #FEF08A; }
.exp-card {
  width: 100%;
  background: linear-gradient(135deg, rgba(12, 24, 42, 0.96) 0%, rgba(14, 38, 48, 0.94) 100%);
  border: 1.5px solid rgba(45, 212, 191, 0.48);
  border-left: 7px solid #10B981;
  border-radius: 16px; padding: 15px 26px 17px 26px;
  display: flex; flex-direction: column; gap: 6px;
  box-shadow: 0 10px 26px rgba(0, 0, 0, 0.3);
}
.exp-header { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.exp-title { font-size: 17.5px; font-weight: 700; color: #5EEAD4; line-height: 1.45; white-space: nowrap; }
.ans-tag {
  background: rgba(16, 185, 129, 0.22); border: 1px solid rgba(52, 211, 153, 0.55);
  color: #A7F3D0; font-size: 15.5px; font-weight: 700;
  padding: 5px 15px 7px 15px; line-height: 1.4; border-radius: 999px;
  max-width: 780px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.exp-body { font-size: 21px; line-height: 1.55; color: #F1F5F9; }
.footer {
  height: 42px; padding: 0 42px;
  border-top: 1px solid rgba(148, 163, 184, 0.14);
  background: rgba(5, 10, 22, 0.85);
  display: flex; align-items: center; justify-content: space-between;
  font-size: 13.5px; line-height: 1.45; color: #94A3B8; flex-shrink: 0;
}
.footer strong { color: #E2E8F0; }
.hero-canvas { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 40px 80px; text-align: center; }
.hero-badge {
  display: inline-block; background: rgba(16, 185, 129, 0.2); border: 1.5px solid rgba(52, 211, 153, 0.55);
  color: #A7F3D0; font-size: 20px; font-weight: 700; padding: 9px 26px 11px 26px; line-height: 1.45; border-radius: 999px; margin-bottom: 22px;
}
.hero-title { font-size: 58px; font-weight: 700; color: #FFFFFF; line-height: 1.3; text-shadow: 0 6px 32px rgba(20, 184, 166, 0.42); margin-bottom: 14px; }
.hero-sub { font-size: 25px; color: #5EEAD4; font-weight: 600; margin-bottom: 34px; }
.hero-cards { display: flex; gap: 22px; margin-bottom: 36px; }
.hero-stat { background: rgba(15, 23, 42, 0.82); border: 1.5px solid rgba(148, 163, 184, 0.25); border-radius: 18px; padding: 18px 34px; min-width: 215px; }
.hero-stat-num { font-size: 36px; font-weight: 700; color: #34D399; line-height: 1.25; }
.hero-stat-label { font-size: 17px; color: #CBD5E1; margin-top: 6px; }
.hero-teacher {
  display: inline-flex; align-items: center; gap: 14px; background: rgba(30, 41, 59, 0.88);
  border: 1.5px solid rgba(45, 212, 191, 0.4); padding: 10px 28px 10px 12px; border-radius: 999px;
}
.hero-teacher-av {
  width: 46px; height: 46px; border-radius: 50%; background: linear-gradient(135deg, #10B981, #0EA5E9);
  display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 700; color: #FFFFFF;
}
.hero-teacher-text { text-align: left; line-height: 1.28; }
.hero-teacher-role { font-size: 13px; color: #5EEAD4; font-weight: 700; }
.hero-teacher-name { font-size: 20px; color: #FFFFFF; font-weight: 700; }
.outro-tips {
  background: rgba(15, 23, 42, 0.86); border: 1.5px solid rgba(45, 212, 191, 0.42);
  border-radius: 20px; padding: 22px 42px; margin-bottom: 30px; text-align: left; max-width: 1000px;
}
.outro-tip-line { font-size: 20px; color: #E2E8F0; line-height: 1.85; }
"""

def build_intro_html():
    return f"""<!DOCTYPE html><html lang="or"><head><meta charset="UTF-8"><style>{SHARED_CSS}</style></head>
<body><div class="canvas"><div class="top-stripe"></div><div class="hero-canvas">
  <div class="hero-badge">{html.escape(INTRO_BADGE)}</div>
  <h1 class="hero-title">{html.escape(INTRO_TITLE)}</h1>
  <div class="hero-sub">{html.escape(HEADER_SUB)}</div>
  <div class="hero-cards">
    <div class="hero-stat"><div class="hero-stat-num">୫୦ଟି</div><div class="hero-stat-label">MCQ ପ୍ରଶ୍ନ ଓ ଉତ୍ତର</div></div>
    <div class="hero-stat"><div class="hero-stat-num" style="color:#FCD34D;">୩ ସେକେଣ୍ଡ</div><div class="hero-stat-label">ଭାବିବା ପାଇଁ ସମୟ</div></div>
    <div class="hero-stat"><div class="hero-stat-num" style="color:#67E8F9;">ସହଜ ବ୍ୟାଖ୍ୟା</div><div class="hero-stat-label">ଶିକ୍ଷକଙ୍କ ସହ ଅଧ୍ୟୟନ</div></div>
  </div>
  <div class="hero-teacher"><div class="hero-teacher-av">ଶି</div>
    <div class="hero-teacher-text"><div class="hero-teacher-role">ଶିକ୍ଷକ / ପ୍ରସ୍ତୁତକର୍ତ୍ତା</div><div class="hero-teacher-name">{html.escape(TEACHER_NAME)}</div></div>
  </div>
</div><div class="footer"><div><strong>{html.escape(INTRO_TITLE)}</strong> — ୫୦ଟି ବହୁ ବିକଳ୍ପ ପ୍ରଶ୍ନ (MCQ) ଓ ସଠିକ୍ ବ୍ୟାଖ୍ୟା</div><div>BSE Odisha Class X Board Exam Preparation</div></div></div></body></html>"""

def build_outro_html():
    return f"""<!DOCTYPE html><html lang="or"><head><meta charset="UTF-8"><style>{SHARED_CSS}</style></head>
<body><div class="canvas"><div class="top-stripe"></div><div class="hero-canvas">
  <div class="hero-badge">✓ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା — ୫୦ / ୫୦ ପ୍ରଶ୍ନ</div>
  <h1 class="hero-title" style="font-size:60px;">ବହୁତ ବଢ଼ିଆ ପିଲାମାନେ!</h1>
  <div class="hero-sub" style="margin-bottom:26px;">‘{html.escape(INTRO_TITLE)}’ — ୫୦ଟି MCQ ଆଲୋଚନା ସମାପ୍ତ</div>
  <div class="outro-tips">
    <div class="outro-tip-line">{html.escape(OUTRO_LINE_1)}</div>
    <div class="outro-tip-line">{html.escape(OUTRO_LINE_2)}</div>
    <div class="outro-tip-line">{html.escape(OUTRO_LINE_3)}</div>
  </div>
  <div class="hero-teacher"><div class="hero-teacher-av">ଶି</div>
    <div class="hero-teacher-text"><div class="hero-teacher-role">ଶୁଭକାମନା ସହ — ଶିକ୍ଷକ</div><div class="hero-teacher-name">{html.escape(TEACHER_NAME)}</div></div>
  </div>
</div><div class="footer"><div><strong>{html.escape(INTRO_TITLE)}</strong> — ମନଦେଇ ପାଠ ପଢ଼ନ୍ତୁ, ନିଶ୍ଚୟ ସଫଳ ହେବେ।</div><div>BSE Odisha Class X • MIL Odia</div></div></div></body></html>"""

def build_question_html(q, mode, countdown=0):
    qid = q["id"]; oid = to_odia_num(qid); pct = (qid / 50.0) * 100.0; ans = q["answer"]
    qlen = len(q["question"])
    qcls = "q-text xcompact" if qlen > 86 else ("q-text compact" if qlen > 56 else "q-text")
    mlen = max(len(v) for v in q["options"].values())
    oe, ot = (" compact", "opt-text compact") if mlen > 26 else ("", "opt-text")
    if mode == "ask":
        st = '<span class="status-chip status-ask">● ପ୍ରଶ୍ନ ଶୁଣନ୍ତୁ</span>'
    elif mode == "think":
        st = f'<span class="status-chip status-think">⏱ ଭାବିବାର ସମୟ ({to_odia_num(countdown)})</span>'
    else:
        st = '<span class="status-chip status-ans">✓ ସଠିକ୍ ଉତ୍ତର</span>'
    opts = []
    for k in ["କ", "ଖ", "ଗ", "ଘ"]:
        v = html.escape(q["options"][k])
        if mode == "ans":
            cls, chk = (f"opt correct{oe}", '<div class="opt-check">✓</div>') if k == ans else (f"opt dim{oe}", "")
        else:
            cls, chk = f"opt{oe}", ""
        opts.append(f'<div class="{cls}"><div class="opt-key">{k}</div><div class="{ot}">{v}</div>{chk}</div>')
    if mode == "ask":
        bot = '<div class="prompt-bar"><div>ପ୍ରଶ୍ନଟିକୁ ମନଦେଇ ଶୁଣନ୍ତୁ ଓ ନିଜ ଉତ୍ତର ଭାବି ରଖନ୍ତୁ...</div><div class="prompt-wave">' + ''.join(f'<div class="wave-bar" style="height:{h}px;"></div>' for h in [14,26,18,30,20,12]) + '</div></div>'
    elif mode == "think":
        c = 2 * 3.14159 * 34; off = c * (1.0 - countdown / 3.0)
        bot = f'<div class="timer-card"><div class="timer-left"><div class="timer-heading">ନିଜ ସଠିକ୍ ଉତ୍ତର ବାଛନ୍ତୁ!</div><div class="timer-sub">କ • ଖ • ଗ • ଘ ମଧ୍ୟରୁ ସଠିକ୍ ବିକଳ୍ପଟି କ’ଣ ହେବ ଭାବନ୍ତୁ</div></div><div class="timer-circle"><svg width="82" height="82" viewBox="0 0 82 82"><circle cx="41" cy="41" r="34" fill="none" stroke="rgba(251,191,36,0.2)" stroke-width="7"/><circle cx="41" cy="41" r="34" fill="none" stroke="#FBBF24" stroke-width="7" stroke-linecap="round" stroke-dasharray="{c:.2f}" stroke-dashoffset="{off:.2f}"/></svg><div class="timer-num">{to_odia_num(countdown)}</div></div></div>'
    else:
        bot = f'<div class="exp-card"><div class="exp-header"><div class="exp-title">★ ଶିକ୍ଷକଙ୍କ ବ୍ୟାଖ୍ୟା</div><div class="ans-tag">ସଠିକ୍ ଉତ୍ତର: {ans}) {html.escape(q["options"][ans])}</div></div><div class="exp-body">{html.escape(q["explanation"])}</div></div>'
    return f"""<!DOCTYPE html><html lang="or"><head><meta charset="UTF-8"><style>{SHARED_CSS}</style></head>
<body><div class="canvas"><div class="top-stripe"></div>
<header class="header"><div class="header-left"><div class="chapter-pill">{html.escape(HEADER_PILL)}</div><div><div class="header-title">{html.escape(INTRO_TITLE)}</div><div class="header-sub">{html.escape(HEADER_SUB)}</div></div></div>
<div class="header-right"><div class="teacher-pill"><div class="teacher-avatar">ଶି</div><div class="teacher-info"><span class="teacher-role">ଶିକ୍ଷକ</span><span class="teacher-name">ରୋଶନ ବାରିକ</span></div></div><div class="counter-pill">ପ୍ରଶ୍ନ {oid} / ୫୦</div></div></header>
<div class="progress-track"><div class="progress-fill" style="width: {pct:.2f}%;"></div></div>
<main class="main"><div class="q-card"><div class="q-meta-row"><div class="q-badge">ପ୍ରଶ୍ନ {oid}</div>{st}</div><div class="{qcls}">{html.escape(q['question'])}</div></div>
<div class="options-grid">{''.join(opts)}</div><div class="bottom-zone">{bot}</div></main>
<footer class="footer"><div><strong>{html.escape(INTRO_TITLE)}</strong> — ୫୦ଟି MCQ ଓ ସଠିକ୍ ବ୍ୟାଖ୍ୟା</div><div>ପ୍ରସ୍ତୁତକର୍ତ୍ତା: Roshan Barik (ରୋଶନ ବାରିକ)</div></footer></div></body></html>"""

def main():
    t0 = time.time()
    jobs = [("intro.png", build_intro_html())]
    for q in MCQS:
        qid = q["id"]
        jobs += [(f"q{qid:02d}_ask.png", build_question_html(q, "ask")), (f"q{qid:02d}_t3.png", build_question_html(q, "think", 3)),
                 (f"q{qid:02d}_t2.png", build_question_html(q, "think", 2)), (f"q{qid:02d}_t1.png", build_question_html(q, "think", 1)),
                 (f"q{qid:02d}_ans.png", build_question_html(q, "ans"))]
    jobs.append(("outro.png", build_outro_html()))
    print(f"Rendering {len(jobs)} slides with Lohit Odia...", flush=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        for i, (fn, h) in enumerate(jobs, 1):
            pg.set_content(h, wait_until="domcontentloaded")
            pg.screenshot(path=os.path.join(SLIDES_DIR, fn), type="png")
            if i % 50 == 0 or i == 1 or i == len(jobs):
                print(f"  [{i}/{len(jobs)}] {fn} ({time.time()-t0:.1f}s)", flush=True)
        b.close()
    print(f"DONE rendering {len(jobs)} slides in {time.time()-t0:.1f}s!", flush=True)

if __name__ == "__main__":
    main()
