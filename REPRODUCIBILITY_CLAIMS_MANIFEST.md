# Reproducibility claims and interpretation manifest

## Locked configuration
The canonical workflow uses V_total=1000.0 mL active stressed circulating volume (not total anatomical blood volume), alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, compact-support 2π double-cosine activation, integer-step phase indexing and dt=0.001 s.

## Canonical executable
`simulations/run_fast_rk4_audit.py` is the production numerical source. MATLAB and secondary Python model implementations are maintained to match its equations and parameters. Historical scripts are not authoritative for locked results unless they explicitly implement this configuration and are revalidated.

## Continuation thresholds
Fine-grid numerical transition intervals:
- Reverse/decreasing-Rsys: [0.930, 0.940] mmHg·s/mL.
- Forward/increasing-Rsys: [1.400, 1.410] mmHg·s/mL.

These are observed continuation brackets obtained with the documented grid, settling protocol and MAP-jump criterion. They are not formally proven codimension-one saddle-node bifurcations. Midpoints 0.935 and 1.405 are descriptive summaries only.

## Coexisting responses
At Rsys=1.40, the upper compensated response has MAP=104.67 mmHg and CO=4.17 L/min. The lower hypotensive/low-output response has MAP=75.12 mmHg and CO=2.89 L/min. The lower response is not normotensive.

There is no explicit coronary-flow or myocardial oxygen-delivery state. Coronary hypoperfusion is not directly measured or established; “perfusion-compromised” is a qualified system-level interpretation.

## Stability calculation
The Poincaré map is a fixed-phase map for a periodically forced system. The exact volume invariant motivates calculation of physical transverse multipliers from the reduced two-dimensional map restricted to V_LV+Ca·Pa+Cv·Pv=V_total. Central differences at epsilon=1e-5, 1e-6 and 1e-7 are compared. Maximum absolute multiplier spread and all estimated moduli are recorded. Piecewise-smooth ideal-diode crossings remain a numerical sensitivity consideration.

All results are model-derived. Numerical periodicity, branch separation, perturbation responses and reduced-map multipliers do not constitute empirical validation, clinical calibration or formal analytical bifurcation proof.
