# Reproducibility protocol

The canonical numerical source is `simulations/run_fast_rk4_audit.py`. The locked parameter set is defined in `configs/baseline_params.yaml` and uses V_total=1000.0 mL active stressed volume (not total anatomical blood volume), alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s.

The full workflow uses 300 s per coarse continuation point, Rsys=0.80–2.00 mmHg·s/mL and 0.02 increments. The fine diagnostic grid uses 0.01 increments. Observed intervals are [0.930, 0.940] for decreasing Rsys and [1.400, 1.410] for increasing Rsys. These are protocol-dependent numerical transition brackets, not proven codimension-one saddle-node bifurcations.

The fixed-phase Poincaré map is reduced to the two-dimensional fixed-volume manifold. Physical transverse multipliers are evaluated with central differences at epsilon=1e-5, 1e-6 and 1e-7. The output records sensitivity because ideal-diode valve crossings are piecewise smooth.

At Rsys=1.40, the model-derived upper compensated branch has MAP=104.67 mmHg and CO=4.17 L/min; the lower hypotensive/low-output branch has MAP=75.12 mmHg and CO=2.89 L/min. Coronary flow and myocardial oxygen delivery are not modeled, so coronary hypoperfusion is not directly established.

All results are model-derived and not clinical validation.
