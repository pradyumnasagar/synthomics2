"""
SynthOmics — Page 3: Microbiome Garden
========================================
Metaphorical gut-microbiome simulator with garden imagery.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

st.set_page_config(page_title="Microbiome Garden — SynthOmics", page_icon="🌱", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import (disclaimer_banner, section_header,
                                explanation_panel, metric_card, risk_meter)
from engines.scoring import (microbiome_composition, microbiome_diversity_index,
                              phyla_distribution, ILLUSTRATIVE_PHYLA)

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 🌱 Microbiome Garden")
st.caption("A metaphorical view of the microbial ecosystem living inside your gut.")
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Compute
# ═══════════════════════════════════════════════════════════════════════════

comp = microbiome_composition(
    st.session_state.diet_quality,
    st.session_state.exercise_minutes,
    st.session_state.stress_level,
    st.session_state.smoking,
    st.session_state.antibiotics_recent,
    st.session_state.mind_body_practice,
)
diversity = microbiome_diversity_index(comp)
phyla = phyla_distribution(st.session_state.diet_quality,
                           st.session_state.antibiotics_recent)

# ═══════════════════════════════════════════════════════════════════════════
#  Garden metaphor + diversity gauge
# ═══════════════════════════════════════════════════════════════════════════

section_header("Your Gut Garden at a Glance",
               "Beneficial bacteria = 🌸 flowers · Opportunistic = 🌾 weeds · Neutral = 🌿 ferns")

g_cols = st.columns(4)
with g_cols[0]:
    b_pct = comp["Beneficial"] * 100
    metric_card("Beneficial", f"{b_pct:.0f}%", icon="🌸", color="#22c55e")
with g_cols[1]:
    o_pct = comp["Opportunistic"] * 100
    metric_card("Opportunistic", f"{o_pct:.0f}%", icon="🌾", color="#f59e0b")
with g_cols[2]:
    n_pct = comp["Neutral / Commensal"] * 100
    metric_card("Neutral", f"{n_pct:.0f}%", icon="🌿", color="#94a3b8")
with g_cols[3]:
    metric_card("Diversity Index", f"{diversity:.0f}",
                icon="🌈",
                delta="+diverse" if diversity >= 65 else "-low diversity")

# ── Visual garden ───────────────────────────────────────────────────────────
section_header("Garden Visualization",
               "Each icon represents ~2% of the community")

def _garden_row(emoji, pct, label):
    count = max(1, int(pct / 2))
    icons = emoji * count
    return f"<span title='{label} ({pct:.0f}%)'>{icons}</span>"

garden_html = (
    '<div style="background:rgba(30,30,60,0.7); padding:20px; border-radius:12px; '
    'font-size:1.4rem; line-height:2; text-align:center;">'
    + _garden_row("🌸", comp["Beneficial"] * 100, "Beneficial")
    + "&nbsp;&nbsp;"
    + _garden_row("🌾", comp["Opportunistic"] * 100, "Opportunistic")
    + "&nbsp;&nbsp;"
    + _garden_row("🌿", comp["Neutral / Commensal"] * 100, "Neutral")
    + "</div>"
)
st.markdown(garden_html, unsafe_allow_html=True)

if st.session_state.antibiotics_recent:
    st.warning(
        "⚠️ **Recent antibiotics detected.** Antibiotics can temporarily reduce microbial "
        "diversity and beneficial bacteria, allowing opportunistic species to expand. "
        "Recovery may take weeks to months.", icon="💊")

# ═══════════════════════════════════════════════════════════════════════════
#  Illustrative phyla breakdown
# ═══════════════════════════════════════════════════════════════════════════

section_header("Illustrative Phyla Distribution",
               "These are simplified, educational estimates — NOT a real stool-test result")

chart_col, table_col = st.columns([1.2, 1])

with chart_col:
    fig, ax = plt.subplots(figsize=(6, 4))
    fig.patch.set_facecolor("#0f0f23")
    ax.set_facecolor("#0f0f23")

    names = list(phyla.keys())
    vals = [phyla[n] * 100 for n in names]
    colors = ["#22c55e", "#3b82f6", "#06b6d4", "#f59e0b", "#94a3b8", "#ef4444"]

    bars = ax.barh(names, vals, color=colors, edgecolor="#1e1e3c", height=0.6)
    ax.set_xlim(0, max(vals) * 1.25)
    ax.set_xlabel("Relative abundance (%)", color="#94a3b8", fontsize=9)
    ax.tick_params(colors="#e2e8f0", labelsize=9)
    for spine in ax.spines.values():
        spine.set_color("#334155")
    ax.invert_yaxis()

    for bar, val in zip(bars, vals):
        ax.text(bar.get_width() + 0.8, bar.get_y() + bar.get_height() / 2,
                f"{val:.1f}%", va="center", color="#e2e8f0", fontsize=9)

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with table_col:
    for name, (category, desc) in ILLUSTRATIVE_PHYLA.items():
        cat_color = {"Beneficial": "#22c55e", "Opportunistic": "#f59e0b"}.get(category, "#94a3b8")
        st.markdown(
            f'<div style="margin-bottom:8px;">'
            f'<span style="color:#e2e8f0; font-weight:700;">{name}</span> '
            f'<span style="color:{cat_color}; font-size:0.8rem;">({category})</span><br>'
            f'<span style="color:#94a3b8; font-size:0.82rem;">{desc}</span></div>',
            unsafe_allow_html=True)

# ── Diversity gauge ─────────────────────────────────────────────────────────
section_header("Diversity Score", "Higher diversity is generally associated with resilience")
risk_meter("Microbial Diversity (inverted risk)", 100 - diversity)

# ── Education ───────────────────────────────────────────────────────────────
# ── Scientific Context ─────────────────────────────────────────────────────
st.markdown("---")
with st.expander("🔬 Evidence (Selected Papers)"):
    st.markdown("""
    **7) Gut microbiota and sleep review 2024 PMCID PMC11260001** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11260001/)
    *Review describing bidirectional links between sleep/circadian disruption and gut microbiota via gut-brain and immune mechanisms.*

    **8) Belkaid & Hand 2014 Cell** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4056765/)
    *Foundational review explaining how microbiota shape immune development and inflammatory regulation.*

    **9) Microbiome–immune interplay review 2021 PMCID PMC8001875** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8001875/)
    *Review summarizing mechanisms by which gut microbes influence innate/adaptive immunity and systemic inflammation.*
    """)

with st.expander("🧮 How is this computed?"):
    st.markdown("""
    **Educational Simulation**
    The garden acts as a metaphor. 'Beneficial', 'Opportunistic', and 'Neutral' proportions
    are derived from diet quality, stress, exercise, and antibiotic use.
    
    *Diversity Index* is calculated using the Shannon entropy of these illustrative proportions.
    
    For full formulas and methodology, see:
    👉 **[Scoring & References](/Scoring_and_References)**
    
    *Disclaimer: Real microbiome profiling requires laboratory sequencing.*
    """)
