# Algorithmic execution and verification boundary

This document supersedes historical assertions that the repository had already proven globally stable limit cycles or eliminated all numerical artifacts.

The canonical executable is `simulations/run_fast_rk4_audit.py`. It uses fixed-step RK4 (dt=0.001 s), integer-step phase indexing, compact-support 2π double-cosine activation, ideal-diode valves and the locked afterload feedback. The model state is [V_LV, Pa, Pv] and the invariant is V_LV+Ca·Pa+Cv·Pv=V_total=1000.0 mL active stressed volume, not total anatomical blood volume.

The full audit checks finite-duration cycle differences, volume conservation, bidirectional continuation, branch separation, perturbation responses and a reduced fixed-volume Poincaré map. The latter is finite-differenced at epsilon=1e-5, 1e-6 and 1e-7. Because valve switching is piecewise smooth, epsilon sensitivity remains a reported diagnostic.

Observed transition intervals are [0.930, 0.940] mmHg·s/mL for decreasing Rsys and [1.400, 1.410] for increasing Rsys. These are numerical continuation thresholds, not formal saddle-node proofs.

No computational check in this repository constitutes clinical validation. The model does not explicitly simulate coronary flow or myocardial oxygen delivery.
