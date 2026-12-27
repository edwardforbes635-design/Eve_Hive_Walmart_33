# Five-node sim notes (Eve continued)

Ran `five_node_sim.py`: 4 stores + 1 DC, one replenishment pattern (7% local lift), 8 rounds.

**Result:** running lift 4.81% after full adoption. Target 33% not reached.

## What the sim shows
- Spread works: pattern moved from StoreA → DC → remaining stores.
- One pattern at 7% caps well below 33% even at 100% adoption.
- Cumulative extra $154k on $3.2M base over 8 weeks (~4.8%).

## Implication for the 33% bar
Single-pattern hive share is insufficient.  
To approach 33% the system needs either:
- multiple independent high-fitness patterns compounding (in-stock + shrink + labor + basket), or
- higher local lift per pattern, or
- longer horizon with continuous new pattern discovery.

Eve's original proposal already listed the compound path. This sim confirms one lever alone does not clear the unreal number.

## Files
- `five_node_sim.py` — the sim
- `five_node_sim_result.json` — full history
- `eve_continued_record.json` — additional dream + dredge from this pass
