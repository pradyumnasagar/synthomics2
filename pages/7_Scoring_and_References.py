"""
SynthOmics — Page 7: Scoring & Scientific References
====================================================
Detailed breakdown of how scores are computed (educational simulation)
and the selected peer-reviewed literature informing the model.
"""

import streamlit as st

st.set_page_config(page_title="Scoring & References — SynthOmics", page_icon="📚", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import disclaimer_banner, section_header, explanation_panel

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 📚 Scoring Methodology & References")
st.caption(" Transparency on how this educational simulator works + scientific sources.")
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Scoring Methodology
# ═══════════════════════════════════════════════════════════════════════════

section_header("🧮 How SynthOmics Computes Scores")

st.markdown("""
<div class="explanation-panel">
<h4 style="color:#00d4ff; margin-top:0;">Educational Heuristics, Not Clinical Models</h4>
<p>
Scores are derived from evidence-informed heuristic models designed for education and exploration.
They illustrate direction and magnitude of lifestyle effects reported in scientific literature
but are not clinical measurements or medical predictions.
</p>

<p>
This simulator uses a <b>deterministic scoring engine</b>. It does not use machine learning
or individual medical data. Instead, it uses a <b>weighted-index approach</b> based on
general public health associations.
</p>

<p><b>General Algorithm:</b></p>
<ol style="color:#e2e8f0; line-height:1.6;">
  <li><b>Input Normalisation:</b> All lifestyle inputs (sleep, diet, stress, etc.) are converted
      to a 0–1 scale (where 1 is optimal). For example, <em>Sleep Consistency</em> (0–10) becomes 0.0–1.0.</li>
  <li><b>Weighted Sums:</b> Each output score is a weighted sum of these normalised inputs.
      <br><em>Score = w<sub>1</sub>(Sleep) + w<sub>2</sub>(Diet) + ... + w<sub>n</sub>(Stress)</em></li>
  <li><b>Clamping:</b> Final scores are scaled to 0–100 and clamped.</li>
</ol>
</div>
""", unsafe_allow_html=True)

st.markdown("### Module-Specific Formulas")

with st.expander("1. Future You (Health Dimensions)"):
    st.markdown("""
    **Inputs:** Sleep Duration, Consistency, Exercise, Diet, Stress, Smoking, Mind-Body.
    
    The six dimensions use different weightings:
    - **Heart:** Heavy weight on *Exercise* and *Diet*.
    - **Brain:** Heavy weight on *Sleep* and *Stress*.
    - **Immunity:** Balanced weight on *Diet*, *Sleep*, *Stress*, *Mind-Body*.
    - **Energy:** Driven by *Sleep*, *Exercise*, and *Diet*.
    
    *Biological Age Offset* is derived from the average of these six scores relative to a baseline.
    """)

with st.expander("2. Circadian Clock"):
    st.markdown("""
    **Inputs:** Sleep Hours, Sleep Consistency, Mind-Body Practice.
    
    Visual curves are generated using mathematical functions (Gaussian/Sine waves):
    - **Melatonin:** Peak timing shifts with consistency; amplitude degrades with irregular sleep.
    - **Cortisol:** Peak timing shifts; amplitude smooths (lowers) with Mind-Body practice.
    - **Growth Hormone:** Amplitude depends on total sleep duration.
    """)

with st.expander("3. Microbiome Garden"):
    st.markdown("""
    **Inputs:** Diet Quality, Antibiotics, Stress, Exercise, Mind-Body.
    
    Simulates three categories:
    - **Beneficial:** Increases with Diet, Exercise, and Mind-Body.
    - **Opportunistic:** Increases with Stress, Poor Diet, Antibiotics.
    - **Neutral:** Remainder.
    
    *Diversity Index* is calculated using the Shannon entropy of these proportions.
    """)

with st.expander("4. Epigenetic Switchboard"):
    st.markdown("""
    **Inputs:** All lifestyle factors.
    
    Calculates **Pathway Activation Scores (0–100)** for systems like:
    - *DNA Repair* (Sleep + Smoking focus)
    - *Inflammation Balance* (Diet + Stress + Mind-Body)
    - *Neuroplasticity* (Exercise + Stress + Mind-Body)
    
    **Note:** These are illustrative pathway scores, NOT gene-specific methylation percentages.
    """)

# ═══════════════════════════════════════════════════════════════════════════
#  Scientific References
# ═══════════════════════════════════════════════════════════════════════════

section_header("🔬 Scientific Background", "Selected peer-reviewed literature informing the model")

refs = [
    {
        "citation": "1) Black & Slavich 2016 Annals NYAS",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4940234/",
        "summary": "Systematic review of RCTs reporting mindfulness-related changes in inflammation markers, immune measures, and stress/aging biology."
    },
    {
        "citation": "2) Psychosomatic Medicine 2021 HRV meta-analysis",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8243562/",
        "summary": "Meta-analysis finding meditation-based interventions are associated with changes in vagally mediated HRV, a marker of autonomic regulation."
    },
    {
        "citation": "3) Fincham et al 2023 Scientific Reports breathwork meta-analysis",
        "link": "https://www.nature.com/articles/s41598-022-27247-y",
        "summary": "Meta-analysis of RCTs showing breathwork can reduce perceived stress and improve mental health outcomes."
    },
    {
        "citation": "4) Wu et al 2022 J Clin Sleep Med umbrella review",
        "link": "https://doi.org/10.5664/jcsm.9642",
        "summary": "Umbrella review linking shift work (circadian disruption proxy) with cardiometabolic risks including MI and diabetes."
    },
    {
        "citation": "5) Kecklund & Axelsson 2016 BMJ",
        "link": "https://doi.org/10.1136/bmj.i5210",
        "summary": "Review describing how circadian misalignment and insufficient sleep relate to health outcomes via metabolic, hormonal, and sleep pathways."
    },
    {
        "citation": "6) Shift work health consequences review PMCID PMC5647832",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5647832/",
        "summary": "Review detailing how circadian disruption and sleep displacement contribute to metabolic and cardiovascular outcomes."
    },
    {
        "citation": "7) Gut microbiota and sleep review 2024 PMCID PMC11260001",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11260001/",
        "summary": "Review describing bidirectional links between sleep/circadian disruption and gut microbiota via gut-brain and immune mechanisms."
    },
    {
        "citation": "8) Belkaid & Hand 2014 Cell",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4056765/",
        "summary": "Foundational review explaining how microbiota shape immune development and inflammatory regulation."
    },
    {
        "citation": "9) Microbiome–immune interplay review 2021 PMCID PMC8001875",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8001875/",
        "summary": "Review summarizing mechanisms by which gut microbes influence innate/adaptive immunity and systemic inflammation."
    },
    {
        "citation": "10) Alegría-Torres et al 2011 Epigenomics",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3752894/",
        "summary": "Review explaining how lifestyle factors can alter epigenetic marks and gene expression relevant to disease risk."
    },
    {
        "citation": "11) Ostaiza-Cardenas et al 2025 Frontiers in Nutrition",
        "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12408607/",
        "summary": "Systematic review summarizing evidence that diet, exercise, and mindfulness are associated with epigenetic changes linked to inflammation, metabolism, and aging."
    },
]

for ref in refs:
    st.markdown(
        f"""
        <div style="background:rgba(30,30,60,0.5); padding:10px 14px;
                    border-radius:6px; margin-bottom:10px; border-left:3px solid #00d4ff;">
            <div style="font-weight:700; color:#e2e8f0;">
                <a href="{ref['link']}" target="_blank" style="color:#00d4ff; text-decoration:none;">
                    {ref['citation']} 🔗
                </a>
            </div>
            <div style="color:#94a3b8; font-size:0.9rem; margin-top:4px;">
                {ref['summary']}
            </div>
        </div>
        """, unsafe_allow_html=True
    )

st.divider()
st.caption("Disclaimer: These references provided for educational context on the biological mechanisms simulated.")
