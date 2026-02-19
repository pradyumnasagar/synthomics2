"""
SynthOmics — The Human Body Operating System Simulator
======================================================
Landing page  ·  streamlit run app.py
"""

import streamlit as st

st.set_page_config(
    page_title="SynthOmics — Body OS Simulator",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Shared modules ──────────────────────────────────────────────────────────
from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import disclaimer_banner

inject_theme()
render_sidebar()

# ═══════════════════════════════════════════════════════════════════════════
#  HERO SECTION
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("""
<div style="text-align:center; padding: 40px 0 10px 0;">
    <div style="font-size:3.5rem; margin-bottom:0;">🧬</div>
    <h1 style="font-size:2.8rem; margin-bottom:6px;">SynthOmics</h1>
    <p style="color:#94a3b8; font-size:1.15rem; max-width:600px; margin:auto;">
        <em>The Human Body Operating System Simulator</em><br>
        An educational journey across biological scales —<br>
        from daily habits to the music hidden in your genome.
    </p>
</div>
""", unsafe_allow_html=True)

disclaimer_banner()

# ── Theme tag ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; margin-bottom:30px;">
    <span style="background:rgba(124,58,237,0.2); color:#c084fc; padding:6px 18px;
                 border-radius:20px; font-size:0.85rem; font-weight:600;">
        🌍 Local Solutions for Global Problems in Healthcare
    </span>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
#  JOURNEY MAP
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("## 🗺️ Your Journey")
st.caption("Each module zooms deeper into biology — adjust your Lifestyle Profile in the sidebar and explore.")

PAGES = [
    ("🔮", "Future You",
     "See how your current habits project onto six health dimensions.",
     "1_Future_You"),
    ("🕐", "Circadian Clock",
     "Visualise your 24-hour hormone rhythms and sleep architecture.",
     "2_Circadian_Clock"),
    ("🌱", "Microbiome Garden",
     "Explore the garden of bacteria that lives inside you.",
     "3_Microbiome_Garden"),
    ("🧬", "Epigenetic Switchboard",
     "Watch lifestyle flick biological pathway switches ON and OFF.",
     "4_Epigenetic_Switchboard"),
    ("🎵", "Genome Music",
     "Turn a DNA sequence into deterministic Sargam-based music & art.",
     "5_Genome_Music"),
    ("ℹ️", "About",
     "Credits, scientific context, and educational disclaimers.",
     "6_About"),
    ("📚", "Scoring & References",
     "Scientific basis for the scoring logic and key references.",
     "7_Scoring_and_References"),
    ("📅", "My Timeline",
     "Track sleep, exercise, and stress over time. Import wearable data.",
     "8_My_Timeline"),
]

cols = st.columns(3)
for idx, (icon, title, desc, _page) in enumerate(PAGES):
    with cols[idx % 3]:
        st.markdown(
            f"""
            <div class="journey-card">
                <div class="card-icon">{icon}</div>
                <div class="card-title">{title}</div>
                <div class="card-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── How it works ────────────────────────────────────────────────────────────
st.markdown("## ⚙️ How It Works")
how_cols = st.columns(4)
steps = [
    ("1️⃣", "Set Your Profile", "Use the sidebar sliders to describe your daily habits."),
    ("2️⃣", "Explore Scales", "Navigate pages — each one dives deeper into biology."),
    ("3️⃣", "See Connections", "Watch how sleep, diet, and stress ripple through every layer."),
    ("4️⃣", "Learn & Reflect", "Read the science panels and think about small changes."),
]
for col, (num, heading, text) in zip(how_cols, steps):
    with col:
        st.markdown(
            f"""
            <div style="text-align:center; padding:16px;">
                <div style="font-size:2rem;">{num}</div>
                <div style="color:#e2e8f0; font-weight:700; margin:6px 0;">{heading}</div>
                <div style="color:#94a3b8; font-size:0.85rem;">{text}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── Footer ──────────────────────────────────────────────────────────────────
st.divider()
st.caption(
    "SynthOmics is a Science-Day educational tool. "
    "It does **not** provide medical advice, diagnosis, or treatment. "
    "All values are illustrative simulations."
)
