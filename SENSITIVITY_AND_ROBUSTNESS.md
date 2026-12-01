# Sensitivity and robustness — current evidence boundary

Historical numerical claims in this document refer to earlier model configurations and are superseded by the canonical audit.

The current locked configuration is V_total=1000.0 mL active stressed volume, alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s.

The canonical workflow checks baseline time-step sensitivity, volume conservation, cycle convergence, bidirectional continuation, branch separation, finite volume-compensated perturbations and reduced fixed-volume Poincaré-map multipliers at epsilon=1e-5, 1e-6 and 1e-7.

The fine-grid continuation brackets [0.930, 0.940] and [1.400, 1.410] mmHg·s/mL are numerical observations, not exact bifurcation thresholds. Claims about universal basin size, exact cusp boundaries or clinical robustness require additional evidence.
