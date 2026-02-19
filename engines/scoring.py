"""
SynthOmics — Scoring Engines
==============================
Pure-Python deterministic functions that convert lifestyle slider values
into illustrative scores.  NO medical claims — all values are educational.
"""

import math
from typing import Dict


# ═══════════════════════════════════════════════════════════════════════════
#  Utility helpers
# ═══════════════════════════════════════════════════════════════════════════

def _clamp(x: float, lo: float = 0, hi: float = 100) -> float:
    return max(lo, min(hi, x))


def _inv10(v: int) -> float:
    """Invert a 0-10 slider so 10→0 (good) and 0→10 (bad)."""
    return 10 - v


# ═══════════════════════════════════════════════════════════════════════════
#  Lifestyle → composite scores  (used on Future You page)
# ═══════════════════════════════════════════════════════════════════════════

def compute_health_scores(
    sleep_hours: int,
    sleep_consistency: int,
    exercise_minutes: int,
    diet_quality: int,
    stress_level: int,
    smoking: int,
    antibiotics_recent: bool,
    mind_body_practice: int = 0,
) -> Dict[str, float]:
    """Return six 0-100 dimension scores (higher = healthier).

    Dimensions: Heart, Brain, Immunity, Energy, Gut, Longevity.
    """
    # Normalise inputs to 0-1 "goodness"
    sl = _clamp((sleep_hours - 4) / 5, 0, 1)          # 4h→0, 9h→1
    sc = sleep_consistency / 10
    ex = exercise_minutes / 60
    dq = diet_quality / 10
    mb = mind_body_practice / 10                        # 0→0, 10→1
    # Mind-body practice buffers perceived stress slightly
    stress_buffered = max(0, stress_level - mind_body_practice * 0.2)
    st_ = 1 - stress_buffered / 10                      # invert
    sm = 1 - smoking / 10                                # invert
    ab = 0.0 if antibiotics_recent else 1.0

    heart = _clamp((0.25 * ex + 0.18 * dq + 0.14 * sm + 0.14 * st_ + 0.14 * sl + 0.09 * sc + 0.06 * mb) * 100)
    brain = _clamp((0.22 * sl + 0.17 * sc + 0.18 * st_ + 0.13 * ex + 0.08 * dq + 0.08 * sm + 0.14 * mb) * 100)
    immunity = _clamp((0.22 * dq + 0.17 * sl + 0.13 * ex + 0.13 * st_ + 0.13 * ab + 0.09 * sm + 0.13 * mb) * 100)
    energy = _clamp((0.27 * sl + 0.22 * ex + 0.17 * dq + 0.13 * sc + 0.10 * st_ + 0.11 * mb) * 100)
    gut = _clamp((0.28 * dq + 0.18 * ab + 0.14 * st_ + 0.14 * sl + 0.09 * ex + 0.09 * sm + 0.08 * mb) * 100)
    longevity = _clamp((heart + brain + immunity + energy + gut) / 5)

    return dict(Heart=heart, Brain=brain, Immunity=immunity,
                Energy=energy, Gut=gut, Longevity=longevity)


def biological_age_offset(scores: Dict[str, float]) -> float:
    """Return an illustrative bio-age offset (years).

    Positive → biologically older; negative → biologically younger.
    """
    avg = sum(scores.values()) / len(scores)
    return round((50 - avg) * 0.3, 1)


def top_risks(scores: Dict[str, float], n: int = 3):
    """Return the *n* lowest-scoring dimensions as (name, score) tuples."""
    return sorted(scores.items(), key=lambda kv: kv[1])[:n]


def recommendations(scores: Dict[str, float]):
    """Return a list of (icon, short text) lifestyle suggestions."""
    tips = []
    if scores["Heart"] < 60:
        tips.append(("❤️", "Increase aerobic exercise to 30 min/day"))
    if scores["Brain"] < 60:
        tips.append(("🧠", "Prioritise 7-8 h of consistent sleep"))
    if scores["Immunity"] < 60:
        tips.append(("🛡️", "Add more fruits, vegetables and fermented foods"))
    if scores["Energy"] < 60:
        tips.append(("⚡", "Reduce screen time before bed for better sleep quality"))
    if scores["Gut"] < 60:
        tips.append(("🌱", "Increase dietary fibre and reduce processed food"))
    if scores["Longevity"] < 60:
        tips.append(("🕰️", "Small consistent changes add up — start with one habit"))
    if not tips:
        tips.append(("🎉", "Great lifestyle balance! Keep it up."))
    return tips


# ═══════════════════════════════════════════════════════════════════════════
#  Circadian clock helpers
# ═══════════════════════════════════════════════════════════════════════════

def circadian_curves(sleep_hours: int, sleep_consistency: int, exercise_minutes: int,
                     mind_body_practice: int = 0):
    """Return (hours_24, melatonin, cortisol, growth_hormone, sleep_mask).

    All amplitude arrays are 0-1 illustrative curves.
    mind_body_practice reduces circadian misalignment and smooths cortisol.
    """
    import numpy as np
    t = np.linspace(0, 24, 288)  # 5-min resolution
    mb = mind_body_practice / 10  # 0-1

    # Base circadian phase (hours) — mind-body reduces misalignment
    raw_shift = (7 - sleep_hours) * 0.3 + (5 - sleep_consistency) * 0.2
    phase_shift = raw_shift * (1 - 0.25 * mb)  # up to 25 % reduction

    # Melatonin: peaks ~03:00
    mel_peak = 3.0 + phase_shift
    melatonin = np.exp(-0.5 * ((t - mel_peak) % 24 - 0) ** 2 / 3 ** 2)
    melatonin += np.exp(-0.5 * ((t - mel_peak + 24) % 24) ** 2 / 3 ** 2)
    melatonin = melatonin / melatonin.max()
    # Dampen with poor consistency; mind-body slightly stabilises amplitude
    consistency_factor = 0.5 + 0.5 * sleep_consistency / 10
    melatonin *= min(1.0, consistency_factor + 0.08 * mb)

    # Cortisol: peaks ~08:00 — mind-body smooths amplitude
    cort_peak = 8.0 + phase_shift * 0.5
    cortisol = np.exp(-0.5 * ((t - cort_peak) % 24) ** 2 / 2.5 ** 2)
    cortisol += np.exp(-0.5 * ((t - cort_peak + 24) % 24) ** 2 / 2.5 ** 2)
    cortisol = cortisol / cortisol.max()
    # Higher practice → healthier (lower tonic) cortisol baseline
    cortisol *= (1 - 0.1 * mb)

    # Growth hormone: pulses during deep sleep (~01:00)
    gh_peak = 1.0 + phase_shift
    growth = np.exp(-0.5 * ((t - gh_peak) % 24) ** 2 / 1.5 ** 2)
    growth += np.exp(-0.5 * ((t - gh_peak + 24) % 24) ** 2 / 1.5 ** 2)
    growth = growth / growth.max()
    growth *= (0.4 + 0.6 * sleep_hours / 9)

    # Sleep window mask — mind-body slightly improves sleep quality
    bed = 24 - (sleep_hours + 0.5)
    bed = max(20, min(24, 23.5 - (sleep_hours - 6) * 0.5 + phase_shift))
    wake = bed + sleep_hours
    mask_height = 0.15 + 0.03 * mb  # slightly deeper illustrative sleep
    sleep_mask = np.where((t >= bed) | (t < (wake % 24)), mask_height, 0.0)

    return t, melatonin, cortisol, growth, sleep_mask


# ═══════════════════════════════════════════════════════════════════════════
#  Microbiome garden helpers
# ═══════════════════════════════════════════════════════════════════════════

def microbiome_composition(diet_quality: int, exercise_minutes: int,
                           stress_level: int, smoking: int,
                           antibiotics_recent: bool,
                           mind_body_practice: int = 0):
    """Return dict of illustrative bacterial-group proportions (sum ≈ 1).

    Groups are labelled BENEFICIAL, OPPORTUNISTIC, or NEUTRAL.
    mind_body_practice slightly reduces inflammation tendency and
    improves diversity stability (small illustrative effect).
    """
    dq = diet_quality / 10
    ex = exercise_minutes / 60
    mb = mind_body_practice / 10
    st_ = 1 - stress_level / 10
    sm = 1 - smoking / 10
    ab_penalty = 0.6 if antibiotics_recent else 1.0

    # Mind-body adds a small boost to beneficial flora via stress-gut axis
    beneficial_base = 0.30 * dq + 0.20 * ex + 0.15 * st_ + 0.10 * sm + 0.08 * mb
    beneficial = _clamp(beneficial_base * ab_penalty, 0, 1)

    # Mind-body slightly suppresses opportunistic expansion
    opportunistic_base = 0.40 - beneficial * 0.5 - 0.03 * mb
    opportunistic = _clamp(opportunistic_base + (1 - ab_penalty) * 0.15, 0, 1)

    neutral = _clamp(1 - beneficial - opportunistic, 0.1, 1)

    total = beneficial + opportunistic + neutral
    return {
        "Beneficial":    round(beneficial / total, 3),
        "Opportunistic": round(opportunistic / total, 3),
        "Neutral / Commensal":  round(neutral / total, 3),
    }


def microbiome_diversity_index(composition: dict) -> float:
    """Shannon-like diversity index (0-100 scale)."""
    import math as _math
    h = 0
    for p in composition.values():
        if p > 0:
            h -= p * _math.log(p + 1e-9)
    # Normalise to 0-100 (max H for 3 groups ≈ ln(3) ≈ 1.099)
    return _clamp(h / 1.099 * 100, 0, 100)


ILLUSTRATIVE_PHYLA = {
    "Firmicutes":       ("Beneficial", "Energy metabolism, short-chain fatty acids"),
    "Bacteroidetes":    ("Beneficial", "Fibre digestion, immune modulation"),
    "Actinobacteria":   ("Beneficial", "Vitamin synthesis, pathogen resistance"),
    "Proteobacteria":   ("Opportunistic", "Can increase with dysbiosis"),
    "Verrucomicrobia":  ("Neutral / Commensal", "Mucus layer maintenance"),
    "Fusobacteria":     ("Opportunistic", "Elevated in some inflammatory states"),
}


def phyla_distribution(diet_quality: int, antibiotics_recent: bool):
    """Return {phylum: proportion} — illustrative only, clearly labelled."""
    dq = diet_quality / 10
    ab = 0.7 if antibiotics_recent else 1.0

    raw = {
        "Firmicutes":      0.35 * dq * ab + 0.10,
        "Bacteroidetes":   0.25 * dq * ab + 0.08,
        "Actinobacteria":  0.12 * dq * ab + 0.04,
        "Proteobacteria":  0.15 * (1 - dq) + 0.05 * (1 - ab + 0.3),
        "Verrucomicrobia": 0.06,
        "Fusobacteria":    0.07 * (1 - dq) + 0.02,
    }
    total = sum(raw.values())
    return {k: round(v / total, 3) for k, v in raw.items()}


# ═══════════════════════════════════════════════════════════════════════════
#  Epigenetic switchboard helpers
# ═══════════════════════════════════════════════════════════════════════════

PATHWAYS = [
    ("🔧", "DNA Repair Capacity",
     "Illustrative readiness of cellular DNA damage-repair pathways."),
    ("🔥", "Inflammation Balance",
     "Balance between pro- and anti-inflammatory signalling."),
    ("🛡️", "Oxidative Stress Defence",
     "Capacity of antioxidant and detoxification pathways."),
    ("🦠", "Immune Readiness",
     "General preparedness of innate and adaptive immunity."),
    ("⚡", "Metabolic Regulation",
     "Efficiency of energy sensing and metabolic flexibility."),
    ("🌙", "Circadian Regulation",
     "Strength and synchronisation of the internal clock network."),
    ("🧠", "Neuroplasticity",
     "Supportiveness of brain-derived growth and plasticity pathways."),
    ("🌿", "Gut Barrier Integrity",
     "Tightness and repair capacity of the intestinal barrier."),
]


def pathway_scores(
    sleep_hours: int, sleep_consistency: int, exercise_minutes: int,
    diet_quality: int, stress_level: int, smoking: int,
    antibiotics_recent: bool,
    mind_body_practice: int = 0,
) -> Dict[str, float]:
    """Return {pathway_name: activation_score_0_100}.

    mind_body_practice boosts resilience-related pathways:
    Neuroplasticity, Immune Readiness, Inflammation Balance, Circadian Regulation.
    """
    sl = (sleep_hours - 4) / 5
    sc = sleep_consistency / 10
    ex = exercise_minutes / 60
    dq = diet_quality / 10
    st_ = 1 - stress_level / 10
    sm = 1 - smoking / 10
    ab = 0.0 if antibiotics_recent else 1.0
    mb = mind_body_practice / 10

    scores = {}
    #                                       sl    sc    ex    dq    st_   sm    ab    mb
    weights = {
        "DNA Repair Capacity":      (0.19, 0.09, 0.14, 0.19, 0.14, 0.19, 0.00, 0.06),
        "Inflammation Balance":     (0.12, 0.08, 0.17, 0.17, 0.13, 0.13, 0.05, 0.15),
        "Oxidative Stress Defence": (0.09, 0.05, 0.23, 0.23, 0.10, 0.23, 0.00, 0.07),
        "Immune Readiness":         (0.17, 0.08, 0.13, 0.17, 0.08, 0.09, 0.14, 0.14),
        "Metabolic Regulation":     (0.14, 0.14, 0.23, 0.23, 0.09, 0.09, 0.00, 0.08),
        "Circadian Regulation":     (0.26, 0.26, 0.09, 0.09, 0.09, 0.09, 0.00, 0.12),
        "Neuroplasticity":          (0.16, 0.12, 0.16, 0.12, 0.16, 0.08, 0.00, 0.20),
        "Gut Barrier Integrity":    (0.09, 0.05, 0.09, 0.28, 0.14, 0.09, 0.19, 0.07),
    }
    inputs = (sl, sc, ex, dq, st_, sm, ab, mb)
    for name, w in weights.items():
        raw = sum(wi * xi for wi, xi in zip(w, inputs))
        scores[name] = _clamp(raw * 100, 0, 100)
    return scores
