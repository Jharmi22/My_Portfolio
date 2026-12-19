from html import escape
from pathlib import Path

import streamlit as st

# =====================================================================
# IDENTITY
# =====================================================================
NAME = "Jharmiyanto Kurnia Pasangkin"
FIRST_NAME = "Jharmiyanto"
LAST_NAME = "Kurnia Pasangkin"
INITIALS = "JK"
TAGLINE = "Computer Vision · RAG · Generative AI"
ROLE = "Aspiring Data Scientist"
LOCATION = "Samarinda, Indonesia"
INTRO = (
    "Information Systems graduate with experience in data management and "
    "telecommunications project administration. I turn machine learning "
    "experiments into projects that are ready to present."
)
BIO = (
    "Information Systems graduate with professional experience in data management "
    "and telecommunications project administration. Proficient in Microsoft Excel, "
    "SQL, Python, and data visualization, with hands-on experience in data "
    "verification, reporting, and ensuring data accuracy. Currently enrolled in the "
    "Data Science & Machine Learning bootcamp at Dibimbing.id, building projects in "
    "computer vision, RAG, and generative AI."
)
EMAIL = "krn.pasangkin@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jharmiyanto-kurnia-pasangkin/"
GITHUB = "https://github.com/Jharmi22"

STATS = [("3", "Data Science & AI projects"), ("100+", "SSV & LV documents managed"),
         ("3.78", "GPA out of 4.00")]

SKILLS = [
    ("🐍", "Programming & Databases",
     ["Python", "Pandas", "NumPy", "Scikit-Learn", "SQL (MySQL)", "PHP", "JavaScript"]),
    ("🤖", "Data Science & ML",
     ["Preprocessing", "Feature Engineering", "Supervised & Unsupervised", "Model Evaluation",
      "Deep Learning (TF/Keras)", "NLP", "Computer Vision", "Generative AI"]),
    ("📊", "Analytics & Visualization",
     ["EDA", "Matplotlib", "Seaborn", "Excel (Pivot, VLOOKUP)", "Statistics", "Data Mining"]),
    ("🛠️", "Tools",
     ["Jupyter Notebook", "Google Colab", "Git & GitHub", "VS Code", "Streamlit"]),
]

EXPERIENCE = [
    ("Dec 2025 – Dec 2026", "Staff Document SSV & LV · PT Mingze Technology Indonesia",
     "Telkomsel Project (ZTE-Telkomsel), remote. Led Single Site Verification (SSV) and Lock Value "
     "(LV) documentation as PIC for Telkomsel network deployment projects, covering 100+ documents. "
     "Analyzed site performance against KPI requirements and monitored network parameters (alarms, "
     "packet loss, VSWR) to confirm site readiness."),
    ("Jun – Dec 2025", "Staff Document SSV & LV · PT GCI",
     "Telkomsel Project (ZTE-Telkomsel), remote. Managed SSV and LV documentation, verified site KPI "
     "performance before submission, and tracked approvals via iOMS and iEPMS."),
]

EDUCATION = [
    ("Jul 2020 – Sep 2024", "Bachelor of Information Systems · Mulawarman University",
     "GPA 3.78/4.00. Final project: a web-based Official Travel Letter Information System for "
     "Balai Wilayah Sungai Kalimantan IV Samarinda, built with the Waterfall methodology."),
    ("Ongoing", "Data Science & Machine Learning Bootcamp · Dibimbing.id", ""),
    ("Aug – Dec 2022", "Front-End Web Development Batch 3 · Skilvul", ""),
    ("Jul – Aug 2022", "Application Development Foundations · Fresh Graduate Academy (FGA)", ""),
]

PROJECTS = [
    {
        "title": "Construction Helmet Detection",
        "icon": "🦺",
        "category": "Computer Vision",
        "tech": ["Python", "YOLOv8", "OpenCV", "ONNX Runtime"],
        "short": "Hardhat / NO-Hardhat detection on 44K images with YOLOv8, exported to ONNX.",
        "details": [
            "Trained and compared 3 YOLOv8 configurations to detect Hardhat / NO-Hardhat on a "
            "44K-image dataset.",
            "Used weighted sampling to handle class imbalance.",
            "Best model (YOLOv8s) reached mAP@0.5 of 0.904 and mAP@0.5:0.95 of 0.559 on the test set; "
            "exported to ONNX with near-identical accuracy (mAP difference below 0.005).",
        ],
        "metrics": [("mAP@0.5", "0.904"), ("mAP@0.5:0.95", "0.559")],
        "image": "helmet.png",
        "url": "https://github.com/Jharmi22/Construction_Helmet_Detection-",
    },
    {
        "title": "RAG Chatbot: Consumer Behavior",
        "icon": "💬",
        "category": "NLP / RAG",
        "tech": ["Python", "ChromaDB", "multilingual-e5", "Gemini API"],
        "short": "RAG chatbot with vector search that refuses out-of-scope questions without hallucinating.",
        "details": [
            "Built a Retrieval-Augmented Generation chatbot with section-aware chunking and vector search.",
            "Includes knowledge base management: add, replace, and delete documents.",
            "Tuned chunk size and embedding setup (Hit@3 = 1.0, MRR = 0.938); correctly refused 3/3 "
            "out-of-scope questions with no hallucination.",
        ],
        "metrics": [("Hit@3", "1.0"), ("MRR", "0.938")],
        "image": "rag.png",
        "url": "https://github.com/Jharmi22/RAG-Chatbot_Consumer-Behavior-Knowledge-Assistant",
    },
    {
        "title": "Generative AI Product Advertising",
        "icon": "🧋",
        "category": "Generative AI",
        "tech": ["Python", "Stable Diffusion 1.5", "ControlNet", "IP-Adapter", "LoRA"],
        "short": "Advertising visuals from a single product photo using inpainting, ControlNet, IP-Adapter, and LoRA.",
        "details": [
            "Generated advertising visuals from a product photo (Es Teh) using inpainting, ControlNet, "
            "IP-Adapter, and LoRA, preserving the original product pixels.",
            "Compared techniques and parameters (seed, control scale) systematically to find the "
            "fidelity vs. creativity trade-off.",
        ],
        "metrics": [],
        "image": "esteh.png",
        "url": "https://github.com/Jharmi22/Generative_AI_Product-Advertising--Es-Teh-",
    },
]

ASSETS = Path(__file__).parent / "assets"
# =====================================================================

st.set_page_config(page_title=f"{NAME} | Portfolio", page_icon="💼", layout="wide",
                   initial_sidebar_state="collapsed")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--red:#e11d2e;--red-soft:rgba(225,29,46,.10);--ink:#0b0f19;--muted:#64748b;--line:#e5e7eb;--soft:#f8fafc;}
html,body,[data-testid="stApp"]{background:#ffffff !important;color:var(--ink);}
[data-testid="stApp"],[data-testid="stApp"] p,[data-testid="stApp"] li,.pf,.pf *{font-family:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif;}
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],footer,#MainMenu{display:none !important;}
[data-testid="stMain"]{scroll-behavior:smooth;}
.block-container{max-width:1120px !important;padding:92px 24px 32px !important;}
.anchor{position:relative;top:-90px;height:0;}

/* ---------- navbar ---------- */
.nav{position:fixed;top:0;left:0;right:0;z-index:1000;background:rgba(255,255,255,.9);backdrop-filter:blur(12px);
border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;
padding:13px max(20px,calc((100vw - 1120px)/2 + 24px));}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--ink);text-decoration:none;}
.logo-mark{width:38px;height:38px;border-radius:11px;background:linear-gradient(135deg,#e11d2e,#9f1239);color:#fff;
display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px;letter-spacing:.5px;}
.logo small{display:block;font-weight:500;color:var(--muted);font-size:11px;line-height:1.1;}
.nav-links{display:flex;gap:30px;}
.nav-links a{color:var(--ink);text-decoration:none;font-size:14px;font-weight:600;position:relative;padding:4px 0;}
.nav-links a:after{content:"";position:absolute;left:0;bottom:-2px;height:2px;width:0;background:var(--red);transition:width .25s;}
.nav-links a:hover{color:var(--red);}
.nav-links a:hover:after{width:100%;}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 24px;border-radius:999px;font-weight:700;font-size:14px;
text-decoration:none !important;transition:transform .2s,box-shadow .2s,background .2s;cursor:pointer;}
.btn:hover{transform:translateY(-3px);}
.btn-red{background:var(--red);color:#fff !important;box-shadow:0 10px 24px rgba(225,29,46,.28);}
.btn-red:hover{box-shadow:0 14px 30px rgba(225,29,46,.4);}
.btn-line{background:#fff;color:var(--ink) !important;border:1.5px solid var(--line);}
.btn-line:hover{border-color:var(--red);color:var(--red) !important;}
.btn-sm{padding:9px 20px;font-size:13px;}

/* ---------- hero ---------- */
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:36px;align-items:center;min-height:540px;padding:10px 0 30px;}
.eyebrow{color:var(--red);font-weight:800;font-size:12.5px;letter-spacing:2.5px;margin-bottom:14px;}
.name{font-size:62px;line-height:1.03;font-weight:800;margin:0 0 14px;letter-spacing:-1.5px;color:var(--ink);}
.red{color:var(--red);}
.role{font-size:20px;font-weight:600;color:#334155;margin-bottom:6px;}
.type{display:inline-block;animation:reveal 4.5s steps(34) infinite alternate;border-right:3px solid var(--red);padding-right:6px;}
@keyframes reveal{0%{clip-path:inset(0 100% 0 0);}55%,100%{clip-path:inset(0 0 0 0);}}
.lead{color:var(--muted);font-size:16.5px;line-height:1.75;max-width:520px;margin:18px 0 28px;}
.btns{display:flex;gap:14px;flex-wrap:wrap;margin-bottom:26px;}
.socials{display:flex;gap:12px;}
.soc{width:42px;height:42px;border-radius:50%;border:1.5px solid var(--line);display:flex;align-items:center;justify-content:center;
font-weight:700;font-size:13px;color:var(--ink) !important;text-decoration:none !important;transition:all .2s;}
.soc:hover{background:var(--red);color:#fff !important;border-color:var(--red);transform:translateY(-3px);}
.fade{animation:fadeUp .9s ease both;}
@keyframes fadeUp{from{opacity:0;transform:translateY(24px);}to{opacity:1;transform:none;}}

.visual{position:relative;height:470px;animation:fadeUp 1.1s ease both;}
.blob{position:absolute;right:6%;top:4%;width:78%;height:88%;background:linear-gradient(145deg,#e11d2e,#9f1239);
border-radius:38% 62% 55% 45% / 45% 40% 60% 55%;animation:morph 9s ease-in-out infinite;}
@keyframes morph{0%,100%{border-radius:38% 62% 55% 45% / 45% 40% 60% 55%;}50%{border-radius:58% 42% 40% 60% / 55% 55% 45% 45%;}}
.code-card{position:absolute;left:4%;top:24%;width:80%;background:#0b0f19;border-radius:18px;padding:18px 22px 22px;
box-shadow:0 28px 60px rgba(11,15,25,.35);animation:float 6s ease-in-out infinite;}
.dots{display:flex;gap:7px;margin-bottom:14px;}
.dots i{width:11px;height:11px;border-radius:50%;background:#ef4444;display:block;}
.dots i:nth-child(2){background:#f59e0b;}.dots i:nth-child(3){background:#22c55e;}
.ln{font-family:'JetBrains Mono',ui-monospace,Consolas,monospace !important;font-size:13.5px;color:#e2e8f0;line-height:1.95;white-space:nowrap;}
.ln *{font-family:inherit !important;}
.ind{padding-left:22px;}
.k{color:#f472b6;}.f{color:#60a5fa;}.v{color:#fbbf24;}.s{color:#4ade80;}
.chipf{position:absolute;background:#fff;border-radius:14px;padding:11px 16px;font-size:13px;font-weight:700;
box-shadow:0 14px 34px rgba(15,23,42,.18);border:1px solid var(--line);color:var(--ink);}
.chipf b{color:var(--red);font-size:16px;margin-left:6px;}
.f1{right:0;top:8%;animation:float 5s ease-in-out infinite;}
.f2{left:0;bottom:12%;animation:float 6.5s ease-in-out infinite .6s;}
.f3{right:4%;bottom:2%;animation:float 5.5s ease-in-out infinite 1.1s;}
@keyframes float{0%,100%{transform:translateY(0);}50%{transform:translateY(-13px);}}

/* ---------- sections ---------- */
.sec-eyebrow{color:var(--red);font-weight:800;font-size:12.5px;letter-spacing:2.5px;margin:64px 0 8px;}
.sec-title{font-size:36px;font-weight:800;letter-spacing:-.8px;margin:0 0 10px;color:var(--ink);line-height:1.15;}
.sec-sub{color:var(--muted);font-size:15.5px;max-width:560px;line-height:1.7;margin-bottom:26px;}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;}
.skill{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;transition:all .28s;}
.skill:hover{transform:translateY(-8px);box-shadow:0 20px 44px rgba(225,29,46,.13);border-color:rgba(225,29,46,.45);}
.skill-ic{width:50px;height:50px;border-radius:14px;background:var(--red-soft);display:flex;align-items:center;justify-content:center;font-size:25px;margin-bottom:14px;}
.skill h4{margin:0 0 12px;font-size:16.5px;font-weight:800;color:var(--ink);}
.chip{display:inline-block;background:var(--soft);border:1px solid var(--line);color:#334155;border-radius:999px;
padding:4px 11px;font-size:12px;font-weight:600;margin:0 5px 6px 0;transition:all .2s;}
.skill:hover .chip{background:#fff;border-color:rgba(225,29,46,.3);}
.chip:hover{background:var(--red);color:#fff;border-color:var(--red);}

.about{display:grid;grid-template-columns:.85fr 1.15fr;gap:48px;align-items:center;margin-top:8px;}
.mono-wrap{position:relative;height:380px;}
.mono-bg{position:absolute;inset:0;border-radius:44px;background:linear-gradient(145deg,#fff1f2,#ffe4e6);}
.mono{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:200px;height:200px;border-radius:50px;
background:linear-gradient(135deg,#e11d2e,#9f1239);color:#fff;font-size:76px;font-weight:800;display:flex;align-items:center;
justify-content:center;box-shadow:0 26px 54px rgba(225,29,46,.38);animation:float 6s ease-in-out infinite;}
.tag{position:absolute;background:#fff;border-radius:14px;padding:10px 15px;font-size:13px;font-weight:700;box-shadow:0 12px 28px rgba(15,23,42,.14);}
.t1{left:-14px;top:14%;animation:float 5s ease-in-out infinite;}
.t2{right:-12px;top:46%;animation:float 6s ease-in-out infinite .5s;}
.t3{left:8%;bottom:8%;animation:float 5.5s ease-in-out infinite 1s;}
.about p{color:var(--muted);font-size:16px;line-height:1.85;}
.stats{display:flex;gap:34px;margin:24px 0 28px;flex-wrap:wrap;}
.stat b{display:block;font-size:34px;font-weight:800;color:var(--ink);line-height:1.1;}
.stat span{font-size:12.5px;color:var(--muted);font-weight:600;}
.timeline{border-left:2px solid var(--line);margin:14px 0 6px 8px;padding-left:24px;}
.tl-item{position:relative;margin-bottom:24px;padding:14px 18px;border-radius:14px;transition:background .2s;}
.tl-item:hover{background:var(--soft);}
.tl-item:before{content:"";position:absolute;left:-33px;top:20px;width:12px;height:12px;border-radius:50%;background:var(--red);box-shadow:0 0 0 4px var(--red-soft);}
.tl-date{color:var(--red);font-weight:800;font-size:12.5px;letter-spacing:.5px;margin-bottom:3px;}
.tl-title{font-weight:800;font-size:16.5px;color:var(--ink);margin-bottom:5px;}
.tl-desc{color:var(--muted);font-size:14.5px;line-height:1.7;}

/* ---------- projects ---------- */
[class*="st-key-card_"]{background:#fff;border:1px solid var(--line);border-radius:22px;padding:14px 14px 16px;transition:transform .28s,box-shadow .28s,border-color .28s;height:100%;}
[class*="st-key-card_"]:hover{transform:translateY(-8px);box-shadow:0 22px 48px rgba(225,29,46,.15);border-color:rgba(225,29,46,.45);}
[class*="st-key-card_"] img{border-radius:14px;}
.cat{display:inline-block;background:var(--red-soft);color:var(--red);font-weight:800;font-size:11px;letter-spacing:1px;border-radius:999px;padding:4px 11px;margin:6px 0 8px;text-transform:uppercase;}
.p-title{font-size:19px;font-weight:800;line-height:1.25;margin-bottom:6px;color:var(--ink);}
.p-short{color:var(--muted);font-size:14px;line-height:1.65;margin-bottom:10px;}
.pill{display:inline-block;background:#0b0f19;color:#fff;border-radius:10px;padding:5px 11px;font-size:12px;font-weight:600;margin:0 6px 8px 0;}
.pill b{color:#fda4af;margin-left:5px;}
.stButton button,.stLinkButton a{border-radius:999px !important;font-weight:700 !important;transition:all .2s !important;}
.stButton button:hover,.stLinkButton a:hover{border-color:var(--red) !important;color:var(--red) !important;transform:translateY(-2px);}

/* ---------- CTA + footer ---------- */
.cta{margin-top:70px;border-radius:28px;background:linear-gradient(120deg,#0b0f19 55%,#3b0a14);padding:48px 52px;display:flex;
align-items:center;justify-content:space-between;gap:26px;flex-wrap:wrap;position:relative;overflow:hidden;}
.cta:before{content:"";position:absolute;right:-60px;top:-80px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle,rgba(225,29,46,.55),transparent 70%);}
.cta *{position:relative;}
.cta .eyebrow{margin-bottom:8px;}
.cta h3{color:#fff;font-size:32px;font-weight:800;margin:0 0 8px;letter-spacing:-.5px;}
.cta p{color:#cbd5e1;margin:0;font-size:15.5px;max-width:480px;line-height:1.7;}
.foot{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-top:44px;padding-top:22px;border-top:1px solid var(--line);color:var(--muted);font-size:13px;}
.foot a{color:var(--muted);text-decoration:none;font-weight:600;margin-left:18px;}
.foot a:hover{color:var(--red);}

/* ---------- override Streamlit's default blue underlined links ---------- */
[data-testid="stMarkdownContainer"] a.logo,[data-testid="stMarkdownContainer"] .nav-links a{color:var(--ink) !important;text-decoration:none !important;}
[data-testid="stMarkdownContainer"] a.logo *{text-decoration:none !important;}
[data-testid="stMarkdownContainer"] a.logo small{color:var(--muted) !important;}
[data-testid="stMarkdownContainer"] .nav-links a:hover{color:var(--red) !important;}
[data-testid="stMarkdownContainer"] .foot a{color:var(--muted) !important;text-decoration:none !important;}
[data-testid="stMarkdownContainer"] .foot a:hover{color:var(--red) !important;}
[data-testid="stMarkdownContainer"] a.btn,[data-testid="stMarkdownContainer"] a.soc{text-decoration:none !important;}
@media (max-width:900px){
.nav-links{display:none;}
.hero,.about{grid-template-columns:1fr;}
.name{font-size:44px;}
.visual{height:400px;}
.grid4{grid-template-columns:repeat(2,1fr);}
.mono-wrap{height:300px;}
.cta{padding:34px 26px;}
}
@media (max-width:560px){.grid4{grid-template-columns:1fr;}.sec-title{font-size:29px;}}
</style>
"""


def render(markup: str):
    """Render HTML. Leading spaces and blank lines are removed so markdown does not treat the HTML as a code block."""
    clean = "\n".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(clean, unsafe_allow_html=True)


def chips(items):
    return "".join(f'<span class="chip">{escape(i)}</span>' for i in items)


def section_head(anchor, eyebrow, title, sub=""):
    render(f"""
    <div id="{anchor}" class="anchor"></div>
    <div class="pf"><div class="sec-eyebrow">{eyebrow}</div>
    <h2 class="sec-title">{title}</h2>
    {f'<div class="sec-sub">{sub}</div>' if sub else ''}</div>
    """)


def timeline(items):
    parts = ['<div class="pf timeline">']
    for period, title, desc in items:
        body = f'<div class="tl-desc">{escape(desc)}</div>' if desc else ""
        parts.append(f'<div class="tl-item"><div class="tl-date">{escape(period)}</div>'
                     f'<div class="tl-title">{escape(title)}</div>{body}</div>')
    parts.append("</div>")
    render("".join(parts))


@st.dialog("Project Details", width="large")
def show_detail(p):
    st.markdown(f"### {p['icon']} {p['title']}")
    img = ASSETS / p["image"]
    if img.exists():
        st.image(str(img), width="stretch")
    render(f'<div class="pf"><span class="cat">{p["category"]}</span><div style="margin-top:4px">{chips(p["tech"])}</div></div>')
    for d in p["details"]:
        st.markdown(f"- {d}")
    if p["metrics"]:
        cols = st.columns(len(p["metrics"]))
        for col, (label, value) in zip(cols, p["metrics"]):
            col.metric(label, value)
    st.link_button("🔗 Open on GitHub", p["url"])


# =====================================================================
# RENDER
# =====================================================================
render(CSS)

# ---------- navbar ----------
render(f"""
<div class="pf nav">
<a class="logo" href="#home" target="_self"><span class="logo-mark">{INITIALS}</span>
<span>{FIRST_NAME}<small>{ROLE}</small></span></a>
<div class="nav-links">
<a href="#home" target="_self">Home</a><a href="#about" target="_self">About</a>
<a href="#skills" target="_self">Skills</a><a href="#projects" target="_self">Projects</a>
<a href="#contact" target="_self">Contact</a>
</div>
<a class="btn btn-red btn-sm" href="{GITHUB}" target="_blank">GitHub ↗</a>
</div>
""")

# ---------- hero ----------
social = f'<a class="soc" href="{GITHUB}" target="_blank" title="GitHub">GH</a>'
social += f'<a class="soc" href="mailto:{EMAIL}" title="Email">@</a>'
if LINKEDIN:
    social += f'<a class="soc" href="{LINKEDIN}" target="_blank" title="LinkedIn">in</a>'

render(f"""
<div id="home" class="anchor"></div>
<div class="pf hero">
<div class="fade">
<div class="eyebrow">HELLO, I'M</div>
<h1 class="name">{FIRST_NAME}<br><span class="red">{LAST_NAME}</span></h1>
<div class="role">{ROLE}</div>
<div class="role" style="color:var(--red);font-size:17px"><span class="type">{TAGLINE}</span></div>
<p class="lead">{INTRO}</p>
<div class="btns">
<a class="btn btn-red" href="#projects" target="_self">View My Work →</a>
<a class="btn btn-line" href="mailto:{EMAIL}?subject=Hello%20{FIRST_NAME}">Contact Me ✉</a>
</div>
<div class="socials">{social}</div>
</div>
<div class="visual">
<div class="blob"></div>
<div class="code-card">
<div class="dots"><i></i><i></i><i></i></div>
<div class="ln"><span class="k">class</span> <span class="f">Portfolio</span>:</div>
<div class="ln ind"><span class="v">name</span> = <span class="s">"{FIRST_NAME}"</span></div>
<div class="ln ind"><span class="v">focus</span> = [<span class="s">"CV"</span>, <span class="s">"RAG"</span>, <span class="s">"GenAI"</span>]</div>
<div class="ln ind"><span class="v">bootcamp</span> = <span class="s">"Dibimbing.id"</span></div>
<div class="ln ind"><span class="v">city</span> = <span class="s">"Samarinda"</span></div>
</div>
<div class="chipf f1">mAP@0.5<b>0.904</b></div>
<div class="chipf f2">Hit@3<b>1.0</b></div>
<div class="chipf f3">YOLOv8 · ChromaDB · SD 1.5</div>
</div>
</div>
""")

# ---------- skills ----------
section_head("skills", "SKILLS", "Tools & Techniques I Work With",
             "The tools and techniques I use to work with data and build models.")
cards = "".join(
    f'<div class="skill"><div class="skill-ic">{icon}</div><h4>{escape(title)}</h4>{chips(items)}</div>'
    for icon, title, items in SKILLS
)
render(f'<div class="pf grid4">{cards}</div>')

# ---------- about ----------
section_head("about", "ABOUT ME", "From Data to Decisions")
stats = "".join(f'<div class="stat"><b>{n}</b><span>{escape(label)}</span></div>' for n, label in STATS)
render(f"""
<div class="pf about">
<div class="mono-wrap">
<div class="mono-bg"></div>
<div class="mono">{INITIALS}</div>
<div class="tag t1">📍 {LOCATION}</div>
<div class="tag t2">🎓 B.Sc. Information Systems</div>
<div class="tag t3">📚 Dibimbing.id Bootcamp</div>
</div>
<div>
<p>{BIO}</p>
<div class="stats">{stats}</div>
<a class="btn btn-red" href="mailto:{EMAIL}">Let's Talk →</a>
</div>
</div>
""")

st.write("")
tab_exp, tab_edu = st.tabs(["💼 Work Experience", "🎓 Education & Training"])
with tab_exp:
    timeline(EXPERIENCE)
with tab_edu:
    timeline(EDUCATION)

# ---------- projects ----------
section_head("projects", "PORTFOLIO", "Featured Projects",
             "Filter by category, then open the details or the full code on GitHub.")
categories = ["All"] + sorted({p["category"] for p in PROJECTS})
choice = st.segmented_control("Category", categories, default="All", label_visibility="collapsed")
choice = choice or "All"
shown = [(i, p) for i, p in enumerate(PROJECTS) if choice in ("All", p["category"])]

st.write("")
cols = st.columns(3, gap="medium")
for slot, (idx, p) in enumerate(shown):
    with cols[slot % 3]:
        with st.container(key=f"card_{idx}"):
            img = ASSETS / p["image"]
            if img.exists():
                st.image(str(img), width="stretch")
            pills = "".join(f'<span class="pill">{escape(l)}<b>{escape(v)}</b></span>' for l, v in p["metrics"])
            render(f"""
            <div class="pf"><span class="cat">{p['category']}</span>
            <div class="p-title">{p['icon']} {escape(p['title'])}</div>
            <div class="p-short">{escape(p['short'])}</div>
            <div>{chips(p['tech'])}</div>
            <div style="margin-top:6px">{pills}</div></div>
            """)
            b1, b2 = st.columns(2)
            if b1.button("View Details", key=f"detail_{idx}", width="stretch"):
                show_detail(p)
            b2.link_button("GitHub ↗", p["url"], width="stretch")

# ---------- contact ----------
render(f"""
<div id="contact" class="anchor"></div>
<div class="pf cta">
<div>
<div class="eyebrow" style="color:#fda4af">CONTACT</div>
<h3>Interested in Working Together?</h3>
<p>I'm open to conversations about data, machine learning, and career opportunities as a Data Scientist.</p>
</div>
<div style="display:flex;gap:12px;flex-wrap:wrap">
<a class="btn btn-red" href="mailto:{EMAIL}?subject=Hello%20{FIRST_NAME}">Send Email ✉</a>
<a class="btn btn-line" href="{GITHUB}" target="_blank">GitHub ↗</a>
</div>
</div>
<div class="pf foot">
<div>© 2026 {NAME}. Built with Streamlit.</div>
<div><a href="#home" target="_self">Home</a><a href="#about" target="_self">About</a>
<a href="#skills" target="_self">Skills</a><a href="#projects" target="_self">Projects</a></div>
</div>
""")
