"""
SynthOmics — Reusable UI Components
=====================================
metric_card · risk_meter · explanation_panel · disclaimer_banner · section_header
"""

import streamlit as st


def disclaimer_banner():
    """Render the educational-only disclaimer."""
    st.markdown(
        '<div class="disclaimer-banner">'
        "⚠️ EDUCATIONAL SIMULATION ONLY — NOT MEDICAL ADVICE. "
        "Values shown are illustrative and do not represent real biological measurements."
        "</div>",
        unsafe_allow_html=True,
    )


def metric_card(title: str, value, icon: str = "📊", delta: str = "", color: str = "#7c3aed"):
    """Render a styled metric card.

    Parameters
    ----------
    title : str   — small label above the value
    value : str   — large number or text
    icon  : str   — emoji shown at top
    delta : str   — optional small text below value (prefix with + or - for colour)
    color : str   — accent border colour (hex)
    """
    delta_class = ""
    if delta:
        delta_class = "delta-good" if delta.startswith("+") else "delta-bad"
    delta_html = f'<div class="delta {delta_class}">{delta}</div>' if delta else ""
    st.markdown(
        f"""
        <div class="metric-card" style="border-color: {color}33;">
            <div class="icon">{icon}</div>
            <div class="title">{title}</div>
            <div class="value">{value}</div>
            {delta_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def risk_meter(label: str, score: float, max_score: float = 100):
    """Horizontal gradient bar (green→yellow→red).

    Parameters
    ----------
    label : str          — text above the bar
    score : float        — current value (0 = best, max_score = worst risk)
    max_score : float    — scale maximum
    """
    pct = max(0, min(100, score / max_score * 100))
    fill = 100 - pct  # dark overlay width
    st.markdown(
        f"""
        <div class="risk-meter-container">
            <div class="risk-meter-label">{label}</div>
            <div class="risk-meter-bar">
                <div class="risk-meter-fill" style="width: {fill}%;"></div>
            </div>
            <div class="risk-meter-value">{score:.0f} / {max_score:.0f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def explanation_panel(title: str, body_md: str, expanded: bool = False):
    """Styled expander with educational content."""
    with st.expander(f"📖 {title}", expanded=expanded):
        st.markdown(
            f'<div class="explanation-panel">{body_md}</div>',
            unsafe_allow_html=True,
        )


def section_header(title: str, subtitle: str = ""):
    """Consistent section heading."""
    sub = f'<div class="subtitle">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f'<div class="section-header"><h3>{title}</h3>{sub}</div>',
        unsafe_allow_html=True,
    )
