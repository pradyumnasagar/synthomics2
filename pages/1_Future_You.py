"""
SynthOmics — Page 1: Future You
================================
Lifestyle → six health-dimension scores, radar chart, risk meters, recommendations.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

st.set_page_config(page_title="Future You — SynthOmics", page_icon="🔮", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import (disclaimer_banner, metric_card, risk_meter,
                                explanation_panel, section_header)
from engines.scoring import (compute_health_scores, biological_age_offset,
                              top_risks, recommendations)

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 🔮 Future You")
st.caption("A snapshot of how your current habits map onto six illustrative health dimensions.")
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Compute scores
# ═══════════════════════════════════════════════════════════════════════════

scores = compute_health_scores(
    sleep_hours=st.session_state.sleep_hours,
    sleep_consistency=st.session_state.sleep_consistency,
    exercise_minutes=st.session_state.exercise_minutes,
    diet_quality=st.session_state.diet_quality,
    stress_level=st.session_state.stress_level,
    smoking=st.session_state.smoking,
    antibiotics_recent=st.session_state.antibiotics_recent,
    mind_body_practice=st.session_state.mind_body_practice,
)
age_offset = biological_age_offset(scores)

# ═══════════════════════════════════════════════════════════════════════════
#  Biological age + metric cards
# ═══════════════════════════════════════════════════════════════════════════

section_header("Illustrative Biological Age Offset",
               "How your simulated habits might shift biological age (educational only).")

age_col, space, radar_col = st.columns([1, 0.1, 1.5])

with age_col:
    sign = "+" if age_offset > 0 else ""
    colour = "#ef4444" if age_offset > 0 else "#22c55e"
    st.markdown(
        f"""
        <div class="metric-card" style="border-color:{colour}44;">
            <div class="icon">🧓</div>
            <div class="title">Simulated Age Offset</div>
            <div class="value" style="color:{colour};">{sign}{age_offset} yrs</div>
            <div class="delta" style="color:#94a3b8;">
                {"Habits suggest accelerated ageing" if age_offset > 0 else "Habits suggest decelerated ageing"}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Metric cards row
    icons = {"Heart": "❤️", "Brain": "🧠", "Immunity": "🛡️",
             "Energy": "⚡", "Gut": "🌱", "Longevity": "🕰️"}
    card_cols = st.columns(3)
    for idx, (dim, score) in enumerate(scores.items()):
        with card_cols[idx % 3]:
            metric_card(dim, f"{score:.0f}", icon=icons.get(dim, "📊"))

# ═══════════════════════════════════════════════════════════════════════════
#  Radar chart
# ═══════════════════════════════════════════════════════════════════════════

with radar_col:
    section_header("Health Dimension Radar", "Higher = healthier (0-100 scale)")

    labels = list(scores.keys())
    values = list(scores.values())
    N = len(labels)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    values_plot = values + [values[0]]
    angles += [angles[0]]

    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor("#0f0f23")
    ax.set_facecolor("#0f0f23")

    ax.plot(angles, values_plot, "o-", linewidth=2, color="#00d4ff")
    ax.fill(angles, values_plot, alpha=0.18, color="#00d4ff")

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, color="#e2e8f0", fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75, 100])
    ax.set_yticklabels(["25", "50", "75", "100"], color="#64748b", fontsize=8)
    ax.spines["polar"].set_color("#334155")
    ax.grid(color="#334155", alpha=0.5)

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

# ═══════════════════════════════════════════════════════════════════════════
#  Risk meters
# ═══════════════════════════════════════════════════════════════════════════

section_header("Top Areas of Concern", "Lowest-scoring dimensions (lower score = more room for improvement)")

risks = top_risks(scores, n=3)
for dim, score in risks:
    risk_meter(f"{icons.get(dim, '')} {dim}", 100 - score)

# ═══════════════════════════════════════════════════════════════════════════
#  Recommendations
# ═══════════════════════════════════════════════════════════════════════════

section_header("💡 What Could Help?", "Small, evidence-inspired lifestyle nudges")

recs = recommendations(scores)
for icon, tip in recs:
    st.markdown(
        f"""
        <div style="background:rgba(30,30,60,0.7); border-left:4px solid #22c55e;
                    padding:10px 16px; border-radius:0 8px 8px 0; margin:6px 0;
                    color:#e2e8f0;">
            {icon} &nbsp; {tip}
        </div>
        """, unsafe_allow_html=True)

# ── Education panel ─────────────────────────────────────────────────────────
# ── Scientific Context ─────────────────────────────────────────────────────
st.markdown("---")
with st.expander("🔬 Evidence (Selected Papers)"):
    st.markdown("""
    **1) Black & Slavich 2016 Annals NYAS** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4940234/)
    *Systematic review of RCTs reporting mindfulness-related changes in inflammation markers, immune measures, and stress/aging biology.*

    **2) Psychosomatic Medicine 2021 HRV meta-analysis** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8243562/)
    *Meta-analysis finding meditation-based interventions are associated with changes in vagally mediated HRV, a marker of autonomic regulation.*

    **3) Fincham et al 2023 Scientific Reports breathwork meta-analysis** — [Link](https://www.nature.com/articles/s41598-022-27247-y)
    *Meta-analysis of RCTs showing breathwork can reduce perceived stress and improve mental health outcomes.*

    **5) Kecklund & Axelsson 2016 BMJ** — [Link](https://doi.org/10.1136/bmj.i5210)
    *Review describing how circadian misalignment and insufficient sleep relate to health outcomes via metabolic, hormonal, and sleep pathways.*

    **11) Ostaiza-Cardenas et al 2025 Frontiers in Nutrition** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12408607/)
    *Systematic review summarizing evidence that diet, exercise, and mindfulness are associated with epigenetic changes linked to inflammation, metabolism, and aging.*
    """)

with st.expander("🧮 How is this score computed?"):
    st.markdown("""
    **Educational Simulation**
    This module uses a weighted-index approach. Lifestyle inputs (Sleep, Diet, Exercise, Stress, etc.)
    are normalised to 0–1 and combined to estimate six health dimensions.
    
    For full formulas and methodology, see:
    👉 **[Scoring & References](/Scoring_and_References)**
    
    *Disclaimer: These scores are educational illustrations, not medical diagnoses.*
    """)
