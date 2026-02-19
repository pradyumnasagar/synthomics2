"""
SynthOmics — Page 5: Genome Music
===================================
Thin wrapper around the existing genome_sonics library.
Lets users enter/paste a DNA sequence and hear it as deterministic music + art.
"""

import io
import base64
import streamlit as st
import numpy as np

st.set_page_config(page_title="Genome Music — SynthOmics", page_icon="🎵", layout="wide")

from shared.theme import inject_theme
from shared.sidebar import render_sidebar
from shared.components import (disclaimer_banner, section_header,
                                explanation_panel, metric_card)

inject_theme()
render_sidebar()

# ── Lazy-import genome_sonics (keep page fast if module not present) ──────
try:
    from genome_sonics.music import generate_music, save_music, get_mapping_legend, TIMBRE_PROFILES
    from genome_sonics.art import generate_heatmap_walk_art, generate_chaos_art, generate_codon_mosaic, ART_STYLES
    from genome_sonics.stats import get_sequence_stats
    from genome_sonics.io import validate_sequence, get_demo_list, load_demo_sequence
    _GS_AVAILABLE = True
except ImportError:
    _GS_AVAILABLE = False

# ═══════════════════════════════════════════════════════════════════════════
#  Header
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("# 🎵 Genome Music")
st.caption("Turn a DNA sequence into deterministic Sargam-based music and generative visual art.")
disclaimer_banner()

if not _GS_AVAILABLE:
    st.error(
        "⚠️ The **genome_sonics** library was not found. "
        "Please ensure the `genome_sonics/` folder is in the project root.",
        icon="📦",
    )
    st.stop()

# ═══════════════════════════════════════════════════════════════════════════
#  Sequence input
# ═══════════════════════════════════════════════════════════════════════════

section_header("🧪 DNA Sequence Input", "Paste a sequence or pick a demo")

input_tab, demo_tab = st.tabs(["✏️ Paste / Type", "📦 Demo Sequences"])

with demo_tab:
    demos = get_demo_list()
    if demos:
        demo_names = [d["name"] for d in demos]
        selected_demo = st.selectbox("Choose a demo sequence", demo_names)
        if st.button("Load Demo", key="load_demo", use_container_width=True):
            result = load_demo_sequence(selected_demo)
            if result:
                header, seq = result
                st.session_state["gm_sequence"] = seq
                st.session_state["gm_seq_name"] = header
                st.rerun()
    else:
        st.info("No demo sequence files found. Use the Paste tab instead.")

with input_tab:
    default_seq = st.session_state.get("gm_sequence", "ATGCGATCGATCGATCGATCGATCG" * 20)
    raw = st.text_area(
        "DNA sequence (A/T/G/C)",
        value=default_seq,
        height=120,
        help="Paste a raw DNA sequence or FASTA. Min ~50 bases for interesting music.",
    )
    if raw:
        # Strip FASTA header if present
        lines = raw.strip().split("\n")
        if lines[0].startswith(">"):
            seq_name = lines[0][1:].strip()
            raw_seq = "".join(lines[1:])
        else:
            seq_name = "User Sequence"
            raw_seq = "".join(lines)
        valid, cleaned, err = validate_sequence(raw_seq)
        if not valid:
            st.error(f"Invalid sequence: {err}")
            st.stop()
        st.session_state["gm_sequence"] = cleaned
        st.session_state["gm_seq_name"] = seq_name

seq = st.session_state.get("gm_sequence", "")
seq_name = st.session_state.get("gm_seq_name", "Sequence")

if len(seq) < 20:
    st.info("Enter at least 20 bases to generate music.")
    st.stop()

# ═══════════════════════════════════════════════════════════════════════════
#  Settings
# ═══════════════════════════════════════════════════════════════════════════

section_header("⚙️ Sonification Settings")

set_cols = st.columns(3)
with set_cols[0]:
    t_opt = list(TIMBRE_PROFILES.keys())
    t_ix = t_opt.index('synth') if 'synth' in t_opt else 0
    timbre = st.selectbox("Instrument / Timbre",
                          t_opt,
                          index=t_ix)
with set_cols[1]:
    art_style = st.selectbox("Art Style",
                             list(ART_STYLES.keys()),
                             format_func=lambda k: ART_STYLES[k]["name"])
with set_cols[2]:
    drone = st.checkbox("Enable drone / backing", value=True)

# ═══════════════════════════════════════════════════════════════════════════
#  Generate
# ═══════════════════════════════════════════════════════════════════════════

if st.button("🎶 Generate Music & Art", type="primary", use_container_width=True):
    with st.spinner("Synthesising audio…"):
        stats = get_sequence_stats(seq)
        gc = stats["gc_content"]
        entropy = stats["entropy"]

        audio, notes = generate_music(
            seq, timbre=timbre, drone_enabled=drone,
        )
        st.session_state["gm_audio"] = audio
        st.session_state["gm_stats"] = stats
        st.session_state["gm_notes"] = notes

    with st.spinner("Generating artwork…"):
        art_func = ART_STYLES[art_style]["function"]
        artwork = art_func(seq)
        st.session_state["gm_artwork"] = artwork

    st.success("Done! Scroll down to listen and view.")

# ═══════════════════════════════════════════════════════════════════════════
#  Results
# ═══════════════════════════════════════════════════════════════════════════

if "gm_audio" in st.session_state:
    section_header("🔊 Your Genome Music")

    audio = st.session_state["gm_audio"]
    stats = st.session_state.get("gm_stats", {})

    # WAV bytes for audio player
    buf = io.BytesIO()
    import wave
    pcm = (audio * 32767).astype(np.int16)
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(44100)
        wf.writeframes(pcm.tobytes())
    buf.seek(0)

    st.audio(buf, format="audio/wav")

    # Stats cards
    s_cols = st.columns(4)
    with s_cols[0]:
        metric_card("Length", f"{stats.get('length', len(seq)):,} bp", icon="📏")
    with s_cols[1]:
        metric_card("GC Content", f"{stats.get('gc_content', 0):.1f}%", icon="🧪")
    with s_cols[2]:
        metric_card("Entropy", f"{stats.get('entropy', 0):.3f}", icon="📊")
    with s_cols[3]:
        dur = len(audio) / 44100
        metric_card("Duration", f"{dur:.1f}s", icon="⏱️")

if "gm_artwork" in st.session_state:
    section_header("🎨 Generative Artwork")
    st.image(st.session_state["gm_artwork"], use_container_width=True,
             caption=f"Art style: {art_style} — {seq_name}")

# ── Download ────────────────────────────────────────────────────────────────
if "gm_audio" in st.session_state:
    st.divider()
    dl_cols = st.columns(2)
    with dl_cols[0]:
        buf.seek(0)
        st.download_button("⬇️ Download WAV", data=buf,
                           file_name=f"genome_music_{seq_name[:20]}.wav",
                           mime="audio/wav", use_container_width=True)
    with dl_cols[1]:
        if "gm_artwork" in st.session_state:
            img_buf = io.BytesIO()
            st.session_state["gm_artwork"].save(img_buf, format="PNG")
            img_buf.seek(0)
            st.download_button("⬇️ Download Artwork", data=img_buf,
                               file_name=f"genome_art_{seq_name[:20]}.png",
                               mime="image/png", use_container_width=True)

# ── Education ──────────────────────────────────────────────────────────────
explanation_panel(
    "How does DNA become music?",
    "Each nucleotide (A, T, G, C) is mapped to a Sargam note (Sa, Re, Ga, Ma) "
    "using a chemical-similarity scheme. Odd and even occurrences toggle between "
    "octaves, creating rhythmic variation. The GC content modulates tempo, and "
    "Shannon entropy controls note density and dynamics.<br><br>"
    "The result is <b>deterministic</b>: the same sequence always produces the "
    "same music. Different sequences produce different melodies — a unique "
    "'sonic fingerprint' of the DNA.",
)

explanation_panel(
    "Sargam mapping legend",
    """
    <table style="color:#e2e8f0; width:100%; border-collapse:collapse;">
    <tr><th style="text-align:left; padding:4px; border-bottom:1px solid #334155;">Nucleotide</th>
        <th style="text-align:left; padding:4px; border-bottom:1px solid #334155;">Sargam (odd)</th>
        <th style="text-align:left; padding:4px; border-bottom:1px solid #334155;">Sargam (even)</th></tr>
    <tr><td style="padding:4px;">G (Guanine)</td><td style="padding:4px;">Sa</td><td style="padding:4px;">Sa'</td></tr>
    <tr><td style="padding:4px;">A (Adenine)</td><td style="padding:4px;">Re</td><td style="padding:4px;">Re'</td></tr>
    <tr><td style="padding:4px;">T (Thymine)</td><td style="padding:4px;">Ga</td><td style="padding:4px;">Ga'</td></tr>
    <tr><td style="padding:4px;">C (Cytosine)</td><td style="padding:4px;">Ma</td><td style="padding:4px;">Ma'</td></tr>
    </table>
    """,
)
