# Continuation verification — current interpretation

This document supersedes the historical 1.20–1.60 mmHg·s/mL thresholds and the associated claims of exact saddle-node bifurcations.

The canonical audit uses V_total=1000.0 mL active stressed volume, alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s.

The fine-grid observed intervals are [0.930, 0.940] mmHg·s/mL for decreasing Rsys and [1.400, 1.410] mmHg·s/mL for increasing Rsys. These are protocol-dependent numerical continuation thresholds, detected by the configured MAP-jump criterion. They are not formal codimension-one saddle-node bifurcation proofs.

Cycle-to-cycle convergence and trajectory separation are reported at Rsys=1.24, 1.32 and 1.40. Fixed-volume transverse Poincaré multipliers are estimated at epsilon=1e-5, 1e-6 and 1e-7. See current outputs in `results/processed/`.
