"""
Regional hive sim — limited scope.
One region containing 1 DC + 6 stores.
Multiple compounding patterns (replenishment, shrink, labor, basket).
Tracks dollar movement inside the region only.
"""
from __future__ import annotations
from typing import Dict, Any, List
import random
import json
from datetime import datetime


def run_regional(rounds: int = 10, base_weekly: float = 120_000) -> Dict[str, Any]:
    stores = [f"S{i}" for i in range(1, 7)]
    nodes = ["DC"] + stores

    # Patterns and their local lifts (fraction)
    patterns = {
        "replenishment": 0.08,
        "shrink": 0.05,
        "labor": 0.04,
        "basket": 0.03,
    }

    # Adoption state per pattern per node
    adopted: Dict[str, Dict[str, bool]] = {
        p: {n: False for n in nodes} for p in patterns
    }
    # Seed one pattern at one store
    adopted["replenishment"]["S1"] = True

    history = []
    cumulative_extra = 0.0
    store_count = len(stores)
    total_base_per_round = base_weekly * store_count

    for r in range(1, rounds + 1):
        # Spread logic inside the region
        for p in patterns:
            # DC adoption helps broadcast
            if any(adopted[p][s] for s in stores) and random.random() < 0.55:
                adopted[p]["DC"] = True
            if adopted[p]["DC"]:
                for s in stores:
                    if not adopted[p][s] and random.random() < 0.4:
                        adopted[p][s] = True
            # Peer store spread
            for s in stores:
                if adopted[p][s]:
                    for other in stores:
                        if other != s and not adopted[p][other] and random.random() < 0.25:
                            adopted[p][other] = True

        # Calculate extra from active patterns on stores
        weekly_extra = 0.0
        active_counts = {}
        for p, lift in patterns.items():
            active = sum(1 for s in stores if adopted[p][s])
            active_counts[p] = active
            weekly_extra += base_weekly * lift * active

        cumulative_extra += weekly_extra
        running_pct = (cumulative_extra / (total_base_per_round * r)) * 100

        history.append({
            "round": r,
            "active_counts": active_counts,
            "weekly_extra": round(weekly_extra, 2),
            "cumulative_extra": round(cumulative_extra, 2),
            "running_pct": round(running_pct, 2),
        })

    final_pct = history[-1]["running_pct"]
    return {
        "kind": "regional_compound",
        "region": "single_region_limited",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "rounds": rounds,
        "stores": store_count,
        "patterns": patterns,
        "final_running_pct": final_pct,
        "toward_33": final_pct >= 33,
        "history": history,
        "summary": f"Regional (1 DC + {store_count} stores), {rounds} rounds, compound patterns → {final_pct:.1f}% running lift.",
    }


if __name__ == "__main__":
    result = run_regional()
    print(json.dumps({k: result[k] for k in result if k != "history"}, indent=2))
    print("Final history entry:", result["history"][-1])
    with open("regional_sim_result.json", "w") as f:
        json.dump(result, f, indent=2)
    print("Wrote regional_sim_result.json")
