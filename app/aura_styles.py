"""AURA design system: presentation-only CSS and original SVG artwork.

No external JavaScript, no image dependencies, and no fabricated data visuals.
"""

import streamlit as st


ORBIT_SVG = """<svg viewBox="0 0 430 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Abstract orbit illustration representing interconnected dimensions of well-being">
  <defs>
    <radialGradient id="aura-glow-peach"><stop offset="0%" stop-color="#F0A8BD" stop-opacity=".86"/><stop offset="100%" stop-color="#F0A8BD" stop-opacity="0"/></radialGradient>
    <radialGradient id="aura-glow-violet"><stop offset="0%" stop-color="#8E79E1" stop-opacity=".83"/><stop offset="100%" stop-color="#8E79E1" stop-opacity="0"/></radialGradient>
    <radialGradient id="aura-glow-lilac"><stop offset="0%" stop-color="#B98BDD" stop-opacity=".75"/><stop offset="100%" stop-color="#B98BDD" stop-opacity="0"/></radialGradient>
    <filter id="aura-blur"><feGaussianBlur stdDeviation="16"/></filter>
  </defs>
  <g filter="url(#aura-blur)">
    <ellipse cx="155" cy="165" rx="125" ry="125" fill="url(#aura-glow-peach)"/>
    <ellipse cx="280" cy="204" rx="127" ry="137" fill="url(#aura-glow-violet)"/>
    <ellipse cx="233" cy="125" rx="80" ry="105" fill="url(#aura-glow-lilac)"/>
  </g>
  <circle cx="216" cy="178" r="101" stroke="#EEDAF6" stroke-width="1" stroke-opacity=".32" fill="none"/>
  <circle cx="216" cy="178" r="70" stroke="#EEDAF6" stroke-width="1" stroke-opacity=".42" fill="none"/>
  <circle cx="216" cy="178" r="130" stroke="#EEDAF6" stroke-width=".9" stroke-opacity=".22" fill="none"/>
  <ellipse cx="216" cy="178" rx="153" ry="63" transform="rotate(-30 216 178)" stroke="#FFD3C3" stroke-opacity=".85" stroke-width="1.8" fill="none"/>
  <ellipse cx="216" cy="178" rx="151" ry="61" transform="rotate(40 216 178)" stroke="#D8C3FF" stroke-opacity=".90" stroke-width="1.6" fill="none"/>
  <ellipse cx="216" cy="178" rx="110" ry="111" transform="rotate(-18 216 178)" stroke="#DCC3F5" stroke-opacity=".23" fill="none"/>
  <circle cx="216" cy="178" r="16" fill="#F3D3DF" opacity=".8"/>
  <circle cx="216" cy="178" r="6" fill="#FFF8F2"/>
  <circle cx="100" cy="246" r="6" fill="#F6B4A8"/>
  <circle cx="325" cy="93" r="5" fill="#E8C9FF"/>
  <circle cx="338" cy="284" r="3" fill="#D6A9ED"/>
  <path d="M72 78h13m-6.5-6.5v13M352 245h11m-5.5-5.5v11" stroke="#F6C9DA" stroke-opacity=".56" stroke-width="1.4" stroke-linecap="round"/>
</svg>"""

BRAND_SVG = """<svg viewBox="0 0 36 36" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
 <circle cx="18" cy="18" r="13" stroke="#DBB6ED" stroke-width="1.7" fill="none"/>
 <ellipse cx="18" cy="18" rx="6" ry="14" transform="rotate(39 18 18)" stroke="#F1AE9E" stroke-width="1.7" fill="none"/>
 <circle cx="18" cy="18" r="3.5" fill="#E7C9ED"/>
</svg>"""


def apply_theme() -> None:
    st.markdown(
        r"""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#17111f;--surface:#231b30;--card:#2b2138;--stroke:#47344f;--cream:#fbf4ff;--lav:#d9b8ed;--muted:#baaac6;--peach:#f3b6a5;--orchid:#b79bfa;--sage:#a7d0bc}
html,body,.stApp{font-family:'DM Sans',sans-serif}
.stApp{background:radial-gradient(ellipse 46% 34% at 87% -7%,rgba(109,73,137,.22),transparent 90%),var(--bg);color:var(--cream)}
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#21172b 0%,#191321 65%,#17111f 100%);border-right:1px solid #392a45}
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding-top:2.0rem}
.block-container{max-width:1290px;padding-top:2.25rem;padding-bottom:3rem}
h1,h2,h3,h4,h5{font-family:'Manrope',sans-serif;letter-spacing:-.035em;font-weight:700;color:#f9f2fb}
h2{padding-bottom:.12rem}
[data-testid="stMarkdownContainer"] p{line-height:1.65}
[data-testid="stSidebar"] hr{border-color:#3b3045}
[data-testid="stHorizontalBlock"]{gap:1rem}
[data-testid="stMetric"]{border-radius:15px;border:1px solid #403047;background:#281f35;padding:16px 18px}
[data-testid="stMetricLabel"]{color:#c1afca!important}
[data-testid="stMetricValue"]{color:#fbf4ff!important}
[data-testid="stForm"]{background:linear-gradient(180deg,rgba(48,34,61,.86),rgba(34,26,45,.85));border:1px solid #53415b;border-radius:19px;padding:24px}
[data-testid="stVerticalBlockBorderWrapper"] > div{border-color:#43344d!important;border-radius:18px}
[data-testid="stExpander"]{background:#211a2c;border:1px solid #47354f;border-radius:13px}
[data-testid="stExpander"] details{border-color:#47354f}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"]{border:0;background:linear-gradient(112deg,#edb0ad,#d9a6d8);color:#2a1a32;font-weight:800;border-radius:12px;padding:.67rem 1.2rem;min-height:47px;box-shadow:0 5px 24px rgba(233,162,196,.11)}
.stButton>button[kind="primary"]:hover,.stFormSubmitButton>button[kind="primary"]:hover{background:linear-gradient(112deg,#ffd0b4,#edb9e9);color:#271a2e;transform:translateY(-1px)}
.stButton>button[kind="secondary"],.stDownloadButton button{background:#30243b;border:1px solid #5c4863;border-radius:11px;color:#f4e4f6}
.stButton>button[kind="secondary"]:hover,.stDownloadButton button:hover{border-color:#c7a1d5;color:#fff1ff;background:#3b2b47}
[data-baseweb="input"]>div,[data-baseweb="select"]>div{border-radius:10px!important}
[data-testid="stSidebar"] [role="radiogroup"] label{border-radius:10px;padding:.45rem .6rem;transition:background .15s ease}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#33273c}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#3a2a49;border:1px solid #684a77}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p{color:#f8eafe;font-weight:700}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) [data-testid="stMarkdownContainer"]{color:#fff}
[data-testid="stSidebar"] [role="radiogroup"] input{accent-color:#e8b5d7}
[data-testid="stDataFrame"],.stAltairChart{border-radius:14px;overflow:hidden}
a{color:#e9b8e0!important}
.aura-brand{display:flex;align-items:center;gap:10px;color:#fff4ff}
.aura-brand svg{height:38px;width:38px}
.aura-brand-word{font:800 26px 'Manrope',sans-serif;letter-spacing:-.09em;line-height:1}
.aura-brand-word span{color:#f5b5aa}
.aura-brand-caption{letter-spacing:.19em;font-size:10px;color:#ac97b8;font-weight:700;margin:8px 0 20px 48px}
.aura-navlabel{font-size:10px;font-weight:800;color:#9d8baa;letter-spacing:.17em;margin:1.1rem 0 .8rem}
.aura-status{padding:13px 15px;border:1px solid #42334c;background:#2b2137;border-radius:12px;margin:10px 0}
.aura-status-title{font-size:10px;letter-spacing:.15em;color:#ae98be;font-weight:800;margin-bottom:10px}
.aura-status-line{font-size:12px;color:#e7d5ed;line-height:1.7;display:flex;gap:9px;align-items:center}
.aura-status-line:before{content:'';display:inline-block;flex:0 0 7px;height:7px;border-radius:50%;background:#a7d0bc}
.aura-status-line.pending:before{background:#e9bb97}
.aura-footer-side{font-size:10px;color:#9d88a9;line-height:1.8;margin-top:24px}
.aura-hero{position:relative;overflow:hidden;min-height:285px;border-radius:24px;padding:42px 44px;border:1px solid #614569;background:radial-gradient(ellipse 45% 80% at 88% 39%,rgba(111,83,164,.28),transparent 95%),linear-gradient(116deg,#34243f 0%,#291e36 55%,#2d213e 100%);box-shadow:0 18px 65px rgba(7,4,12,.18)}
.aura-hero:before{content:'';position:absolute;right:-80px;top:-110px;width:390px;height:390px;border-radius:50%;background:radial-gradient(circle,rgba(217,149,205,.11),transparent 72%);pointer-events:none}
.aura-hero .aura-hero-copy{position:relative;z-index:2;max-width:57%}
.aura-eyebrow{font-size:10px;font-weight:800;letter-spacing:.20em;text-transform:uppercase;color:#f2b5b0;margin-bottom:20px}
.aura-hero h1{font:800 clamp(35px,3.45vw,57px)/1.11 'Manrope',sans-serif;letter-spacing:-.062em;color:#fff6ff;margin:0 0 20px}
.aura-hero h1 em{font-style:normal;background:linear-gradient(100deg,#f4bcbb,#e2b5ed,#b4a3f3);background-clip:text;-webkit-background-clip:text;color:transparent}
.aura-hero p{font-size:14px;line-height:1.8;color:#d2c3de;margin:0;max-width:480px}
.aura-hero-tag{display:inline-flex;align-items:center;gap:7px;margin-top:27px;border:1px solid #755e80;background:rgba(236,184,225,.08);color:#ecd0ec;border-radius:50px;padding:9px 14px;font-size:11px;font-weight:600}
.aura-hero-art{position:absolute;right:-3%;top:0;width:51%;height:100%;display:grid;place-items:center;pointer-events:none}
.aura-hero-art svg{width:100%;height:100%;max-height:390px}
.aura-section{margin:33px 0 15px}
.aura-kicker{font-size:10px;font-weight:800;letter-spacing:.19em;text-transform:uppercase;color:#d9a7d2;margin-bottom:9px}
.aura-section-title{font:750 clamp(20px,2vw,27px)/1.25 'Manrope',sans-serif;color:#fbf3ff;letter-spacing:-.04em;margin:0 0 7px}
.aura-section-desc{color:#b7a6c3;font-size:13px;line-height:1.65;max-width:770px}
.aura-stat{background:linear-gradient(155deg,#30243e,#241c30);border:1px solid #493652;padding:23px 23px;border-radius:17px;min-height:138px;position:relative;overflow:hidden}
.aura-stat:before{content:'';position:absolute;right:-42px;top:-49px;width:118px;height:118px;border-radius:50%;border:1px solid #ffffff13}
.aura-stat-accent{width:29px;height:3px;border-radius:10px;background:linear-gradient(90deg,#e6a5ca,#b2a1f1);margin-bottom:15px}
.aura-stat-label{color:#b4a3c3;font-size:11px;letter-spacing:.03em}
.aura-stat-value{font:800 31px 'Manrope',sans-serif;letter-spacing:-.055em;color:#fef6ff;margin:5px 0 2px}
.aura-stat-detail{font-size:11px;color:#c4a5d3}
.aura-panel{background:#251d30;border:1px solid #47354f;border-radius:17px;padding:19px 22px}
.aura-panel-title{font:700 14px 'Manrope',sans-serif;color:#fbf1ff;margin:0 0 3px}
.aura-panel-sub{font-size:12px;color:#b3a4c0;line-height:1.6}
.aura-feature{position:relative;border:1px solid #4d3959;border-radius:16px;background:linear-gradient(145deg,#372844,#2d233a);padding:21px 22px;min-height:172px;overflow:hidden}
.aura-feature:after{content:'';position:absolute;right:-25px;top:-26px;width:120px;height:120px;border:1px solid #b9a4d02b;border-radius:50%}
.aura-feature-index{font-size:10px;letter-spacing:.15em;color:#f0b8d8;font-weight:800}
.aura-feature-title{font:700 19px 'Manrope',sans-serif;color:#fff5ff;margin:14px 0 8px;letter-spacing:-.045em}
.aura-feature-copy{color:#bbacc8;font-size:12px;line-height:1.65;max-width:300px}
.aura-note{border:1px solid #61465d;border-left:3px solid #e2accb;background:linear-gradient(95deg,rgba(83,48,78,.38),rgba(48,36,64,.48));color:#e4d0e5;border-radius:12px;padding:15px 18px;font-size:12px;line-height:1.7;margin:17px 0 18px}
.aura-tag{font-size:10px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:#dec6e7;padding:6px 10px;border-radius:20px;background:#382843;border:1px solid #584563;display:inline-block}
.aura-result-pending{background:radial-gradient(circle at right 40%,rgba(146,104,175,.20),transparent 55%),#2e223a;border:1px solid #634b6d;border-radius:19px;padding:27px 28px;position:relative;overflow:hidden}
.aura-result-orbit{display:inline-block;width:47px;height:47px;border:1px solid #d5b4df;border-radius:50%;position:relative;vertical-align:middle;margin-bottom:16px}
.aura-result-orbit:after{content:'';position:absolute;inset:6px -7px;border:1px solid #efb6b1;border-radius:50%;transform:rotate(-34deg)}
.aura-result-title{font:750 23px 'Manrope',sans-serif;letter-spacing:-.04em;color:#faf0ff;margin-bottom:9px}
.aura-result-copy{max-width:650px;color:#c6b4d1;font-size:13px;line-height:1.75}
.aura-predicted{font:800 39px 'Manrope',sans-serif;letter-spacing:-.05em;margin:12px 0}
.aura-footnote{margin-top:35px;border-top:1px solid #372b40;padding-top:19px;color:#9f8fac;font-size:11px}
@media (max-width:980px){.aura-hero{padding:34px 30px;min-height:300px}.aura-hero .aura-hero-copy{max-width:66%}.aura-hero-art{right:-18%;width:62%;opacity:.68}.aura-hero h1{font-size:clamp(31px,4.4vw,46px)}}
@media (max-width:700px){.block-container{padding-top:1rem}.aura-hero{padding:28px 22px;min-height:300px}.aura-hero .aura-hero-copy{max-width:100%}.aura-hero-art{width:77%;right:-30%;opacity:.22}.aura-hero h1{font-size:31px}.aura-stat{min-height:118px;padding:16px}.aura-stat-value{font-size:25px}}

/* AURA — Fix expander arrow rendering */

[data-testid="stExpander"] summary [data-testid="stIconMaterial"] {
    display: none !important;
}

[data-testid="stExpander"] summary {
    position: relative;
    padding-left: 2.5rem !important;
}

[data-testid="stExpander"] summary::before {
    content: "";
    position: absolute;
    left: 1rem;
    top: 50%;
    width: 8px;
    height: 8px;
    border-right: 2px solid #D9B8ED;
    border-bottom: 2px solid #D9B8ED;
    transform: translateY(-65%) rotate(-45deg);
}

[data-testid="stExpander"] details[open] summary::before {
    transform: translateY(-75%) rotate(45deg);
}
</style>""",
        unsafe_allow_html=True,
    )
