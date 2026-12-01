# Execution protocol and continuation definitions

All production runs use the single parameter set in `configs/baseline_params.yaml`: V_total=1000.0 mL active stressed volume, alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s.

## Forward and reverse continuation
The coarse sweep uses Rsys=0.80–2.00 mmHg·s/mL in 0.02 increments and 300 s per point in the full workflow. Forward continuation begins at the low-Rsys endpoint; reverse continuation is independently initialized at the high-Rsys endpoint. The fine diagnostic sweep uses 0.01 increments.

Observed fine-grid transition intervals:
- Decreasing-Rsys (reverse) transition: [0.930, 0.940] mmHg·s/mL.
- Increasing-Rsys (forward) transition: [1.400, 1.410] mmHg·s/mL.

These intervals depend on the sweep protocol and MAP-jump detection criterion. They are numerical continuation thresholds, not formally established saddle-node bifurcations.

## Coexisting responses and stability
At Rsys=1.24, 1.32 and 1.40, both initial branches are independently integrated to assess cycle convergence and trajectory separation. Fixed-volume transverse multipliers are estimated from the reduced Poincaré map at epsilon=1e-5, 1e-6 and 1e-7. Sensitivity is reported rather than hidden.

## Perturbations
Volume perturbations are compensated through venous pressure to preserve V_total. They are finite perturbation/recovery experiments and do not constitute a complete basin-of-attraction map.
