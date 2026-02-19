"""
SynthOmics — Page 6: About
============================
Credits, scientific context, educational disclaimers.
"""

import streamlit as st

st.set_page_config(page_title="About — SynthOmics", page_icon="ℹ️", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import disclaimer_banner, section_header, explanation_panel

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# ℹ️ About SynthOmics")
st.caption("The Human Body Operating System Simulator — educational context and credits.")
disclaimer_banner()

# ═══════════════════════════════════════════════════════════════════════════
#  Mission
# ═══════════════════════════════════════════════════════════════════════════

section_header("🎯 Mission & Theme")

st.markdown("""
<div class="explanation-panel">
<h4 style="color:#00d4ff; margin-top:0;">Local Solutions for Global Problems in Healthcare</h4>

<p>
SynthOmics is built for <b>Science Day demonstrations</b>. It aims to make complex
biology tangible by letting anyone — regardless of background — explore how
<em>daily lifestyle choices</em> ripple through every layer of human biology.
</p>

<p>
The journey follows the biological scale:
</p>

<ol style="color:#e2e8f0;">
  <li><b>Lifestyle → Body Systems</b> (Future You)</li>
  <li><b>Body Systems → Circadian Rhythms</b> (Circadian Clock)</li>
  <li><b>Rhythms → Microbiome</b> (Microbiome Garden)</li>
  <li><b>Microbiome → Epigenetic Regulation</b> (Switchboard)</li>
  <li><b>DNA → Sound & Art</b> (Genome Music)</li>
</ol>

<p>
By making these connections <em>visible and interactive</em>, we hope to inspire
preventive-health awareness — a <b>local, zero-cost intervention</b> that can
contribute to solving global healthcare challenges.
</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  How the simulator works
# ═══════════════════════════════════════════════════════════════════════════

section_header("⚙️ How It Works")

st.markdown("""
<div class="explanation-panel">
<b>All simulations are deterministic, offline, and purely educational.</b>

<ul style="color:#e2e8f0;">
  <li>Lifestyle inputs are converted to normalised 0-1 "goodness" scores.</li>
  <li>Weighted sums produce illustrative dimension scores (0-100).</li>
  <li>Weights reflect <em>qualitative</em> directions from public-health literature,
      <b>not</b> calibrated clinical models.</li>
  <li>No machine-learning models, no external APIs, no personal data collection.</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  Scientific references
# ═══════════════════════════════════════════════════════════════════════════

section_header("📚 Scientific Inspiration")

refs = [
    ("Circadian Biology",
     "Panda, S. (2016). *Circadian physiology of metabolism.* Science, 354(6315), 1008-1015."),
    ("Gut Microbiome & Diet",
     "Sonnenburg, J. L., & Bäckhed, F. (2016). *Diet–microbiota interactions as moderators of human metabolism.* Nature, 535, 56-64."),
    ("Epigenetics & Lifestyle",
     "Feil, R., & Fraga, M. F. (2012). *Epigenetics and the environment: emerging patterns and implications.* Nature Reviews Genetics, 13, 97-109."),
    ("Exercise & Health",
     "Pedersen, B. K., & Saltin, B. (2015). *Exercise as medicine.* Scandinavian Journal of Medicine & Science in Sports, 25(S3), 1-72."),
    ("Sleep & Health",
     "Walker, M. (2017). *Why We Sleep.* Scribner. — popular science overview of sleep research."),
    ("DNA Sonification",
     "Temple, M. D. (2017). *An auditory display tool for DNA sequence analysis.* BMC Bioinformatics, 18, 221."),
]

for title, citation in refs:
    st.markdown(
        f"""
        <div style="background:rgba(30,30,60,0.7); padding:12px 16px;
                    border-radius:8px; margin-bottom:8px;">
            <span style="color:#00d4ff; font-weight:700;">{title}</span><br>
            <span style="color:#94a3b8; font-size:0.85rem;">{citation}</span>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  Mind–Body Practices
# ═══════════════════════════════════════════════════════════════════════════

section_header("🧘 Mind–Body Practices (Meditation / Breathwork)")

st.markdown("""
<div class="explanation-panel">
<p>
A growing body of research <b>explores associations</b> between regular mind–body
practices — such as meditation, yoga, and structured breathwork — and markers
of <em>stress regulation, autonomic balance, sleep quality,</em> and
<em>general wellbeing</em>.
</p>

<p>
<b>Examples of practices studied include:</b>
</p>
<ul style="color:#e2e8f0;">
  <li><b>Mindfulness meditation</b> — attention training and present-moment awareness</li>
  <li><b>Yoga</b> — combined posture, breathing, and contemplative techniques</li>
  <li><b>Sudarshan Kriya</b> — a rhythmic breathing technique studied in the context
      of stress and mood</li>
  <li><b>Progressive relaxation & body-scan</b> — somatic awareness practices</li>
</ul>

<p>
In this simulator the <b>Mind–Body Practice slider</b> provides a simplified,
<em>educational mapping</em> of consistent practice onto the same lifestyle-to-biology
pipeline used for sleep, exercise, and diet.  It is <b>not</b> a clinical
measurement and does <b>not</b> claim specific immune or epigenetic outcomes.
</p>

<p style="color:#94a3b8; font-size:0.85rem;">
<em>Reference — Pascoe, M.C., Thompson, D.R., et al. (2017).
Mindfulness mediates the physiological markers of stress. Psychoneuroendocrinology, 86, 152-168.</em>
</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  Disclaimers
# ═══════════════════════════════════════════════════════════════════════════

section_header("⚠️ Important Disclaimers")

st.markdown("""
<div style="background:rgba(239,68,68,0.1); border:1px solid rgba(239,68,68,0.3);
            border-radius:12px; padding:20px; color:#e2e8f0;">

<h4 style="color:#ef4444; margin-top:0;">🚫 This is NOT a medical device</h4>

<ul>
  <li>SynthOmics does <b>not</b> provide medical advice, diagnosis, or treatment.</li>
  <li>All scores, graphs, and visualizations are <b>illustrative educational simulations</b>.</li>
  <li>The Epigenetic Switchboard uses <b>pathway activation scores</b>, not real gene
      methylation data. No specific gene names with methylation percentages are shown.</li>
  <li>The Microbiome Garden is a <b>metaphorical model</b>. Real microbiome profiling
      requires laboratory sequencing of stool samples.</li>
  <li>No personal health data is collected, stored, or transmitted.</li>
  <li>For real health concerns, <b>consult a qualified healthcare professional</b>.</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  Credits
# ═══════════════════════════════════════════════════════════════════════════

section_header("👥 Credits")

st.markdown("""
<div class="explanation-panel">
<b>SynthOmics — The Human Body Operating System Simulator</b><br>
Built for Science Day — "Local Solutions for Global Problems in Healthcare"<br><br>

<b>Technology:</b> Python · Streamlit · Matplotlib · NumPy · SciPy<br>
<b>Genome Music Engine:</b> genome_sonics (Sargam-based DNA sonification)<br>
<b>Design:</b> Dark-mode responsive UI with gradient theming<br><br>

<em style="color:#94a3b8;">All code runs offline. No external APIs or data collection.</em>
</div>
""", unsafe_allow_html=True)

# ── Footer ──────────────────────────────────────────────────────────────────
st.divider()
st.caption(
    "SynthOmics v1.0 · Educational use only · "
    "Not a substitute for professional medical advice."
)
