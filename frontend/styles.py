CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800&display=swap');

:root {
  --navy: #0B3B6F;
  --teal: #1FB5A0;
  --teal-d: #14907F;
  --teal-soft: #E6F6F3;
  --ink: #1E2B37;
  --muted: #5F6F7B;
  --panel: #F4F5F6;
  --line: #E3E7EA;
  --warn: #B4502A;
  --warn-soft: #FCEEE6;
  color-scheme: light;
}

/* ---- Force a light page, even when the computer is in dark mode ---- */
html, body, .stApp, [data-testid="stApp"], [data-testid="stAppViewContainer"],
[data-testid="stMain"], [data-testid="stMainBlockContainer"] {
  background: #FFFFFF !important; color: var(--ink) !important; color-scheme: light;
}
header[data-testid="stHeader"] { background: transparent !important; }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { visibility: hidden; }
.block-container { max-width: 1080px; padding-top: 1.6rem; padding-bottom: 4rem; }

.stApp, .stApp :is(p, li, label, h1, h2, h3, h4, h5, h6, td, th, summary, input, textarea, button) {
  font-family: 'Nunito Sans', system-ui, -apple-system, 'Segoe UI', sans-serif;
}
.stApp :is(p, li, label, h1, h2, h3, h4, h5, h6, td, th, summary) { color: var(--ink) !important; }
.stApp h1 { font-weight: 800; letter-spacing: -0.02em; margin-bottom: 0.1rem; }
.stApp h3 { font-weight: 800; }
.stApp [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }

/* ---- Inputs ---- */
.stApp input, .stApp textarea {
  background: #FFFFFF !important; color: var(--ink) !important;
  -webkit-text-fill-color: var(--ink) !important;
}
.stApp div[data-baseweb="input"], .stApp div[data-baseweb="base-input"],
.stApp div[data-baseweb="input"] > div {
  background: #FFFFFF !important; border-radius: 10px;
}
.stApp div[data-baseweb="input"] { border: 1px solid var(--line) !important; }
.stApp [data-testid="stNumberInputStepDown"], .stApp [data-testid="stNumberInputStepUp"] {
  background: var(--panel) !important; color: var(--ink) !important;
}

/* ---- Cards, forms, uploader, alerts ---- */
.stApp [data-testid="stForm"] {
  background: var(--panel) !important; border: none !important;
  border-radius: 8px; padding: 1.4rem 1.4rem 1.2rem;
}
.stApp [data-testid="stExpander"] {
  background: #FFFFFF !important; border: 1px solid var(--line) !important; border-radius: 12px;
}
.stApp [data-testid="stFileUploaderDropzone"] {
  background: var(--panel) !important; border: 1px dashed #C9D1D6 !important; border-radius: 12px;
}
.stApp [data-testid="stFileUploaderDropzone"] :is(span, small, div) { color: var(--muted) !important; }
.stApp [data-testid="stAlert"] {
  background: var(--panel) !important; border: 1px solid var(--line); border-radius: 12px;
}
.stApp [data-testid="stAlert"] * { color: var(--ink) !important; }

/* ---- Buttons ---- */
.stApp .stButton > button, .stApp .stFormSubmitButton > button,
.stApp .stDownloadButton > button, .stApp [data-testid="stFileUploaderDropzone"] button {
  background: #FFFFFF !important; color: var(--ink) !important;
  border: 1px solid #CBD3D8 !important; border-radius: 10px; font-weight: 700; padding: 0.5rem 1.1rem;
}
.stApp button[data-testid="stBaseButton-primary"],
.stApp button[data-testid="stBaseButton-primaryFormSubmit"] {
  background: var(--teal) !important; border-color: var(--teal) !important; color: #FFFFFF !important;
}
.stApp button[data-testid="stBaseButton-primary"]:hover,
.stApp button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
  background: var(--teal-d) !important; border-color: var(--teal-d) !important;
}
.stApp button[data-testid="stBaseButton-primary"] p,
.stApp button[data-testid="stBaseButton-primaryFormSubmit"] p { color: #FFFFFF !important; }

/* ---- Tabs ---- */
.stApp .stTabs [data-baseweb="tab-list"] { gap: 1.6rem; }
.stApp .stTabs [data-baseweb="tab"] { background: transparent !important; padding-left: 0; padding-right: 0; }
.stApp .stTabs [data-baseweb="tab"] p { font-weight: 700; color: var(--muted) !important; }
.stApp .stTabs [aria-selected="true"] p { color: var(--teal-d) !important; }

/* ---- Top bar ---- */
.brand { font-weight: 800; font-size: 1.3rem; color: var(--navy); letter-spacing: -0.02em; }
.brand::before {
  content: ""; display: inline-block; width: 10px; height: 10px; border-radius: 50%;
  background: var(--teal); margin-right: 8px; vertical-align: middle;
}
.brand-lg { font-weight: 800; font-size: 1.9rem; color: var(--navy); letter-spacing: -0.03em; margin-bottom: 1rem; }
.brand-lg::before {
  content: ""; display: inline-block; width: 14px; height: 14px; border-radius: 50%;
  background: var(--teal); margin-right: 10px; vertical-align: middle;
}
.who { text-align: right; padding-top: 0.45rem; font-weight: 700; font-size: 0.95rem; }
.chip {
  margin-left: 8px; background: var(--teal-soft); color: var(--teal-d);
  font-size: 0.7rem; font-weight: 800; padding: 3px 9px; border-radius: 999px;
  text-transform: uppercase; letter-spacing: 0.05em;
}
.rule { border: none; border-top: 1px solid var(--line); margin: 0.6rem 0 1.6rem 0; }
.sub { color: var(--muted); margin: 0 0 1.2rem 0; }

/* ---- Hero card (photo-style top, navy quote panel) ---- */
.hero { border-radius: 4px; overflow: hidden; box-shadow: 0 12px 32px rgba(15, 40, 70, 0.14); background: #FFFFFF; }
.hero-art {
  position: relative; height: 250px;
  background:
    radial-gradient(130px 150px at 30% 40%, #E9B891 0%, rgba(233, 184, 145, 0) 70%),
    radial-gradient(190px 210px at 72% 28%, #D5EAE5 0%, rgba(213, 234, 229, 0) 70%),
    linear-gradient(135deg, #F1E4D5, #CFDDE0);
}
.hero-quote { position: relative; background: var(--navy); padding: 1.7rem 1.9rem 1.8rem; }
.stApp .hero-quote .qm {
  position: absolute; font-family: Georgia, serif; font-size: 5rem; line-height: 1;
  color: rgba(255, 255, 255, 0.14) !important;
}
.hero-quote .qm.open { left: 0.9rem; top: 0.1rem; }
.hero-quote .qm.close { right: 1rem; bottom: -0.5rem; }
.stApp .hero-quote p {
  position: relative; color: #FFFFFF !important; font-size: 1.08rem; line-height: 1.55; margin: 0 0 1rem 0;
}
.stApp .hero-quote .small {
  position: relative; color: #FFFFFF !important; font-weight: 800; font-size: 0.76rem;
  letter-spacing: 0.06em; text-transform: uppercase; text-decoration: underline; text-underline-offset: 4px;
}

/* ---- Tile panel (grey panel, coloured tiles, white labels) ---- */
.panel { background: var(--panel); padding: 1.5rem; border-radius: 4px; }
.tiles { display: grid; grid-template-columns: 1fr 1fr; gap: 0.85rem; }
.tile { position: relative; height: 108px; border-radius: 3px; overflow: hidden; }
.tile::after {
  content: ""; position: absolute; inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0) 65%);
}
.stApp .tile span {
  position: absolute; left: 0.75rem; bottom: 0.6rem; z-index: 1; color: #FFFFFF !important;
  font-weight: 800; font-size: 0.72rem; letter-spacing: 0.05em; text-transform: uppercase; line-height: 1.25;
}
.t1 { background: linear-gradient(160deg, #F3CFA9, #D9936C 55%, #A8604C); }
.t2 { background: linear-gradient(160deg, #8FD0DE, #2F7F9F 60%, #153F5F); }
.t3 { background: linear-gradient(160deg, #D3E6C4, #6FAE87 55%, #2F6B55); }
.t4 { background: linear-gradient(160deg, #E8D6F1, #9B7FC0 55%, #5A4585); }
.stApp .panel-link {
  margin-top: 1.1rem; color: var(--teal-d) !important; font-weight: 800; font-size: 0.8rem; letter-spacing: 0.06em;
}

/* ---- Patient rows ---- */
.prow { padding: 0.55rem 0; border-bottom: 1px solid var(--line); }
.stApp .pname { font-weight: 800; color: var(--ink) !important; }
.stApp .psub { color: var(--muted) !important; font-size: 0.88rem; }

/* ---- Result card ---- */
.result { border-radius: 14px; padding: 1.4rem 1.6rem; border: 1px solid var(--line); margin: 1.2rem 0 0.8rem 0; }
.result.low { background: var(--teal-soft); border-color: #BFE3DC; }
.result.high { background: var(--warn-soft); border-color: #F0CDBE; }
.stApp .result .label { font-size: 0.76rem; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted) !important; }
.stApp .result .big { font-size: 2.4rem; font-weight: 800; letter-spacing: -0.03em; line-height: 1.15; color: var(--ink) !important; }
.stApp .result.high .big { color: var(--warn) !important; }
.stApp .result.low .big { color: var(--teal-d) !important; }
.stApp .result .sub2 { color: var(--muted) !important; font-size: 0.9rem; margin-bottom: 0.7rem; }
.note { color: var(--muted); font-size: 0.82rem; margin-top: 0.6rem; }

/* ---- History table (its own white card so the text is always readable) ---- */
.history-wrap { background: #FFFFFF; border: 1px solid var(--line); border-radius: 12px; padding: 0.4rem 1.1rem; margin-top: 0.6rem; }
.history { width: 100%; border-collapse: collapse; background: #FFFFFF; }
.stApp .history th {
  text-align: left; font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--muted) !important; padding: 0.7rem 0.4rem; border-bottom: 2px solid var(--line);
}
.stApp .history td { padding: 0.8rem 0.4rem; border-bottom: 1px solid var(--line); color: var(--ink) !important; background: #FFFFFF; }
.history tr:last-child td { border-bottom: none; }
</style>
"""