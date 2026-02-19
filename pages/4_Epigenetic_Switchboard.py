"""
SynthOmics — Page 4: Epigenetic Switchboard
=============================================
Pathway activation scores driven by lifestyle — NO specific gene names.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

st.set_page_config(page_title="Epigenetic Switchboard — SynthOmics", page_icon="🧬", layout="wide")

from shared.theme import inject_theme, SUCCESS, WARNING, DANGER
from shared.sidebar import render_sidebar
from shared.components import (disclaimer_banner, section_header,
                                explanation_panel, risk_meter)
from engines.scoring import pathway_scores, PATHWAYS

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 🧬 Epigenetic Switchboard")
st.caption(
    "Your daily habits can influence which biological defence pathways stay "
    "'switched on'. This board shows illustrative activation scores."
)
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Compute
# ═══════════════════════════════════════════════════════════════════════════

scores = pathway_scores(
    st.session_state.sleep_hours,
    st.session_state.sleep_consistency,
    st.session_state.exercise_minutes,
    st.session_state.diet_quality,
    st.session_state.stress_level,
    st.session_state.smoking,
    st.session_state.antibiotics_recent,
    st.session_state.mind_body_practice,
)

# ═══════════════════════════════════════════════════════════════════════════
#  Switchboard grid
# ═══════════════════════════════════════════════════════════════════════════

section_header("Pathway Activation Board",
               "Activation score 0-100 (higher = more active / protective)")

# Two columns of 4 pathways
for row_start in range(0, len(PATHWAYS), 2):
    cols = st.columns(2)
    for col_idx, pw_idx in enumerate(range(row_start, min(row_start + 2, len(PATHWAYS)))):
        icon, name, desc = PATHWAYS[pw_idx]
        score = scores[name]

        # Colour logic
        if score >= 70:
            status = "🟢 Active"
            bar_color = SUCCESS
            bg_border = f"rgba(34,197,94,0.3)"
        elif score >= 40:
            status = "🟡 Partial"
            bar_color = WARNING
            bg_border = f"rgba(245,158,11,0.3)"
        else:
            status = "🔴 Low"
            bar_color = DANGER
            bg_border = f"rgba(239,68,68,0.3)"

        with cols[col_idx]:
            st.markdown(
                f"""
                <div style="background:rgba(30,30,60,0.85); border:1px solid {bg_border};
                            border-radius:12px; padding:16px 20px; margin-bottom:12px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.4rem;">{icon}</span>
                        <span style="color:{bar_color}; font-weight:700; font-size:0.85rem;">{status}</span>
                    </div>
                    <div style="color:#e2e8f0; font-weight:700; font-size:1.05rem; margin:6px 0 2px 0;">
                        {name}
                    </div>
                    <div style="color:#94a3b8; font-size:0.82rem; margin-bottom:10px;">
                        {desc}
                    </div>
                    <div style="background:rgba(15,15,35,0.6); border-radius:8px; height:14px;
                                overflow:hidden; position:relative;">
                        <div style="width:{score:.0f}%; height:100%; border-radius:8px;
                                    background:linear-gradient(90deg, {bar_color}88, {bar_color});
                                    transition: width 0.4s ease;"></div>
                    </div>
                    <div style="color:#94a3b8; font-size:0.78rem; margin-top:4px; text-align:right;">
                        Activation: {score:.0f}/100
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ═══════════════════════════════════════════════════════════════════════════
#  Summary radar
# ═══════════════════════════════════════════════════════════════════════════

section_header("Pathway Radar", "All eight pathways at a glance")

labels = list(scores.keys())
values = list(scores.values())
N = len(labels)
angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
values_plot = values + [values[0]]
angles_plot = angles + [angles[0]]

fig, ax = plt.subplots(figsize=(5.5, 5.5), subplot_kw=dict(polar=True))
fig.patch.set_facecolor("#0f0f23")
ax.set_facecolor("#0f0f23")

ax.plot(angles_plot, values_plot, "o-", linewidth=2, color="#a78bfa")
ax.fill(angles_plot, values_plot, alpha=0.15, color="#a78bfa")

# Colour each spoke label by score
short_labels = [n.split()[0] + "\n" + " ".join(n.split()[1:]) for n in labels]
ax.set_xticks(angles)
ax.set_xticklabels(short_labels, color="#e2e8f0", fontsize=8, ha="center")
ax.set_ylim(0, 100)
ax.set_yticks([25, 50, 75, 100])
ax.set_yticklabels(["25", "50", "75", "100"], color="#64748b", fontsize=7)
ax.spines["polar"].set_color("#334155")
ax.grid(color="#334155", alpha=0.4)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

# ── Lifestyle levers ──────────────────────────────────────────────────────
section_header("🔑 Key Lifestyle Connections")
st.markdown("""
<div class="explanation-panel">
<b>Sleep & Consistency</b> strongly influence <em>Circadian Regulation</em> and <em>DNA Repair</em>.<br>
<b>Exercise</b> boosts <em>Metabolic Regulation</em>, <em>Oxidative Stress Defence</em>, and <em>Neuroplasticity</em>.<br>
<b>Diet quality</b> supports <em>Gut Barrier Integrity</em>, <em>Inflammation Balance</em>, and <em>Metabolic Regulation</em>.<br>
<b>Stress reduction</b> improves <em>Neuroplasticity</em>, <em>Immune Readiness</em>, and <em>Inflammation Balance</em>.<br>
<b>Mind–Body Practice</b> (meditation / breathwork) further supports <em>Neuroplasticity</em>, <em>Inflammation Balance</em>, <em>Immune Readiness</em>, and <em>Circadian Regulation</em>.<br>
<b>Avoiding smoking</b> protects <em>DNA Repair</em> and <em>Oxidative Stress Defence</em>.<br>
</div>
""", unsafe_allow_html=True)

# ── Education ──────────────────────────────────────────────────────────────
# ── Scientific Context ─────────────────────────────────────────────────────
st.markdown("---")
with st.expander("🔬 Evidence (Selected Papers)"):
    st.markdown("""
    **10) Alegría-Torres et al 2011 Epigenomics** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3752894/)
    *Review explaining how lifestyle factors can alter epigenetic marks and gene expression relevant to disease risk.*

    **11) Ostaiza-Cardenas et al 2025 Frontiers in Nutrition** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12408607/)
    *Systematic review summarizing evidence that diet, exercise, and mindfulness are associated with epigenetic changes linked to inflammation, metabolism, and aging.*
    """)

with st.expander("🧮 How is this computed?"):
    st.markdown("""
    **Educational Simulation**
    This module computes 'Pathway Activation Scores' (0–100) based on lifestyle inputs.
    It illustrates how habits might influence broad biological defense systems like
    'DNA Repair' or 'Inflammation Balance'.
    
    **It does NOT use specific gene methylation data.**
    
    For full formulas and methodology, see:
    👉 **[Scoring & References](/Scoring_and_References)**
    """)
