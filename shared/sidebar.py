"""
SynthOmics — Shared Sidebar
============================
Renders the lifestyle-profile sidebar on every page.
"""

import streamlit as st

# ── Demo profile presets ────────────────────────────────────────────────────
PROFILES = {
    "🌿 Healthy Lifestyle": dict(
        sleep_hours=8, sleep_consistency=9, exercise_minutes=45,
        diet_quality=9, stress_level=2, smoking=0, antibiotics_recent=False,
        mind_body_practice=8,
    ),
    "🌙 Shift Worker": dict(
        sleep_hours=5, sleep_consistency=3, exercise_minutes=10,
        diet_quality=5, stress_level=7, smoking=3, antibiotics_recent=False,
        mind_body_practice=2,
    ),
    "📚 High Stress Student": dict(
        sleep_hours=5, sleep_consistency=4, exercise_minutes=5,
        diet_quality=4, stress_level=9, smoking=1, antibiotics_recent=False,
        mind_body_practice=1,
    ),
    "🍔 Poor Diet Urban": dict(
        sleep_hours=6, sleep_consistency=5, exercise_minutes=8,
        diet_quality=2, stress_level=7, smoking=5, antibiotics_recent=True,
        mind_body_practice=0,
    ),
}

# ── Defaults ────────────────────────────────────────────────────────────────
DEFAULTS = PROFILES["🌿 Healthy Lifestyle"]


def _init_state():
    """Ensure all lifestyle keys exist in session_state."""
    for k, v in DEFAULTS.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _apply_profile(name: str):
    """Overwrite slider values from a named profile."""
    for k, v in PROFILES[name].items():
        st.session_state[k] = v


def render_sidebar():
    """Draw the lifestyle sidebar and return nothing (values live in session_state)."""
    _init_state()

    with st.sidebar:
        st.markdown("## 🧬 Lifestyle Profile")
        st.caption("Adjust your daily habits — every page reacts in real-time.")

        # ── Demo profiles ───────────────────────────────────────────────
        st.markdown("#### Quick Profiles")
        cols = st.columns(2)
        for idx, name in enumerate(PROFILES):
            with cols[idx % 2]:
                if st.button(name, key=f"prof_{idx}", use_container_width=True):
                    _apply_profile(name)
                    st.rerun()

        st.divider()

        # ── Sliders ────────────────────────────────────────────────────
        st.markdown("#### 😴 Sleep")
        st.session_state.sleep_hours = st.slider(
            "Hours of sleep", 4, 9,
            value=st.session_state.sleep_hours, key="_sl_hrs",
        )
        st.session_state.sleep_consistency = st.slider(
            "Sleep consistency", 0, 10,
            value=st.session_state.sleep_consistency, key="_sl_con",
            help="0 = chaotic schedule, 10 = perfectly regular",
        )

        st.markdown("#### 🏃 Exercise")
        st.session_state.exercise_minutes = st.slider(
            "Daily exercise (min)", 0, 60,
            value=st.session_state.exercise_minutes, key="_ex_min",
        )

        st.markdown("#### 🥗 Diet")
        st.session_state.diet_quality = st.slider(
            "Diet quality", 0, 10,
            value=st.session_state.diet_quality, key="_dq",
            help="0 = processed junk, 10 = balanced whole-foods",
        )

        st.markdown("#### 🧠 Stress")
        st.session_state.stress_level = st.slider(
            "Perceived stress", 0, 10,
            value=st.session_state.stress_level, key="_str",
        )

        st.markdown("#### 🧘 Mind–Body Practice")
        st.session_state.mind_body_practice = st.slider(
            "Meditation / Breathwork", 0, 10,
            value=st.session_state.mind_body_practice, key="_mbp",
            help="0 = none, 10 = daily consistent practice (e.g. meditation, yoga, Sudarshan Kriya)",
        )

        st.markdown("#### 🚬 Smoking")
        st.session_state.smoking = st.slider(
            "Smoking / tobacco exposure", 0, 10,
            value=st.session_state.smoking, key="_smk",
            help="0 = none, 10 = heavy daily smoker",
        )

        st.markdown("#### 💊 Antibiotics")
        st.session_state.antibiotics_recent = st.checkbox(
            "Recent antibiotic course (past 3 months)",
            value=st.session_state.antibiotics_recent, key="_abx",
        )

        st.divider()
        st.caption("ℹ️ These values are shared across all pages.")
