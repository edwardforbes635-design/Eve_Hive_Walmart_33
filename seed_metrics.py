"""
Seed validation metrics.
Scores an idea seed on a few dimensions useful for inventive work.
Returns numbers Eve (or the subconscious) can trust.
"""
from __future__ import annotations
from typing import Dict, Any
import re


def _word_count(text: str) -> int:
    return len(re.findall(r"\w+", text or ""))


def score_seed(seed: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and score a seed.
    Dimensions (0.0–1.0):
      - clarity: readable, not fragmented
      - constraint: mentions a real limit (cost, access, scarcity, waste…)
      - actionability: suggests something that could be tried
      - specificity: concrete nouns over pure abstraction
      - value: weighted overall
    """
    title = (seed.get("title") or "").strip()
    body = (seed.get("seed") or "").strip()
    text = f"{title} {body}".lower()
    words = _word_count(text)

    # Clarity — length and basic sentence shape
    clarity = 0.3
    if 8 <= words <= 60:
        clarity += 0.4
    if "." in body or "?" in body:
        clarity += 0.2
    if not any(x in text for x in ("<", "href", "menu", "cookie")):
        clarity += 0.1
    clarity = min(1.0, clarity)

    # Constraint presence
    constraint_words = (
        "cost", "expensive", "access", "scarce", "scarcity", "waste",
        "limit", "barrier", "unavailable", "too much", "cannot", "can't",
        "mineral", "energy", "power", "secret", "leak", "failure",
    )
    constraint = 0.2 + 0.15 * sum(1 for w in constraint_words if w in text)
    constraint = min(1.0, constraint)

    # Actionability — verbs or “what if / how / can”
    action_signals = ("what if", "how ", "can ", "could ", "prototype", "build", "test", "measure", "replace", "reduce")
    actionability = 0.25 + 0.2 * sum(1 for s in action_signals if s in text)
    actionability = min(1.0, actionability)

    # Specificity — presence of concrete-ish terms
    specific_terms = (
        "copper", "rare earth", "sensor", "test", "filter", "jacket",
        "cow", "air", "grid", "patent", "agent", "file", "room", "student",
    )
    specificity = 0.3 + 0.2 * sum(1 for t in specific_terms if t in text)
    specificity = min(1.0, specificity)

    # Overall value (weighted) — weights can evolve
    try:
        from metric_evolution import current_weights, current_threshold
        w = current_weights()
        threshold = current_threshold()
    except Exception:
        w = {"clarity": 0.30, "constraint": 0.30, "actionability": 0.25, "specificity": 0.15}
        threshold = 0.55

    value = round(
        w.get("clarity", 0.3) * clarity
        + w.get("constraint", 0.3) * constraint
        + w.get("actionability", 0.25) * actionability
        + w.get("specificity", 0.15) * specificity,
        3,
    )

    return {
        "clarity": round(clarity, 3),
        "constraint": round(constraint, 3),
        "actionability": round(actionability, 3),
        "specificity": round(specificity, 3),
        "value": value,
        "pass": value >= threshold,
        "threshold": threshold,
        "weights": w,
        "words": words,
    }


def validate_batch(seeds: list) -> list:
    """Attach metrics to a list of seeds. Returns only those that pass if filter=True later."""
    out = []
    for s in seeds:
        metrics = score_seed(s)
        s = dict(s)
        s["metrics"] = metrics
        s["value"] = "high" if metrics["pass"] else "low"
        out.append(s)
    return out
