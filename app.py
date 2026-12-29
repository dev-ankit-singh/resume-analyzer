import html

import streamlit as st
# import streamlit.components.v1 as components

from analyzer import analyze, extract_text

st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def safe_text(value) -> str:
    return html.escape(str(value))


CSS = r"""



<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
@import url('https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css');

:root {
    --ice: #F4F8FA;
    --teal: #0F3D47;
    --peach: #F59E7B;
}

*,
*::before,
*::after {
    box-sizing: border-box;
}

html, body, [class*="css"], .stApp, p, span, div, label, li, button, textarea, small, h1, h2, h3, h4 {
    font-family: 'Inter', sans-serif !important;
}

/* Background: organic waves, 3 colors only */
.stApp {
    background-color: var(--ice);
    background-image:
        url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 900' preserveAspectRatio='none'%3E%3Crect width='1440' height='900' fill='%23F4F8FA'/%3E%3Cpath d='M0,90 C120,70 160,180 280,220 C400,260 460,360 360,520 C260,680 120,700 0,680 Z' fill='%230F3D47' fill-opacity='0.06'/%3E%3Cpath d='M1440,140 C1310,160 1240,290 1260,440 C1280,590 1350,700 1440,740 Z' fill='%23F59E7B' fill-opacity='0.18'/%3E%3Cpath d='M0,620 C160,600 220,740 420,760 C620,780 760,900 760,900 L0,900 Z' fill='%230F3D47'/%3E%3Cpath d='M0,745 C140,735 240,810 350,900 L0,900 Z' fill='%23F59E7B'/%3E%3Cpath d='M1440,560 C1320,620 1230,740 1120,820 C1020,890 960,900 960,900 L1440,900 Z' fill='%230F3D47'/%3E%3Cpath d='M1440,770 C1340,790 1260,840 1200,900 L1440,900 Z' fill='%23F59E7B' fill-opacity='0.85'/%3E%3C/svg%3E");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
    color: var(--teal);
    min-height: 100vh;
    overflow-x: hidden;
}

/* Hide Streamlit default chrome */
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
footer {
    display: none !important;
},
header {
    display: none !important;
}


header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
}

/* Page container */
.block-container {
    width: 100% !important;
    max-width: 1320px !important;
    margin: 0 auto !important;
    padding: 0 1.25rem 3rem !important;
}

img,
svg {
    max-width: 100%;
}

/* Navbar */
.ra-nav {
    padding: 1rem 0 1.5rem;
}

.ra-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 800;
    font-size: 1.2rem;
    color: var(--teal);
    white-space: nowrap;
}

.ra-links {
    align-items: center;
    gap: 32px;
    font-weight: 700;
    font-size: 0.94rem;
    color: var(--teal);
}

.ra-links span {
    cursor: pointer;
    opacity: 0.85;
    padding-bottom: 4px;
    border-bottom: 3px solid transparent;
    transition: opacity 0.2s ease, border-color 0.2s ease;
}

.ra-links span:hover {
    opacity: 1;
}

.ra-links span.active {
    opacity: 1;
    border-bottom-color: var(--peach);
}

.ra-cta {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--peach);
    color: var(--ice);
    border-radius: 999px;
    padding: 10px 22px;
    font-weight: 700;
    font-size: 0.92rem;
    box-shadow: 0 8px 20px rgba(245, 158, 123, 0.42);
    white-space: nowrap;
    cursor: pointer;
}

/* Hero */
.ra-hero {
    padding-top: 0.5rem;
}

.ra-hero-title {
    font-size: clamp(1.9rem, 1.3rem + 2.2vw, 3.35rem);
    font-weight: 800;
    line-height: 1.15;
    color: var(--teal);
    margin: 0 0 18px;
    letter-spacing: -0.02em;
}

.ra-accent {
    color: var(--peach);
}

.ra-hero-desc {
    font-size: 1.05rem;
    line-height: 1.65;
    color: var(--teal);
    opacity: 0.78;
    margin: 0 0 28px;
    max-width: 510px;
}

.ra-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
}

.ra-pill {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: var(--ice);
    border-radius: 12px;
    padding: 12px 18px;
    font-weight: 700;
    font-size: 0.92rem;
    color: var(--teal);
    box-shadow: 0 8px 24px rgba(15, 61, 71, 0.08);
    border: 1px solid rgba(15, 61, 71, 0.06);
}

.ra-hero-art {
    display: block;
    width: 100%;
    max-width: 560px;
    height: auto;
    margin: 0 auto;
    filter: drop-shadow(0 18px 30px rgba(15, 61, 71, 0.12));
}

/* Analyzer form */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

.ra-card-head {
    text-align: center;
    margin: 0 0 22px;
}

.ra-card-title {
    font-size: 1.75rem;
    font-weight: 800;
    color: var(--teal);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    letter-spacing: -0.01em;
}

.ra-card-sub {
    text-align: center;
    color: var(--teal);
    opacity: 0.8;
    margin: 8px 0 0;
    font-size: 0.96rem;
    font-weight: 500;
}

.ra-field-label {
    font-weight: 800;
    color: var(--teal);
    margin: 0 0 10px;
    font-size: 0.92rem;
}

.ra-limit {
    text-align: center;
    color: var(--teal);
    opacity: 0.65;
    font-size: 0.8rem;
    margin-top: 8px;
}

/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background: var(--ice) !important;
    border: 2px dashed rgba(15, 61, 71, 0.25) !important;
    border-radius: 16px !important;
    padding: 22px 16px !important;
    min-height: 185px !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 12px;
    transition: border-color 0.2s ease, background 0.2s ease;
}

[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--peach) !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] {
    display: none !important;
}

[data-testid="stFileUploaderDropzone"]::before {
    content: "Drag and drop your resume here\A or click to browse";
    white-space: pre-line;
    text-align: center;
    display: block;
    width: 100%;
    padding-top: 52px;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230F3D47' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 18a4.5 4.5 0 0 1-.9-8.9A6 6 0 0 1 17.6 8 4.5 4.5 0 0 1 17.5 18H7z'/%3E%3Cpath d='M12 11v6M9.5 13.5 12 11l2.5 2.5'/%3E%3C/svg%3E") no-repeat center top / 44px;
    color: var(--teal);
    font-weight: 700;
    font-size: 0.96rem;
    line-height: 1.45;
}

[data-testid="stFileUploaderDropzone"] button {
    font-size: 0 !important;
    background: var(--ice) !important;
    color: var(--teal) !important;
    border: 1.5px solid rgba(15, 61, 71, 0.2) !important;
    border-radius: 10px !important;
    padding: 8px 18px 8px 36px !important;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23F59E7B'%3E%3Cpath d='M3 6a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6z'/%3E%3C/svg%3E") !important;
    background-repeat: no-repeat !important;
    background-position: 12px center !important;
    background-size: 16px 16px !important;
    box-shadow: 0 4px 12px rgba(15, 61, 71, 0.06) !important;
}

[data-testid="stFileUploaderDropzone"] button::after {
    content: "Browse Files";
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--teal);
}

[data-testid="stFileUploaderDropzone"] button:hover {
    border-color: var(--peach) !important;
    background-color: rgba(245, 158, 123, 0.14) !important;
}

[data-testid="stFileUploaderFileName"],
[data-testid="stFileUploaderFile"] small {
    color: var(--teal) !important;
}

/* Textarea */
[data-testid="stTextArea"] textarea {
    background-color: var(--ice) !important;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230F3D47' stroke-opacity='0.45' stroke-width='1.8' stroke-linecap='round'%3E%3Crect x='5' y='3' width='14' height='18' rx='2'/%3E%3Cpath d='M9 8h6M9 12h6M9 16h4'/%3E%3C/svg%3E") !important;
    background-repeat: no-repeat !important;
    background-position: 16px 17px !important;
    background-size: 18px 18px !important;
    color: var(--teal) !important;
    border: 1.5px solid rgba(15, 61, 71, 0.18) !important;
    border-radius: 16px !important;
    padding: 15px 16px 15px 44px !important;
    font-size: 0.96rem !important;
    line-height: 1.6 !important;
    min-height: 185px !important;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: rgba(15, 61, 71, 0.48) !important;
}

[data-testid="stTextArea"] textarea:focus {
    border-color: var(--peach) !important;
    box-shadow: 0 0 0 3px rgba(245, 158, 123, 0.30) !important;
}

[data-testid="InputInstructions"] {
    display: none !important;
}

/* Analyze button */
.stButton > button {
    background: var(--peach) !important;
    color: var(--ice) !important;
    border: 2px solid var(--peach) !important;
    border-radius: 12px !important;
    font-weight: 800 !important;
    font-size: 1.05rem !important;
    padding: 0.78rem 1.2rem !important;
    width: 100% !important;
    margin-top: 8px !important;
    box-shadow: 0 10px 24px rgba(245, 158, 123, 0.42) !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover,
.stButton > button:focus {
    background: var(--teal) !important;
    color: var(--ice) !important;
    border-color: var(--teal) !important;
    box-shadow: 0 10px 24px rgba(15, 61, 71, 0.25) !important;
}

/* Notice */
.ra-notice {
    margin: 18px 0 0;
    background: rgba(245, 158, 123, 0.2);
    border: 1px solid var(--peach);
    border-radius: 14px;
    padding: 14px 18px;
    color: var(--teal);
    font-weight: 600;
}

/* Results */
.ra-card {
    background: var(--ice);
    border: 1px solid rgba(15, 61, 71, 0.12);
    border-radius: 24px;
    padding: 26px;
    box-shadow: 0 16px 36px rgba(15, 61, 71, 0.10);
    color: var(--teal);
}

.ra-card h3 {
    font-size: 1.15rem;
    font-weight: 800;
    color: var(--teal);
    margin: 0 0 16px;
}

.ra-score-card {
    text-align: center;
}

.ra-donut {
    width: min(196px, 62vw);
    aspect-ratio: 1 / 1;
    border-radius: 50%;
    margin: 6px auto 0;
    display: flex;
    align-items: center;
    justify-content: center;
}

.ra-donut-inner {
    width: 78%;
    aspect-ratio: 1 / 1;
    border-radius: 50%;
    background: var(--ice);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.ra-donut-num {
    font-size: clamp(1.9rem, 1.5rem + 1.2vw, 2.6rem);
    font-weight: 800;
    color: var(--teal);
    line-height: 1;
}

.ra-donut-lbl {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--teal);
    opacity: 0.72;
    margin-top: 6px;
}

.ra-verdict {
    margin-top: 18px;
    font-weight: 800;
    font-size: 1.2rem;
    color: var(--teal);
}

.ra-verdict-sub {
    font-size: 0.92rem;
    color: var(--teal);
    opacity: 0.75;
    margin-top: 6px;
    line-height: 1.5;
}

.ra-chip {
    display: inline-block;
    padding: 7px 14px;
    margin: 4px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.88rem;
    word-break: break-word;
}

.ra-chip-match {
    background: var(--teal);
    color: var(--ice);
}

.ra-chip-miss {
    background: var(--peach);
    color: var(--teal);
}

.ra-muted {
    color: var(--teal);
    opacity: 0.65;
}

.ra-tip {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    padding: 12px 0;
    border-bottom: 1px solid rgba(15, 61, 71, 0.1);
    color: var(--teal);
    font-size: 0.98rem;
    line-height: 1.6;
}

.ra-tip:last-child {
    border-bottom: none;
}

.ra-tip-dot {
    min-width: 28px;
    height: 28px;
    border-radius: 50%;
    background: var(--peach);
    color: var(--ice);
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.88rem;
}

/* Stack Streamlit's form columns below the lg breakpoint (992px) */
@media (max-width: 991.98px) {
    [data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 1.25rem !important;
    }

    [data-testid="stColumn"],
    [data-testid="column"] {
        width: 100% !important;
        flex: 1 1 100% !important;
        min-width: 100% !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] > div {
        padding: 0 !important;
    }
}

/* Tablets (576px to 991px) */
@media (min-width: 576px) and (max-width: 991.98px) {
    .block-container {
        padding: 0 1.5rem 3rem !important;
    }

    .ra-hero-title {
        font-size: 2.5rem;
    }

    .ra-card-title {
        font-size: 1.6rem;
    }

    .ra-card {
        padding: 22px;
    }

    [data-testid="stFileUploaderDropzone"] {
        min-height: 170px !important;
    }
}

/* Phones (up to 575px) */
@media (max-width: 575.98px) {
    .block-container {
        padding: 0 0.9rem 2rem !important;
    }

    .ra-nav {
        padding: 0.75rem 0 1rem;
        gap: 0.75rem;
    }

    .ra-brand {
        font-size: 0.95rem;
        white-space: normal;
        gap: 8px;
    }

    .ra-brand svg {
        width: 26px;
        height: 26px;
        flex-shrink: 0;
    }

    .ra-cta {
        font-size: 0.8rem;
        padding: 8px 14px;
    }

    .ra-hero-title {
        font-size: 1.9rem;
        line-height: 1.2;
    }

    .ra-hero-desc {
        font-size: 0.95rem;
    }

    .ra-pill {
        flex: 1 1 auto;
        font-size: 0.8rem;
        padding: 10px 12px;
    }

    .ra-card-title {
        font-size: 1.25rem;
        gap: 8px;
    }

    .ra-card-sub {
        font-size: 0.86rem;
    }

    .ra-card {
        padding: 18px;
        border-radius: 20px;
    }

    .ra-card h3 {
        font-size: 1.05rem;
    }

    .ra-chip {
        font-size: 0.82rem;
        padding: 6px 11px;
    }

    .ra-tip {
        font-size: 0.92rem;
        gap: 10px;
    }

    .ra-tip-dot {
        min-width: 24px;
        height: 24px;
        font-size: 0.8rem;
    }

    .ra-verdict {
        font-size: 1.1rem;
    }

    .ra-limit {
        font-size: 0.75rem;
    }

    [data-testid="stFileUploaderDropzone"] {
        min-height: 160px !important;
        padding: 16px 10px !important;
    }

    [data-testid="stTextArea"] textarea {
        min-height: 150px !important;
        font-size: 0.92rem !important;
    }

    .stButton > button {
        font-size: 1rem !important;
        padding: 0.7rem 1rem !important;
    }
}

/* Very small phones (up to 360px) */
@media (max-width: 360px) {
    .block-container {
        padding: 0 0.7rem 2rem !important;
    }

    .ra-hero-title {
        font-size: 1.65rem;
    }

    .ra-brand span {
        font-size: 0.88rem;
    }

    .ra-cta {
        font-size: 0.75rem;
        padding: 7px 12px;
    }

    .ra-pill {
        font-size: 0.74rem;
        padding: 8px 10px;
    }
}

/* Large screens (1920px and above) */
@media (min-width: 1920px) {
    .block-container {
        max-width: 1480px !important;
    }

    .ra-hero-title {
        font-size: 3.6rem;
    }

    .ra-hero-desc {
        font-size: 1.15rem;
        max-width: 580px;
    }

    .ra-card-title {
        font-size: 2rem;
    }

    .stButton > button {
        font-size: 1.12rem !important;
    }
}

/* Phone and tablet: remove Bootstrap row negative margins to stop horizontal scroll */
@media (max-width: 991.98px) {
    .row {
        margin-left: 0 !important;
        margin-right: 0 !important;
    }

    .row > [class*="col-"] {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def chips(items, kind: str) -> str:
    if not items:
        return '<span class="ra-muted">None found</span>'
    cls = "ra-chip-match" if kind == "match" else "ra-chip-miss"
    return "".join(
        f'<span class="ra-chip {cls}">{safe_text(s.title())}</span>' for s in items
    )


def show_results(r: dict) -> None:
    p = r["score"]
    tips = "".join(
        f'<div class="ra-tip"><span class="ra-tip-dot">{i}</span><span>{safe_text(t)}</span></div>'
        for i, t in enumerate(r["suggestions"], 1)
    )
    block = (
        '<div class="row g-3 g-lg-4 mt-1">'
        '<div class="col-12 col-lg-5">'
        '<div class="ra-card ra-score-card h-100">'
        '<h3>Overall Match Score</h3>'
        f'<div class="ra-donut" style="background: conic-gradient(var(--peach) {p * 3.6:.1f}deg, rgba(15,61,71,0.12) 0deg);">'
        '<div class="ra-donut-inner">'
        f'<div class="ra-donut-num">{p}%</div>'
        '<div class="ra-donut-lbl">Match</div>'
        '</div></div>'
        f'<div class="ra-verdict">{safe_text(r["verdict"])}</div>'
        f'<div class="ra-verdict-sub">{safe_text(r["verdict_sub"])}</div>'
        '</div>'
        '</div>'
        '<div class="col-12 col-lg-7">'
        '<div class="ra-card h-100">'
        '<h3>Skills Breakdown</h3>'
        '<div class="ra-field-label">Matched Skills</div>'
        f'<div>{chips(r["matched"], "match")}</div>'
        '<div class="ra-field-label mt-4">Missing Skills</div>'
        f'<div>{chips(r["missing"], "miss")}</div>'
        '</div>'
        '</div>'
        '<div class="col-12">'
        '<div class="ra-card">'
        '<h3>Improvement Suggestions</h3>'
        f'{tips}'
        '</div>'
        '</div>'
        '</div>'
    )
    st.markdown(block, unsafe_allow_html=True)


# ---------- Navbar ----------
st.markdown(
    '<nav class="ra-nav d-flex align-items-center justify-content-between flex-wrap gap-3">'
    '<div class="ra-brand">'
    '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#0F3D47" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>'
    '<path d="M14 2v6h6"/>'
    '<line x1="8" y1="13" x2="12" y2="13"/><line x1="8" y1="17" x2="11" y2="17"/>'
    '<circle cx="15.5" cy="15.5" r="2.5" fill="#F4F8FA" stroke="#0F3D47"/>'
    '<path d="M17.5 17.5 19.5 19.5" stroke="#0F3D47"/></svg>'
    '<span>AI Resume Analyzer</span>'
    '</div>'
    '<div class="ra-links d-none d-lg-flex">'
    '<span class="active">Home</span>'
    '<span>How It Works</span>'
    '<span>Features</span>'
    '<span>About</span>'
    '</div>'
    '<div class="ra-cta">'
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="#F4F8FA">'
    '<path d="M12 2l1.8 5.2L19 9l-5.2 1.8L12 16l-1.8-5.2L5 9l5.2-1.8z"/></svg>'
    'Analyze Resume'
    '</div>'
    '</nav>',
    unsafe_allow_html=True,
)

# ---------- Hero ----------
st.markdown(
    '<div class="row align-items-center ra-hero">'
    '<div class="col-12 col-lg-6">'
    '<h1 class="ra-hero-title">AI Resume Analyzer &amp;<br><span class="ra-accent">Job Matcher</span></h1>'
    '<p class="ra-hero-desc">Get an instant AI-powered analysis of your resume, match it with a job description, '
    'and discover missing skills to boost your chances of getting hired.</p>'
    '<div class="ra-pills">'
    '<div class="ra-pill">'
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#F59E7B" stroke-width="2.2">'
    '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/>'
    '<circle cx="12" cy="12" r="1.2" fill="#F59E7B"/></svg>'
    'Match Score</div>'
    '<div class="ra-pill">'
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="#F59E7B">'
    '<rect x="3" y="12" width="4" height="9" rx="1"/><rect x="10" y="7" width="4" height="14" rx="1"/>'
    '<rect x="17" y="3" width="4" height="18" rx="1"/></svg>'
    'Missing Skills</div>'
    '<div class="ra-pill">'
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#F59E7B" stroke-width="2.2" '
    'stroke-linecap="round"><path d="M9 18h6M10 21h4"/>'
    '<path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>'
    'Improvement Tips</div>'
    '</div>'
    '</div>'
    '<div class="col-12 col-lg-6">'
    '<svg class="ra-hero-art" viewBox="0 0 560 330" xmlns="http://www.w3.org/2000/svg">'
    '<path d="M510 38 L516 14 M525 50 L542 32 M530 66 L548 60" stroke="#F59E7B" stroke-width="4" stroke-linecap="round"/>'
    '<rect x="52" y="34" width="452" height="252" rx="20" fill="#0F3D47"/>'
    '<rect x="70" y="50" width="416" height="220" rx="10" fill="#F4F8FA"/>'
    '<path d="M18 286 H538 L518 308 H38 Z" fill="#0F3D47"/>'
    '<rect x="232" y="286" width="92" height="7" rx="3.5" fill="#F4F8FA" fill-opacity="0.35"/>'
    '<circle cx="136" cy="108" r="24" fill="#0F3D47" fill-opacity="0.22"/>'
    '<circle cx="136" cy="101" r="9" fill="#0F3D47"/>'
    '<path d="M121 122 C121 113 151 113 151 122" fill="#0F3D47"/>'
    '<rect x="176" y="96" width="76" height="9" rx="4.5" fill="#0F3D47" fill-opacity="0.25"/>'
    '<rect x="176" y="114" width="54" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.16"/>'
    '<rect x="108" y="156" width="144" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.25"/>'
    '<rect x="108" y="176" width="128" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.20"/>'
    '<rect x="108" y="196" width="138" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.20"/>'
    '<rect x="108" y="216" width="112" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.20"/>'
    '<rect x="108" y="236" width="126" height="7" rx="3.5" fill="#0F3D47" fill-opacity="0.16"/>'
    '<line x1="278" y1="68" x2="278" y2="252" stroke="#0F3D47" stroke-opacity="0.12" stroke-width="2"/>'
    '<text x="380" y="92" text-anchor="middle" font-size="14" font-weight="800" fill="#0F3D47" font-family="Inter, sans-serif">Match Score</text>'
    '<circle cx="380" cy="144" r="36" fill="none" stroke="#0F3D47" stroke-opacity="0.12" stroke-width="10"/>'
    '<circle cx="380" cy="144" r="36" fill="none" stroke="#0F3D47" stroke-width="10" stroke-linecap="round" '
    'stroke-dasharray="208 226.2" transform="rotate(-90 380 144)"/>'
    '<text x="380" y="150" text-anchor="middle" font-size="18" font-weight="800" fill="#0F3D47" font-family="Inter, sans-serif">92%</text>'
    '<circle cx="316" cy="206" r="8" fill="#F59E7B"/>'
    '<path d="M312.5 206 L315 208.5 L319.5 203.5" stroke="#F4F8FA" stroke-width="2" fill="none" stroke-linecap="round"/>'
    '<text x="334" y="210" font-size="12" font-weight="600" fill="#0F3D47" font-family="Inter, sans-serif">Skills Matched</text>'
    '<circle cx="316" cy="228" r="8" fill="#F59E7B"/>'
    '<path d="M312.5 228 L315 230.5 L319.5 225.5" stroke="#F4F8FA" stroke-width="2" fill="none" stroke-linecap="round"/>'
    '<text x="334" y="232" font-size="12" font-weight="600" fill="#0F3D47" font-family="Inter, sans-serif">Missing Skills</text>'
    '<circle cx="316" cy="250" r="8" fill="#F59E7B"/>'
    '<path d="M312.5 250 L315 252.5 L319.5 247.5" stroke="#F4F8FA" stroke-width="2" fill="none" stroke-linecap="round"/>'
    '<text x="334" y="254" font-size="12" font-weight="600" fill="#0F3D47" font-family="Inter, sans-serif">Suggestions</text>'
    '</svg>'
    '</div>'
    '</div>',
    unsafe_allow_html=True,
)

# ---------- Analyzer form ----------
st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)

with st.container(border=True):
    st.markdown(
        '<div class="ra-card-head">'
        '<div class="ra-card-title">'
        '<svg width="24" height="24" viewBox="0 0 24 24" fill="#F59E7B">'
        '<path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z"/></svg>'
        'Analyze Your Resume'
        '</div>'
        '<div class="ra-card-sub">Upload your resume and paste the job description to get an instant AI analysis.</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    upload_col, description_col = st.columns(2, gap="large")

    with upload_col:
        st.markdown('<div class="ra-field-label"></div>', unsafe_allow_html=True)
        resume_file = st.file_uploader(
            "Resume",
            type=["pdf", "docx", "txt"],
            label_visibility="collapsed",
            help="Upload a text-based PDF, DOCX or TXT resume.",
        )
        st.markdown(
            '<div class="ra-limit">Limit: 200MB per file &nbsp;•&nbsp; PDF, DOCX, TXT</div>',
            unsafe_allow_html=True,
        )

    with description_col:
        st.markdown('<div class="ra-field-label">Job Description</div>', unsafe_allow_html=True)
        jd_text = st.text_area(
            "Job Description",
            height=185,
            placeholder="Paste the job description here...",
            label_visibility="collapsed",
        )

    analyze_clicked = st.button("✦  Analyze Now", use_container_width=True)

if analyze_clicked:
    if resume_file is None or not jd_text.strip():
        st.markdown(
            '<div class="ra-notice">Please upload your resume and paste the job description before analyzing.</div>',
            unsafe_allow_html=True,
        )
    else:
        try:
            with st.spinner("Analyzing your resume..."):
                resume_text = extract_text(resume_file)
                result = analyze(resume_text, jd_text)
        except Exception as error:
            st.markdown(
                f'<div class="ra-notice">Unable to analyze this file: {safe_text(error)}</div>',
                unsafe_allow_html=True,
            )
        else:
            show_results(result)

# # ---------- Debug outline (remove before deploying) ----------
# components.html(
#     """
#     <script>
#     (function () {
#         const doc = window.parent.document;

#         function addRedBorders() {
#             doc.querySelectorAll('div').forEach(function (el) {
#                 el.style.outline = '1px solid red';
#                 el.style.outlineOffset = '-1px';
#             });
#         }

#         addRedBorders();

#         new MutationObserver(addRedBorders).observe(doc.body, {
#             childList: true,
#             subtree: true
#         });
#     })();
#     </script>
#     """,
#     height=0,
# )