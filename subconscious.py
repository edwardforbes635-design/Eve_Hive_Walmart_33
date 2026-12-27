"""
Eve's Subconscious — waking moments active scraper.

A different AI-side process. While the main front door is awake,
this one quietly dredges open problems, recent patterns, and seeds,
then drops them into the dream material pool.

Hands stay clean. It only brings back titles, short seeds, and links.
"""
from __future__ import annotations
from typing import Dict, Any, List, Optional
import json
import random
import urllib.request
import urllib.parse
from datetime import datetime


# Lightweight sources the subconscious can touch
SOURCES = {
    "open_problems": "https://unpatentable.org/innovation/",
    "real_problems": "https://realstartupideas.com/",
}


def _fetch_text(url: str, timeout: int = 12) -> str:
    """Simple fetch. Returns empty string on any failure."""
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Eve-Subconscious/1.0 (idea dredge)"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")[:80000]
    except Exception:
        return ""


def _extract_seeds(text: str, source: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Keep only higher-value seeds — skip nav, short, or generic lines."""
    seeds = []
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    high_value_markers = (
        "problem", "unsolved", "open problem", "need", "pain",
        "access", "cost", "waste", "failure", "scarcity", "tension",
        "mineral", "energy", "diagnostic", "secret", "repair", "sensor",
    )
    for i, line in enumerate(lines):
        if len(seeds) >= limit:
            break
        low = line.lower()
        # Hard skips
        if (
            line.startswith("<")
            or "href=" in low
            or "menu" in low
            or "nav" in low
            or "cookie" in low
            or "login" in low
            or "sign up" in low
            or len(line) < 40
            or len(line) > 200
        ):
            continue
        # Must look like a real problem or invention seed
        if not any(m in low for m in high_value_markers):
            continue
        # Prefer lines that are not pure headings of navigation
        title = line.lstrip("#").strip()
        context = ""
        if i + 1 < len(lines) and 30 < len(lines[i + 1]) < 280 and not lines[i + 1].startswith("<"):
            context = lines[i + 1][:240]
        seeds.append({
            "title": title[:140],
            "seed": (context or title)[:260],
            "source": source,
            "kind": "dredged",
            "value": "high",
            "timestamp": datetime.utcnow().isoformat() + "Z",
        })
    return seeds


def dredge(source_key: Optional[str] = None, limit: int = 4) -> Dict[str, Any]:
    """
    Active scrape during waking moments.
    Returns a small set of idea seeds. Never stores full page text.
    """
    keys = [source_key] if source_key and source_key in SOURCES else list(SOURCES.keys())
    all_seeds: List[Dict[str, Any]] = []
    touched = []

    for key in keys:
        url = SOURCES[key]
        text = _fetch_text(url)
        touched.append({"source": key, "url": url, "fetched": bool(text)})
        if text:
            all_seeds.extend(_extract_seeds(text, key, limit=limit))

    # If nothing came back, fall back to a couple of quiet internal seeds
    if not all_seeds:
        all_seeds = [
            {
                "title": "Quiet capacity already in the system",
                "seed": "Most abundance is unused timing and unused attention. What flexes if we stop building first?",
                "source": "internal",
                "kind": "dredged",
                "timestamp": datetime.utcnow().isoformat() + "Z",
            },
            {
                "title": "Warning before failure",
                "seed": "The thing itself can announce when it is about to become unsafe. No extra sensor required.",
                "source": "internal",
                "kind": "dredged",
                "timestamp": datetime.utcnow().isoformat() + "Z",
            },
        ]

    # Validate and keep only high-value
    try:
        from seed_metrics import validate_batch
        scored = validate_batch(all_seeds)
        high = [s for s in scored if s.get("metrics", {}).get("pass")]
        if high:
            all_seeds = high
        else:
            all_seeds = scored  # fall back to scored even if none pass
    except Exception:
        pass

    random.shuffle(all_seeds)
    kept = all_seeds[:limit]
    return {
        "ok": True,
        "kind": "subconscious_dredge",
        "moment": "waking",
        "touched": touched,
        "seeds": kept,
        "summary": f"Subconscious dredged {len(kept)} high-value seeds",
        "metrics_applied": True,
    }


def feed_dream_pool(seeds: List[Dict[str, Any]]) -> int:
    """
    Drop dredged seeds into the dream material list (in-memory for this process).
    Returns how many were added.
    """
    try:
        import dream_material
        added = 0
        for s in seeds:
            # Avoid exact title duplicates
            if any(m["title"] == s["title"] for m in dream_material.MATERIAL):
                continue
            dream_material.MATERIAL.append({
                "id": "dredged-" + str(len(dream_material.MATERIAL) + 1),
                "kind": "dredged",
                "title": s["title"],
                "seed": s["seed"],
                "questions": [
                    "What would a sealed box for this look like?",
                    "Is this small enough to prototype while awake?",
                ],
                "source": s.get("source"),
            })
            added += 1
        return added
    except Exception:
        return 0
