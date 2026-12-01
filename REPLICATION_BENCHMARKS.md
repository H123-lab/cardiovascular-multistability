# Reproduction benchmarks — current locked model

Historical benchmark values in earlier versions of this document are superseded and must not be used.

The canonical configuration is V_total=1000.0 mL active stressed volume, alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, compact-support 2π double-cosine activation and dt=0.001 s. The source is `simulations/run_fast_rk4_audit.py`.

At Rsys=1.40, the model-derived upper compensated response has MAP=104.67 mmHg and CO=4.17 L/min; the lower hypotensive/low-output response has MAP=75.12 mmHg and CO=2.89 L/min. The model does not represent coronary flow or myocardial oxygen delivery.

Fine-grid continuation observations: [0.930, 0.940] mmHg·s/mL (decreasing Rsys) and [1.400, 1.410] (increasing Rsys). These are protocol-dependent numerical brackets, not formal bifurcation points.

Use the latest generated files in `results/processed/` for all exact output values. Do not rely on legacy baseline, sweep or perturbation CSVs; those superseded root-level outputs have been removed.
