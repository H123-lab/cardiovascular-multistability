# Numerical continuation protocol

The repository uses bidirectional numerical continuation, not pseudo-arclength continuation of an algebraic equilibrium manifold. The canonical executable is `simulations/run_fast_rk4_audit.py`.

The full sweep covers Rsys=0.80–2.00 mmHg·s/mL in 0.02 increments with 300 s per point. Forward and reverse branches use independent endpoint initializations. The fine diagnostic grid uses 0.01 increments.

Observed fine-grid transition intervals:
- Decreasing Rsys: [0.930, 0.940] mmHg·s/mL.
- Increasing Rsys: [1.400, 1.410] mmHg·s/mL.

These intervals are determined by the finite MAP-jump detection criterion and depend on grid spacing, initialization and settling duration. They are not formally proven codimension-one saddle-node bifurcations. Do not describe them as exact fold points.

The locked model uses V_total=1000.0 mL active stressed volume, alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s.
