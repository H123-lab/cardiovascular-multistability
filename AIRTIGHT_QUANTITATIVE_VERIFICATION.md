# Quantitative verification status — supersedes historical claims

This file previously contained values from earlier model generations. Those values are not valid for the current locked configuration and must not be used as manuscript evidence.

The current locked parameters are V_total=1000.0 mL active stressed volume (not total anatomical blood volume), alpha=0.50, P_crit=50.0 mmHg, beta_R=40.0 mL/s, k_sig=2.0 mmHg, 2π double-cosine activation and dt=0.001 s. The canonical source is `simulations/run_fast_rk4_audit.py`.

Current observed fine-grid transition brackets are [0.930, 0.940] mmHg·s/mL (decreasing Rsys) and [1.400, 1.410] mmHg·s/mL (increasing Rsys). These are numerical continuation observations, not exact or formally proven saddle-node bifurcation locations.

At Rsys=1.40, the current model-derived upper branch is MAP=104.67 mmHg and CO=4.17 L/min; the lower branch is MAP=75.12 mmHg and CO=2.89 L/min. The lower branch is hypotensive/low-output. Coronary flow and myocardial oxygen delivery are not explicit model states.

Use current generated CSVs and logs in `results/processed/` for quantitative reporting. Do not rely on the historical numerical values previously recorded in this document.
