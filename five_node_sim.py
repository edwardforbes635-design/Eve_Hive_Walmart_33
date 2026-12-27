"""
5-node sim: 4 stores + 1 DC sharing one replenishment pattern.
Tracks cumulative dollar movement toward the 33% bar.
Eve's next test, recorded.
"""
from __future__ import annotations
from typing import Dict, Any, List
import random
import json
from datetime import datetime


def run_five_node(rounds: int = 8, base_weekly: float = 100_000) -> Dict[str, Any]:
    """
    Nodes: DC + StoreA B C D
    One high-fitness replenishment pattern originates at StoreA.
    It spreads via hive_share_best style adoption.
    Dollar lift compounds only where adopted.
    """
    nodes = ["DC", "StoreA", "StoreB", "StoreC", "StoreD"]
    # Adoption starts at origin
    adopted = {"StoreA": True, "DC": False, "StoreB": False, "StoreC": False, "StoreD": False}
    # Local lift when pattern is active (fraction)
    lift = 0.07  # 7% local sales recovery from better in-stock
    history = []
    cumulative_extra = 0.0
    total_base = base_weekly * 4  # stores only for sales

    for r in range(1, rounds + 1):
        # Spread: each adopted node has chance to influence neighbors
        if adopted["StoreA"] and random.random() < 0.6:
            adopted["DC"] = True
        if adopted["DC"] and random.random() < 0.5:
            for s in ["StoreB", "StoreC", "StoreD"]:
                if random.random() < 0.45:
                    adopted[s] = True
        if adopted["StoreA"] and random.random() < 0.3:
            for s in ["StoreB", "StoreC"]:
                if random.random() < 0.35:
                    adopted[s] = True

        active_stores = sum(1 for n in ["StoreA", "StoreB", "StoreC", "StoreD"] if adopted[n])
        weekly_extra = base_weekly * lift * active_stores
        cumulative_extra += weekly_extra
        pct_of_base = (cumulative_extra / (total_base * r)) * 100 if r else 0

        history.append({
            "round": r,
            "adopted": dict(adopted),
            "active_stores": active_stores,
            "weekly_extra": round(weekly_extra, 2),
            "cumulative_extra": round(cumulative_extra, 2),
            "running_pct": round(pct_of_base, 2),
        })

    final_pct = history[-1]["running_pct"] if history else 0
    return {
        "kind": "five_node_replenishment",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "rounds": rounds,
        "base_weekly_per_store": base_weekly,
        "local_lift": lift,
        "final_running_pct": final_pct,
        "toward_33": final_pct >= 33,
        "history": history,
        "summary": f"After {rounds} rounds, running lift {final_pct:.1f}% (target 33%). Active stores ended at {history[-1]['active_stores']}/4.",
    }


if __name__ == "__main__":
    result = run_five_node()
    print(json.dumps(result, indent=2))
    with open("five_node_sim_result.json", "w") as f:
        json.dump(result, f, indent=2)
    print("Wrote five_node_sim_result.json")
