"""
SynthOmics — Global CSS Theme
==============================
Injected on every page via  inject_theme().
"""

import streamlit as st

# ---------------------------------------------------------------------------
# Colour palette
# ---------------------------------------------------------------------------
PRIMARY = "#00d4ff"
SECONDARY = "#7c3aed"
ACCENT = "#f472b6"
SUCCESS = "#22c55e"
WARNING = "#f59e0b"
DANGER = "#ef4444"
BG_DARK = "#0f0f23"
BG_MID = "#1a1a3e"
CARD_BG = "rgba(30, 30, 60, 0.85)"
TEXT_PRIMARY = "#e2e8f0"
TEXT_SECONDARY = "#94a3b8"

# ---------------------------------------------------------------------------
# Global CSS
# ---------------------------------------------------------------------------
GLOBAL_CSS = """
<style>
/* ── Base ─────────────────────────────────────────────────── */
.stApp {
    background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 50%, #0f2027 100%);
}

/* ── Typography ─────────────────────────────────────────── */
h1, h2, h3 {
    background: linear-gradient(90deg, #00d4ff, #7c3aed, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

/* ── Metric Card ─────────────────────────────────────────── */
.metric-card {
    background: rgba(30, 30, 60, 0.85);
    border: 1px solid rgba(124, 58, 237, 0.3);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    transition: transform 0.2s, box-shadow 0.2s;
}
.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.35);
}
.metric-card .icon { font-size: 2rem; margin-bottom: 6px; }
.metric-card .title {
    color: #94a3b8; font-size: 0.85rem; text-transform: uppercase;
    letter-spacing: 0.05em; margin-bottom: 4px;
}
.metric-card .value {
    color: #e2e8f0; font-size: 1.8rem; font-weight: 700;
}
.metric-card .delta { font-size: 0.8rem; margin-top: 4px; }
.delta-good { color: #22c55e; }
.delta-bad  { color: #ef4444; }

/* ── Risk meter ──────────────────────────────────────────── */
.risk-meter-container { margin: 8px 0 16px 0; }
.risk-meter-label {
    color: #e2e8f0; font-weight: 600; margin-bottom: 4px;
}
.risk-meter-bar {
    height: 18px; border-radius: 9px; position: relative;
    background: linear-gradient(90deg, #22c55e 0%, #f59e0b 50%, #ef4444 100%);
    overflow: hidden;
}
.risk-meter-fill {
    position: absolute; top: 0; right: 0;
    height: 100%; background: rgba(15,15,35,0.65);
    transition: width 0.4s ease;
}
.risk-meter-value {
    color: #94a3b8; font-size: 0.8rem; margin-top: 2px;
}

/* ── Explanation panel ───────────────────────────────────── */
.explanation-panel {
    background: rgba(0, 212, 255, 0.08);
    border-left: 4px solid #00d4ff;
    padding: 14px 18px;
    border-radius: 0 10px 10px 0;
    margin: 10px 0;
    color: #e2e8f0;
}

/* ── Disclaimer ──────────────────────────────────────────── */
.disclaimer-banner {
    background: rgba(245, 158, 11, 0.12);
    border: 1px solid rgba(245, 158, 11, 0.4);
    border-radius: 10px;
    padding: 10px 18px;
    text-align: center;
    color: #f59e0b;
    font-weight: 600;
    font-size: 0.9rem;
    margin-bottom: 18px;
}

/* ── Section header ──────────────────────────────────────── */
.section-header {
    margin: 24px 0 12px 0;
}
.section-header .subtitle {
    color: #94a3b8; font-size: 0.9rem; margin-top: 2px;
}

/* ── Journey card (landing) ──────────────────────────────── */
.journey-card {
    background: rgba(30, 30, 60, 0.85);
    border: 1px solid rgba(124, 58, 237, 0.25);
    border-radius: 14px;
    padding: 24px 18px;
    text-align: center;
    transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
    cursor: pointer;
    min-height: 200px;
}
.journey-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px rgba(124, 58, 237, 0.35);
    border-color: #7c3aed;
}
.journey-card .card-icon { font-size: 2.5rem; margin-bottom: 8px; }
.journey-card .card-title {
    color: #e2e8f0; font-size: 1.15rem; font-weight: 700; margin-bottom: 6px;
}
.journey-card .card-desc { color: #94a3b8; font-size: 0.85rem; }

/* ── Buttons ─────────────────────────────────────────────── */
.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    transition: transform 0.15s, box-shadow 0.15s;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(124, 58, 237, 0.35);
}

/* ── Tabs ─────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] {
    border-radius: 8px 8px 0 0;
    padding: 8px 20px;
    font-weight: 600;
}

/* ── Sidebar ──────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f0f23 0%, #1a1a3e 100%);
}
</style>
"""


def inject_theme():
    """Call once at the top of every page to apply the global theme."""
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
