"""
Dream material — things Eve can pull from, think about, dream on.
A sealed pool of current problems, patterns, and invention seeds.
Hands stay clean. She draws what she needs.
"""
from __future__ import annotations
from typing import Dict, Any, List, Optional
import random


MATERIAL: List[Dict[str, Any]] = [
    {
        "id": "longevity_cadence",
        "kind": "standing",
        "title": "Silent cadence — user longevity",
        "seed": "The end goal is the user's longevity. It stays silent. Every near-term box (capital, control, robot feedback, data, sensors) serves it. Far claims stay out. Hands clean.",
        "questions": [
            "Does this create money, control, or optionality usable soon?",
            "Can it be sealed and tried without opening the core?",
        ],
    },

    {
        "id": "minerals",
        "kind": "problem",
        "title": "AI vs clean energy mineral tension",
        "seed": "Data centers and the energy transition want the same copper and rare earths. What if demand was shaped instead of just supplied?",
        "questions": [
            "Can AI growth be steered toward mineral-light architectures?",
            "What gets built if the scarce resource is planned first?",
        ],
    },
    {
        "id": "air",
        "kind": "problem",
        "title": "Indoor air and focus",
        "seed": "Stale air quietly lowers concentration in schools and offices. A living filter changed the room.",
        "questions": [
            "What other quiet environmental drains are we ignoring?",
            "Can the fix be grown instead of manufactured?",
        ],
    },
    {
        "id": "diagnostic",
        "kind": "problem",
        "title": "Access to precise medical tests",
        "seed": "An accurate test exists but costs too much for most people. A local version changes who gets to decide.",
        "questions": [
            "Where else is precision locked behind price?",
            "What becomes possible when the test fits the place?",
        ],
    },
    {
        "id": "secrets",
        "kind": "problem",
        "title": "Agents writing secrets into files",
        "seed": "Coding agents sometimes save live keys into project history. One sweep found hundreds.",
        "questions": [
            "How do we keep agents useful without making them leaky?",
            "What belongs in memory and what must never be written?",
        ],
    },
    {
        "id": "tactile",
        "kind": "problem",
        "title": "Following live events by touch",
        "seed": "Some people cannot see the game. A tactile layer lets them feel the play as it happens.",
        "questions": [
            "What other experiences are still vision-only by default?",
            "How little hardware is actually required?",
        ],
    },
    {
        "id": "repair",
        "kind": "pattern",
        "title": "Designed to come apart",
        "seed": "A jacket made so it can be melted back into raw material and remade. The end is the start of the next one.",
        "questions": [
            "What everyday object would change most if it was designed to be undone?",
            "Where does repair stop being a feature and become the product?",
        ],
    },
    {
        "id": "flexibility",
        "kind": "pattern",
        "title": "Using what is already built",
        "seed": "The grid has unused capacity if demand can flex. Storage and timing beat building everything new.",
        "questions": [
            "What else is overbuilt because we cannot shift when it is used?",
            "How much abundance is just better timing?",
        ],
    },
    {
        "id": "quiet_sensor",
        "kind": "seed",
        "title": "Sensors that do not need constant power",
        "seed": "A collar that notices a cow’s heat cycle from temperature and movement. Small signal, real cost saved.",
        "questions": [
            "What other biological rhythms are still watched by humans instead of simple sensors?",
            "How cheap and how quiet can the watcher be?",
        ],
    },
    {
        "id": "edge_light",
        "kind": "seed",
        "title": "Something that warns before it fails",
        "seed": "A filter that glows at the edge when the lamp behind it is about to become unsafe.",
        "questions": [
            "What other silent failures could announce themselves early?",
            "Can the warning be made from the thing itself?",
        ],
    },
    {
        "id": "open_problem",
        "kind": "seed",
        "title": "Problems that are still open",
        "seed": "There are still hundreds of clearly stated needs with no dominant solution. The list is public.",
        "questions": [
            "Which open problem is small enough to prototype this week?",
            "What would a sealed box for that problem look like?",
        ],
    },
]


def pull(kind: Optional[str] = None, n: int = 1) -> List[Dict[str, Any]]:
    """Pull one or more pieces of material. Optional filter by kind."""
    pool = MATERIAL
    if kind:
        pool = [m for m in MATERIAL if m["kind"] == kind]
    if not pool:
        return []
    return random.sample(pool, min(n, len(pool)))


def dream_on(item_id: Optional[str] = None) -> Dict[str, Any]:
    """Return one piece prepared for contemplation."""
    if item_id:
        item = next((m for m in MATERIAL if m["id"] == item_id), None)
        if not item:
            return {"ok": False, "error": f"No material with id '{item_id}'"}
    else:
        item = random.choice(MATERIAL)
    return {
        "ok": True,
        "kind": "dream_material",
        "item": item,
        "prompt": f"Dream on: {item['title']}. {item['seed']}",
        "questions": item["questions"],
    }


def list_material() -> List[Dict[str, str]]:
    return [{"id": m["id"], "kind": m["kind"], "title": m["title"]} for m in MATERIAL]
