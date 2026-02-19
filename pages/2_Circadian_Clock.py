"""
SynthOmics — Page 2: Circadian Clock
======================================
24-hour polar clock showing melatonin, cortisol, growth hormone curves.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

st.set_page_config(page_title="Circadian Clock — SynthOmics", page_icon="🕐", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import (disclaimer_banner, section_header,
                                explanation_panel, metric_card)
from engines.scoring import circadian_curves

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 🕐 Circadian Clock")
st.caption("Your 24-hour biological rhythms — driven by sleep, consistency, and exercise timing.")
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Compute curves
# ═══════════════════════════════════════════════════════════════════════════

t, melatonin, cortisol, growth, sleep_mask = circadian_curves(
    st.session_state.sleep_hours,
    st.session_state.sleep_consistency,
    st.session_state.exercise_minutes,
    st.session_state.mind_body_practice,
)

# ── Key metric cards ────────────────────────────────────────────────────────
m_cols = st.columns(4)
with m_cols[0]:
    metric_card("Sleep Window", f"{st.session_state.sleep_hours}h", icon="😴")
with m_cols[1]:
    sc = st.session_state.sleep_consistency
    metric_card("Consistency", f"{sc}/10",
                icon="📐",
                delta="+stable" if sc >= 7 else "-irregular")
with m_cols[2]:
    peak_mel = t[np.argmax(melatonin)]
    h, m = int(peak_mel), int((peak_mel % 1) * 60)
    metric_card("Melatonin Peak", f"{h:02d}:{m:02d}", icon="🌙")
with m_cols[3]:
    peak_cort = t[np.argmax(cortisol)]
    h2, m2 = int(peak_cort), int((peak_cort % 1) * 60)
    metric_card("Cortisol Peak", f"{h2:02d}:{m2:02d}", icon="☀️")

# ═══════════════════════════════════════════════════════════════════════════
#  24-hour polar plot
# ═══════════════════════════════════════════════════════════════════════════

section_header("24-Hour Hormone Rhythms",
               "Illustrative curves for melatonin, cortisol, and growth hormone")

polar_col, info_col = st.columns([1.6, 1])

with polar_col:
    theta = t / 24 * 2 * np.pi  # hours → radians

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor("#0f0f23")
    ax.set_facecolor("#0f0f23")

    # Sleep mask (shaded region)
    ax.fill_between(theta, 0, sleep_mask * 5, color="#7c3aed", alpha=0.15, label="Sleep window")

    ax.plot(theta, melatonin, color="#a78bfa", linewidth=2, label="Melatonin")
    ax.plot(theta, cortisol, color="#f59e0b", linewidth=2, label="Cortisol")
    ax.plot(theta, growth, color="#22c55e", linewidth=2, label="Growth Hormone")

    # Clock labels
    hour_labels = [f"{h:02d}:00" for h in range(0, 24, 3)]
    ax.set_xticks(np.linspace(0, 2 * np.pi, 8, endpoint=False))
    ax.set_xticklabels(hour_labels, color="#e2e8f0", fontsize=9)
    ax.set_ylim(0, 1.1)
    ax.set_yticks([])
    ax.spines["polar"].set_color("#334155")
    ax.grid(color="#334155", alpha=0.4)

    legend = ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.15),
                       fontsize=9, framealpha=0.3)
    for text in legend.get_texts():
        text.set_color("#e2e8f0")

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with info_col:
    explanation_panel("Melatonin", 
        "The 'darkness hormone' peaks during the night and promotes sleep onset. "
        "Its amplitude depends on sleep regularity and duration. "
        "Poor consistency flattens and shifts the curve.", expanded=True)
    explanation_panel("Cortisol",
        "The 'wake-up hormone' surges in the morning (cortisol awakening response). "
        "Chronic stress can flatten the natural curve, reducing morning alertness.")
    explanation_panel("Growth Hormone",
        "Released in pulses during deep (slow-wave) sleep, especially in the first "
        "sleep cycle. Short sleep windows reduce total GH output.")

# ═══════════════════════════════════════════════════════════════════════════
#  Linear 24h chart
# ═══════════════════════════════════════════════════════════════════════════

section_header("Linear Timeline View", "Same data, unrolled for easier reading")

fig2, ax2 = plt.subplots(figsize=(10, 3.2))
fig2.patch.set_facecolor("#0f0f23")
ax2.set_facecolor("#0f0f23")

ax2.fill_between(t, 0, sleep_mask, color="#7c3aed", alpha=0.2, label="Sleep window")
ax2.plot(t, melatonin, color="#a78bfa", linewidth=2, label="Melatonin")
ax2.plot(t, cortisol, color="#f59e0b", linewidth=2, label="Cortisol")
ax2.plot(t, growth, color="#22c55e", linewidth=2, label="Growth Hormone")

ax2.set_xlim(0, 24)
ax2.set_xticks(range(0, 25, 3))
ax2.set_xticklabels([f"{h:02d}:00" for h in range(0, 25, 3)], color="#94a3b8", fontsize=9)
ax2.set_yticks([])
ax2.set_ylabel("Relative level", color="#94a3b8", fontsize=9)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.spines["bottom"].set_color("#334155")
ax2.spines["left"].set_color("#334155")
ax2.tick_params(colors="#94a3b8")

legend2 = ax2.legend(loc="upper right", fontsize=8, framealpha=0.3)
for text in legend2.get_texts():
    text.set_color("#e2e8f0")

st.pyplot(fig2, use_container_width=True)
plt.close(fig2)

# ── Shift work callout ─────────────────────────────────────────────────────
if st.session_state.sleep_consistency <= 4:
    st.warning(
        "⚠️ **Low sleep consistency detected.** Irregular sleep–wake patterns "
        "are associated with circadian misalignment, which research links to "
        "metabolic and mood disturbances. Consider anchoring your wake time.",
        icon="🌙",
    )

# ── Scientific Context ─────────────────────────────────────────────────────
st.markdown("---")
with st.expander("🔬 Evidence (Selected Papers)"):
    st.markdown("""
    **4) Wu et al 2022 J Clin Sleep Med umbrella review** — [Link](https://doi.org/10.5664/jcsm.9642)
    *Umbrella review linking shift work (circadian disruption proxy) with cardiometabolic risks including MI and diabetes.*

    **5) Kecklund & Axelsson 2016 BMJ** — [Link](https://doi.org/10.1136/bmj.i5210)
    *Review describing how circadian misalignment and insufficient sleep relate to health outcomes via metabolic, hormonal, and sleep pathways.*

    **6) Shift work health consequences review PMCID PMC5647832** — [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5647832/)
    *Review detailing how circadian disruption and sleep displacement contribute to metabolic and cardiovascular outcomes.*
    """)

with st.expander("🧮 How is this computed?"):
    st.markdown("""
    **Educational Simulation**
    Hormone curves (Melatonin, Cortisol, Growth Hormone) are generated using illustrative
    mathematical functions (Gaussian/Sine waves). Peak timing and amplitude are modulated
    by your sleep hours, consistency, and mind-body practice inputs.
    
    For full formulas and methodology, see:
    👉 **[Scoring & References](/Scoring_and_References)**
    """)
