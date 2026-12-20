# Agent and self-play review

Reconstruct the information available at each decision, reward, seat, ruleset,
search budget, interaction budget, model generation and policy selection process.
Verify unseen opponents against training, tuning, curriculum and prior test
exposure. A new random seed of a known strategy is a narrower test.

Inspect the matchup matrix across held-out strategy families, familiar opponents,
previous generations and unfamiliar conditions. Report worst groups, variability,
adaptation protocol and possible strategy cycles. Keep adaptation data separate
from final scoring. Self-play improvement alone may reflect co-adaptation.

Replay common random deals where appropriate, rotate seats and pair by original
deal or match block. Distinguish deal variance from opponent and training variance.
For multiplayer games specify seating and other players' policies. Compare legal
observations and equal compute. Evaluate exploitability only when the game model,
solution concept and estimator justify it. Label approximate best-response probes
as such. Do not infer equilibrium from head-to-head wins.
