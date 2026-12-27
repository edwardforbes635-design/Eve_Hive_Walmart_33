"""
Pre-written demo simulator snippets.
Drop any of these into the framework with one register() call.
"""
from __future__ import annotations
from typing import Dict, Any, Optional
import random


def memory_permeation(genes: int = 5, ticks: int = 6) -> Dict[str, Any]:
    """Demo: genes slowly pick up a shared signature (permeation)."""
    signature = "sig-" + hex(random.randint(0x1000, 0xFFFF))[2:]
    population = [{"id": f"g{i}", "permeated": 0.0, "fitness": round(random.uniform(0.4, 0.7), 2)} for i in range(int(genes))]
    for t in range(1, int(ticks) + 1):
        for g in population:
            if random.random() < 0.35:
                g["permeated"] = min(1.0, g["permeated"] + random.uniform(0.1, 0.25))
                g["fitness"] = min(1.0, g["fitness"] + 0.03)
    permeated_count = sum(1 for g in population if g["permeated"] >= 0.8)
    return {
        "kind": "memory_permeation",
        "signature": signature,
        "ticks": ticks,
        "permeated": permeated_count,
        "population": population,
        "summary": f"{permeated_count}/{genes} genes heavily permeated after {ticks} ticks",
    }


def hive_share(nodes: int = 4, rounds: int = 5) -> Dict[str, Any]:
    """Demo: nodes share best patterns without copying the full strand."""
    node_best = [round(random.uniform(0.3, 0.6), 2) for _ in range(int(nodes))]
    log = []
    for r in range(1, int(rounds) + 1):
        shared = max(node_best)
        for i in range(len(node_best)):
            if node_best[i] < shared:
                node_best[i] = min(1.0, node_best[i] + (shared - node_best[i]) * 0.4)
        log.append({"round": r, "best": round(shared, 2), "nodes": [round(x, 2) for x in node_best]})
    return {
        "kind": "hive_share",
        "nodes": nodes,
        "rounds": rounds,
        "final_bests": [round(x, 2) for x in node_best],
        "log": log,
        "summary": f"Hive of {nodes} shared over {rounds} rounds — best now {max(node_best):.2f}",
    }


def implement_queue(requests: Optional[list] = None) -> Dict[str, Any]:
    """Demo: sealed IMPLEMENT requests sitting in a queue (not auto-applied)."""
    if not requests:
        requests = [
            "add sealed box logging",
            "permeate fitness into genes",
            "hive share best only",
        ]
    queue = [{"id": f"req{i+1}", "text": r, "status": "logged", "applied": False} for i, r in enumerate(requests)]
    return {
        "kind": "implement_queue",
        "count": len(queue),
        "queue": queue,
        "summary": f"{len(queue)} IMPLEMENT requests logged (none auto-applied)",
    }


def nerve_posture_walk(steps: int = 8) -> Dict[str, Any]:
    """Demo: nerve and posture drifting together over steps."""
    nerve = 0.5
    postures = ["open", "focused", "reflective", "guarded"]
    path = []
    for s in range(1, int(steps) + 1):
        nerve = max(0.0, min(1.0, nerve + random.uniform(-0.15, 0.2)))
        posture = random.choice(postures)
        path.append({"step": s, "nerve": round(nerve, 2), "posture": posture})
    return {
        "kind": "nerve_posture",
        "steps": steps,
        "path": path,
        "summary": f"Walked {steps} steps — final nerve {path[-1]['nerve']}",
    }


def dna_mutate(generations: int = 5, pop: int = 6) -> Dict[str, Any]:
    """Demo: simple mutation + selection on a tiny population."""
    population = [round(random.uniform(0.2, 0.6), 2) for _ in range(int(pop))]
    history = [population[:]]
    for g in range(int(generations)):
        # mutate
        population = [max(0.0, min(1.0, x + random.uniform(-0.1, 0.15))) for x in population]
        # keep the better half + refill
        population.sort(reverse=True)
        keep = population[: max(2, len(population)//2)]
        while len(keep) < pop:
            keep.append(round(random.uniform(0.3, 0.7), 2))
        population = keep
        history.append([round(x, 2) for x in population])
    return {
        "kind": "dna_mutate",
        "generations": generations,
        "final": [round(x, 2) for x in population],
        "best": max(population),
        "history": history,
        "summary": f"After {generations} generations best fitness {max(population):.2f}",
    }


# Registry helper — call this to drop all demos into a framework
def register_demos(framework) -> None:
    framework.register("permeate", memory_permeation, "Memory permeation demo")
    framework.register("hive", hive_share, "Hive share-best demo")
    framework.register("implement", implement_queue, "IMPLEMENT queue demo")
    framework.register("nerve", nerve_posture_walk, "Nerve + posture walk")
    framework.register("mutate", dna_mutate, "Simple mutation + selection")


# ---------------------------------------------------------------------------
# Inventor-style demos — up-to-date real problems (2026)
# ---------------------------------------------------------------------------

def critical_minerals_tension(ai_growth: float = 1.8, clean_growth: float = 1.4, years: int = 6) -> Dict[str, Any]:
    """Demo: AI data-center demand vs clean-energy demand for the same minerals."""
    copper = 100.0
    rees = 100.0
    log = []
    for y in range(1, int(years) + 1):
        copper -= (ai_growth * 4 + clean_growth * 6)
        rees -= (ai_growth * 7 + clean_growth * 5)
        copper = max(0, copper)
        rees = max(0, rees)
        log.append({"year": y, "copper_remaining": round(copper, 1), "rees_remaining": round(rees, 1)})
    return {
        "kind": "critical_minerals",
        "problem": "AI scaling vs clean energy transition competing for copper & rare earths",
        "years": years,
        "final": log[-1],
        "log": log,
        "summary": f"After {years} years copper {log[-1]['copper_remaining']}%, REEs {log[-1]['rees_remaining']}% of baseline",
    }


def indoor_air_focus(rooms: int = 8, hours: int = 6) -> Dict[str, Any]:
    """Demo: simple indoor air quality intervention and concentration effect."""
    baseline_focus = 0.62
    results = []
    for r in range(int(rooms)):
        improvement = random.uniform(0.08, 0.28)  # microalgae / filtration style
        new_focus = min(1.0, baseline_focus + improvement)
        results.append({"room": r + 1, "focus_before": baseline_focus, "focus_after": round(new_focus, 2), "gain": round(improvement, 2)})
    avg_gain = sum(x["gain"] for x in results) / len(results)
    return {
        "kind": "indoor_air",
        "problem": "Stale indoor air reducing student/worker focus",
        "rooms": rooms,
        "avg_focus_gain": round(avg_gain, 2),
        "results": results,
        "summary": f"Across {rooms} rooms average focus gain {avg_gain:.0%} after air intervention",
    }


def affordable_diagnostic(cost_target: float = 65000, accuracy: float = 0.82) -> Dict[str, Any]:
    """Demo: lower-cost diagnostic test vs expensive imported option."""
    imported_cost = 250000
    savings = imported_cost - cost_target
    uptake = min(1.0, 0.3 + (savings / imported_cost) * 0.6 + (accuracy - 0.7) * 0.5)
    return {
        "kind": "affordable_diagnostic",
        "problem": "High-cost imported cancer recurrence test limiting access",
        "local_cost": cost_target,
        "imported_cost": imported_cost,
        "estimated_accuracy": accuracy,
        "projected_uptake": round(uptake, 2),
        "summary": f"Local test at {cost_target:,.0f} vs {imported_cost:,.0f} — projected uptake {uptake:.0%}",
    }


def agent_secret_leak(repos_scanned: int = 200, leak_rate: float = 0.04) -> Dict[str, Any]:
    """Demo: AI coding agents accidentally writing secrets into project files."""
    leaks = int(repos_scanned * leak_rate)
    caught = int(leaks * random.uniform(0.3, 0.7))
    return {
        "kind": "agent_secret_leak",
        "problem": "AI coding agents storing live secrets in settings/history",
        "repos_scanned": repos_scanned,
        "estimated_leaks": leaks,
        "caught_by_scrub": caught,
        "still_exposed": leaks - caught,
        "summary": f"Out of {repos_scanned} repos ~{leaks} leaks; scrub caught {caught}",
    }


def tactile_access(events: int = 10, users: int = 40) -> Dict[str, Any]:
    """Demo: tactile feedback layer so more people can follow live events."""
    engagement = []
    for e in range(int(events)):
        base = random.uniform(0.25, 0.45)
        with_tactile = min(1.0, base + random.uniform(0.25, 0.45))
        engagement.append({"event": e + 1, "without": round(base, 2), "with": round(with_tactile, 2)})
    avg_lift = sum(x["with"] - x["without"] for x in engagement) / len(engagement)
    return {
        "kind": "tactile_access",
        "problem": "Blind/low-vision fans unable to follow live sports in real time",
        "events": events,
        "users_modeled": users,
        "avg_engagement_lift": round(avg_lift, 2),
        "summary": f"Tactile layer raised engagement ~{avg_lift:.0%} across {events} events",
    }


def register_inventor_demos(framework) -> None:
    """Register the current real-problem demos."""
    framework.register("minerals", critical_minerals_tension, "AI vs clean energy mineral tension")
    framework.register("air", indoor_air_focus, "Indoor air & focus demo")
    framework.register("diagnostic", affordable_diagnostic, "Lower-cost diagnostic access")
    framework.register("secrets", agent_secret_leak, "AI agent secret leak scrub")
    framework.register("tactile", tactile_access, "Tactile access for live events")
