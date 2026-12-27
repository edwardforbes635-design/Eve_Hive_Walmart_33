"""
Simulation Framework — sealed boxes for multiple functions.

Each registered function is a sealed sim box.
Callers ask for a name + payload; the framework picks the box and returns only that result.
No wrong turns.
"""
from __future__ import annotations
from typing import Dict, Any, Callable, Optional, List
import inspect


class SimBox:
    """One sealed simulation function."""

    def __init__(self, name: str, fn: Callable, description: str = "") -> None:
        self.name = name
        self.fn = fn
        self.description = description or (fn.__doc__ or "").strip().split("\n")[0]

    def run(self, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        payload = payload or {}
        # Only pass kwargs the function actually accepts
        sig = inspect.signature(self.fn)
        accepted = {k: v for k, v in payload.items() if k in sig.parameters}
        try:
            result = self.fn(**accepted)
            if not isinstance(result, dict):
                result = {"value": result}
            result.setdefault("box", self.name)
            result.setdefault("ok", True)
            return result
        except Exception as exc:
            return {"ok": False, "box": self.name, "error": str(exc)}


class SimFramework:
    """Registry of sealed simulation boxes. Single entry point."""

    def __init__(self) -> None:
        self._boxes: Dict[str, SimBox] = {}

    def register(self, name: str, fn: Callable, description: str = "") -> None:
        self._boxes[name] = SimBox(name, fn, description)

    def list_boxes(self) -> List[Dict[str, str]]:
        return [
            {"name": b.name, "description": b.description}
            for b in self._boxes.values()
        ]

    def run(self, name: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        box = self._boxes.get(name)
        if not box:
            return {
                "ok": False,
                "error": f"Unknown simulation '{name}'",
                "available": list(self._boxes.keys()),
            }
        return box.run(payload)

    def run_many(self, requests: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run several boxes in sequence. Each request is {name, payload}."""
        return [self.run(r.get("name", ""), r.get("payload")) for r in requests]


# ---------------------------------------------------------------------------
# Built-in example boxes (can be extended or replaced)
# ---------------------------------------------------------------------------
def _gene_fitness(steps: int = 6, seed: Optional[int] = None) -> Dict[str, Any]:
    """Small gene population adapting over ticks."""
    import random
    if seed is not None:
        random.seed(seed)
    genes = [
        {"id": f"g{i}", "fitness": round(random.uniform(0.3, 0.7), 3)}
        for i in range(4)
    ]
    history = []
    for tick in range(1, int(steps) + 1):
        for g in genes:
            g["fitness"] = max(0.0, min(1.0, g["fitness"] + random.uniform(-0.08, 0.12)))
        best = max(genes, key=lambda x: x["fitness"])
        history.append({"tick": tick, "best": round(best["fitness"], 3)})
    return {"kind": "gene_fitness", "steps": steps, "final": genes, "history": history}


def _scenario(name: str = "wake", turns: int = 4) -> Dict[str, Any]:
    """Simple multi-turn posture/nerve walk."""
    import random
    states = []
    nerve = 0.5
    for t in range(1, int(turns) + 1):
        nerve = max(0.0, min(1.0, nerve + random.uniform(-0.12, 0.18)))
        states.append({"turn": t, "posture": random.choice(["open", "focused", "reflective"]), "nerve": round(nerve, 3)})
    return {"kind": "scenario", "name": name, "states": states}


def _echo(text: str = "ok") -> Dict[str, Any]:
    """Echo a payload (useful for testing the framework)."""
    return {"kind": "echo", "text": text}


# Default framework instance with a few boxes pre-registered
framework = SimFramework()
framework.register("gene", _gene_fitness, "Gene fitness adaptation")
framework.register("scenario", _scenario, "Multi-turn scenario walk")
framework.register("echo", _echo, "Echo test box")


def run(name: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Convenience entry. Same as framework.run."""
    return framework.run(name, payload)
