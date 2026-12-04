"""AgriHub design system: animated tractor scene, glass cards, polished typography.

Every page calls apply_theme(); page 1 (own theme switcher) calls add_scene(dark=...).
The scene is pure CSS + inline SVG data-URIs, so it needs no downloads and no JavaScript.
"""
import base64
import os
import urllib.parse
import streamlit as st


def _uri(svg: str) -> str:
    return "url(\"data:image/svg+xml;utf8," + urllib.parse.quote(svg.strip()) + "\")"


# ---------- Artwork (SVG) ----------
TRACTOR_BODY = _uri("""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 220 140'>
  <rect x='150' y='22' width='7' height='40' rx='3' fill='#37474f'/>
  <rect x='147' y='18' width='13' height='7' rx='3' fill='#263238'/>
  <rect x='100' y='64' width='112' height='38' rx='10' fill='#2e7d32'/>
  <rect x='100' y='64' width='112' height='9' rx='4' fill='#43a047'/>
  <rect x='196' y='72' width='18' height='22' rx='4' fill='#f9a825'/>
  <g stroke='#1b5e20' stroke-width='2'><line x1='166' y1='76' x2='190' y2='76'/><line x1='166' y1='84' x2='190' y2='84'/><line x1='166' y1='92' x2='190' y2='92'/></g>
  <path d='M30 100 L30 40 Q30 30 40 30 L98 30 Q108 30 108 40 L108 100 Z' fill='#1b5e20'/>
  <rect x='20' y='24' width='98' height='9' rx='4' fill='#f9a825'/>
  <path d='M42 40 L96 40 L96 70 L42 70 Z' fill='#cfe9f7'/>
  <path d='M42 40 L66 40 L52 70 L42 70 Z' fill='#ffffff' opacity='.45'/>
  <rect x='60' y='96' width='60' height='12' rx='5' fill='#2e7d32'/>
  <circle cx='214' cy='82' r='5' fill='#fff59d'/>
</svg>""")

WHEEL = _uri("""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>
  <circle cx='50' cy='50' r='48' fill='#1c1c1c'/>
  <circle cx='50' cy='50' r='44' fill='none' stroke='#3b3b3b' stroke-width='8' stroke-dasharray='7 6'/>
  <circle cx='50' cy='50' r='30' fill='#f9a825'/>
  <circle cx='50' cy='50' r='24' fill='#fbc02d'/>
  <g stroke='#b77900' stroke-width='5' stroke-linecap='round'>
    <line x1='50' y1='26' x2='50' y2='74'/><line x1='26' y1='50' x2='74' y2='50'/>
    <line x1='33' y1='33' x2='67' y2='67'/><line x1='67' y1='33' x2='33' y2='67'/></g>
  <circle cx='50' cy='50' r='8' fill='#5d4037'/>
</svg>""")

def _hills(color: str) -> str:
    return _uri(f"""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 200' preserveAspectRatio='none'>
  <path d='M0 200 L0 110 Q150 40 320 100 T640 90 T960 70 T1200 105 L1200 200 Z' fill='{color}'/>
</svg>""")

CLOUD = _uri("""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 70'>
  <g fill='#ffffff'><ellipse cx='60' cy='45' rx='45' ry='20'/><ellipse cx='105' cy='35' rx='42' ry='26'/>
  <ellipse cx='150' cy='46' rx='42' ry='19'/></g>
</svg>""")


def _scene_css(dark: bool) -> str:
    if dark:
        sky, sun, hill1, hill2, field = ("linear-gradient(180deg,#0b1d16 0%,#14342a 55%,#21503a 100%)", "#e8eef5",
                                         "#1c4a36", "#173d2d", "repeating-linear-gradient(100deg,#123325 0 14px,#17402f 14px 28px)")
        cloud_op = ".10"
    else:
        sky, sun, hill1, hill2, field = ("linear-gradient(180deg,#bfe6f7 0%,#e6f6ee 52%,#d7efc9 100%)", "#ffd54f",
                                         "#a5d6a7", "#81c784", "repeating-linear-gradient(100deg,#8bc34a 0 14px,#7cb342 14px 28px)")
        cloud_op = ".95"
    far_uri, near_uri = _hills(hill1), _hills(hill2)
    return f"""
.agri-bg {{position: fixed; inset: 0; z-index: -1; overflow: hidden; pointer-events: none; background: {sky};}}
.agri-bg .sun {{position: absolute; top: 9vh; right: 12vw; width: 90px; height: 90px; border-radius: 50%;
    background: {sun}; box-shadow: 0 0 0 18px {sun}33, 0 0 80px 30px {sun}55;}}
.agri-bg .cloud {{position: absolute; width: 220px; height: 77px; background: {CLOUD} center/contain no-repeat;
    opacity: {cloud_op}; animation: drift linear infinite;}}
.agri-bg .c1 {{top: 8vh;  animation-duration: 95s;  left: -240px;}}
.agri-bg .c2 {{top: 20vh; animation-duration: 140s; left: -240px; animation-delay: -60s; transform: scale(.7);}}
.agri-bg .c3 {{top: 4vh;  animation-duration: 120s; left: -240px; animation-delay: -30s; transform: scale(1.2);}}
.agri-bg .hills {{position: absolute; left: 0; width: 100%; background-size: 100% 100%; background-repeat: no-repeat;}}
.agri-bg .h1 {{bottom: 17vh; height: 26vh; background-image: {far_uri};}}
.agri-bg .h2 {{bottom: 12vh; height: 22vh; background-image: {near_uri};}}
.agri-bg .field {{position: absolute; left: 0; bottom: 0; width: 100%; height: 17vh; background: {field};
    animation: rows 4s linear infinite; box-shadow: inset 0 14px 22px -10px rgba(0,0,0,.28);}}
.agri-bg .road {{position: absolute; left: 0; bottom: 0; width: 100%; height: 5vh; background: #6d4c41;
    border-top: 4px solid #8d6e63;}}
.tr-move {{position: absolute; bottom: 2.5vh; left: 0; width: 220px; height: 140px; animation: drive 26s linear infinite;}}
.tr-bob {{position: relative; width: 220px; height: 140px; animation: bob .45s ease-in-out infinite alternate;
    filter: drop-shadow(0 8px 6px rgba(0,0,0,.35));}}
.tr-body {{position: absolute; inset: 0; background: {TRACTOR_BODY} center/contain no-repeat;}}
.tr-wheel {{position: absolute; background: {WHEEL} center/contain no-repeat; animation: spin 1.4s linear infinite;}}
.tr-rear {{left: 32px; top: 52px; width: 84px; height: 84px;}}
.tr-front {{left: 162px; top: 92px; width: 46px; height: 46px; animation-duration: .8s;}}
.tr-dust {{position: absolute; left: -26px; bottom: 6px; width: 34px; height: 34px; border-radius: 50%;
    background: rgba(188,158,130,.55); filter: blur(5px); animation: puff 1.1s ease-out infinite;}}
.tr-dust.d2 {{animation-delay: -.55s;}}
@keyframes drift {{from {{translate: 0 0;}} to {{translate: calc(100vw + 480px) 0;}}}}
@keyframes drive {{from {{transform: translateX(-280px);}} to {{transform: translateX(calc(100vw + 60px));}}}}
@keyframes bob {{from {{transform: translateY(0);}} to {{transform: translateY(-3px);}}}}
@keyframes spin {{to {{transform: rotate(360deg);}}}}
@keyframes rows {{from {{background-position: 0 0;}} to {{background-position: 28px 0;}}}}
@keyframes puff {{0% {{opacity: .7; transform: translate(0,0) scale(.5);}} 100% {{opacity: 0; transform: translate(-40px,-22px) scale(1.6);}}}}
@media (max-width: 700px) {{.tr-move, .tr-bob {{zoom: .7;}} .agri-bg .sun {{width: 60px; height: 60px;}}}}
@media (prefers-reduced-motion: reduce) {{.agri-bg *, .tr-move, .tr-bob, .tr-wheel {{animation: none !important;}}
    .tr-move {{transform: translateX(12vw);}}}}
"""


SCENE_HTML = ("<div class='agri-bg'><div class='sun'></div>"
              "<div class='cloud c1'></div><div class='cloud c2'></div><div class='cloud c3'></div>"
              "<div class='hills h1'></div><div class='hills h2'></div><div class='field'></div><div class='road'></div>"
              "<div class='tr-move'><div class='tr-bob'><div class='tr-dust'></div><div class='tr-dust d2'></div>"
              "<div class='tr-body'></div><div class='tr-wheel tr-rear'></div><div class='tr-wheel tr-front'></div>"
              "</div></div></div>")


def _base_css(dark: bool) -> str:
    txt, sub, head = ("#e8f0e6", "#a9c7b0", "#9ad9a2") if dark else ("#12301a", "#3f6b48", "#1b5e20")
    panel = "rgba(14,28,20,.80)" if dark else "rgba(255,255,255,.80)"
    card = "rgba(24,44,32,.92)" if dark else "rgba(255,255,255,.94)"
    line = "#2c4636" if dark else "#cfe6c6"
    inp = "#1b2b20" if dark else "#ffffff"
    side = "rgba(11,20,14,.94)" if dark else "rgba(232,245,226,.95)"
    return f"""
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600&display=swap');
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{background: transparent !important;}}
header[data-testid="stHeader"] {{background: transparent !important;}}
section[data-testid="stSidebar"] > div {{background: {side} !important; backdrop-filter: blur(10px);}}
html, body, .stApp {{font-family: 'Inter', system-ui, sans-serif;}}
.block-container {{max-width: 1100px; margin-top: .6rem; padding: 1.4rem 2rem 4rem; border-radius: 24px;
    background: {panel}; border: 1px solid {line}; box-shadow: 0 18px 50px rgba(10,40,20,.18);
    backdrop-filter: blur(3px);}}
@media (max-width: 700px) {{.block-container {{padding: 1rem 1rem 3rem; border-radius: 16px;}}}}

/* Text colours set explicitly so they stay readable in light or dark mode */
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp p, .stApp li, .stApp label,
.stApp summary, .stApp [data-testid="stMarkdownContainer"], .stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"], .stApp button[data-baseweb="tab"] p {{color: {txt} !important;}}
.stApp h2, .stApp h3 {{color: {head} !important; font-family: 'Fraunces', Georgia, serif; letter-spacing: -.01em;}}
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] p {{color: {sub} !important;}}
.stApp button[data-baseweb="tab"][aria-selected="true"] p {{color: {head} !important; font-weight: 700;}}

/* Inputs */
.stApp input, .stApp textarea {{color: {txt} !important; -webkit-text-fill-color: {txt} !important; background: {inp} !important;}}
.stApp div[data-baseweb="select"] > div {{background: {inp} !important; border-radius: 10px;}}
.stApp div[data-baseweb="select"] * {{color: {txt} !important;}}

/* Cards */
[data-testid="stMetric"] {{background: {card}; border: 1px solid {line}; border-radius: 16px; padding: 14px 16px;
    box-shadow: 0 4px 14px rgba(27,94,32,.12); transition: transform .2s, box-shadow .2s;}}
[data-testid="stMetric"]:hover {{transform: translateY(-2px); box-shadow: 0 10px 22px rgba(27,94,32,.18);}}
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"] [data-testid="stPageLink"]) {{
    background: {card}; border: 1px solid {line}; border-radius: 16px; transition: transform .2s, box-shadow .2s;}}
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"] [data-testid="stPageLink"]):hover {{
    transform: translateY(-3px); box-shadow: 0 12px 26px rgba(27,94,32,.2); border-color: #66bb6a;}}
[data-testid="stImage"] img {{border-radius: 16px;}}
.stApp .stButton > button, .stApp .stDownloadButton > button {{border-radius: 999px; font-weight: 600;
    background: linear-gradient(135deg,#2e7d32,#43a047); color: #fff !important; border: 0;
    box-shadow: 0 4px 12px rgba(46,125,50,.35);}}
.stApp .stButton > button:hover {{filter: brightness(1.08);}}

/* Hero */
.hero {{position: relative; overflow: hidden; border-radius: 20px; padding: 28px 30px; margin: 4px 0 20px;
    background: linear-gradient(120deg,#0f4d1f,#1b7a34 55%,#5fae4a); box-shadow: 0 10px 30px rgba(27,94,32,.35);}}
.hero::after {{content: ""; position: absolute; right: -40px; top: -60px; width: 240px; height: 240px; border-radius: 50%;
    background: radial-gradient(circle,#ffd54f 0%,rgba(255,213,79,.0) 70%); opacity: .55;}}
.stApp .hero h1 {{margin: 0; font-family: 'Fraunces', Georgia, serif; font-weight: 800; font-size: 2.1rem;
    letter-spacing: -.02em; color: #fff !important; position: relative; z-index: 1;}}
.stApp .hero p {{margin: 8px 0 0; max-width: 640px; font-size: 1.05rem; color: #eaf7e4 !important; position: relative; z-index: 1;}}
.stApp .hero .chips {{margin-top: 14px; position: relative; z-index: 1;}}
.chip {{display: inline-block; margin: 0 8px 6px 0; padding: 4px 12px; border-radius: 999px; font-size: .8rem;
    font-weight: 600; background: rgba(255,255,255,.18); color: #fff; border: 1px solid rgba(255,255,255,.35);}}
"""


def _b64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


@st.cache_data(show_spinner=False)
def _realistic_scene():
    """Use real media if present: assets/tractor_bg.mp4 (or .webm) = full-screen video background;
    assets/tractor.png = transparent side-view photo that drives across the field."""
    for ext, mime in (("mp4", "video/mp4"), ("webm", "video/webm")):
        p = f"assets/tractor_bg.{ext}"
        if os.path.exists(p):
            css = (".agri-bg video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}"
                   ".agri-bg::after{content:'';position:absolute;inset:0;background:rgba(255,255,255,.18);}")
            html = (f"<div class='agri-bg'><video autoplay muted loop playsinline>"
                    f"<source src='data:{mime};base64,{_b64(p)}' type='{mime}'></video></div>")
            return css, html
    if os.path.exists("assets/tractor.png"):
        css = (".tr-photo{position:absolute;inset:0;background:url(data:image/png;base64,"
               + _b64("assets/tractor.png") + ") center/contain no-repeat;}"
               ".tr-move{width:340px;height:220px;bottom:1vh;}.tr-bob{width:340px;height:220px;}"
               ".tr-body,.tr-wheel{display:none;}")
        return css, SCENE_HTML.replace("<div class='tr-body'>", "<div class='tr-photo'></div><div class='tr-body'>")
    return "", SCENE_HTML


def add_scene(dark: bool = False):
    """Inject the animated tractor background and base styling (use directly on pages with own hero)."""
    extra_css, html = _realistic_scene()
    st.markdown(f"<style>{_base_css(dark)}{_scene_css(dark)}{extra_css}</style>{html}", unsafe_allow_html=True)


def apply_theme(title: str, subtitle: str, icon: str = "🌾", chips=None):
    st.set_page_config(page_title=f"{title} | AgriHub", page_icon=icon, layout="wide")
    add_scene(False)
    chip_html = "".join(f"<span class='chip'>{c}</span>" for c in (chips or []))
    chips_block = f"<div class='chips'>{chip_html}</div>" if chip_html else ""
    st.markdown(f"<div class='hero'><h1>{icon} {title}</h1><p>{subtitle}</p>{chips_block}</div>",
                unsafe_allow_html=True)
