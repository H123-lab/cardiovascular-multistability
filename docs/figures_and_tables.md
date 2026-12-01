# Figure and table interpretation notes

Figures and tables should be generated from the current `results/processed/` outputs produced by `simulations/run_fast_rk4_audit.py`. Historical figures and panels that show the former 1.20–1.60 mmHg·s/mL interval, a 0.40 width, 5000 mL volume or former baseline values are not synchronized with the locked model and must not be cited as current quantitative outputs without regeneration.

The current fine-grid continuation observations are [0.930, 0.940] mmHg·s/mL for decreasing Rsys and [1.400, 1.410] mmHg·s/mL for increasing Rsys. These are numerical transition brackets, not formal bifurcation points.

At Rsys=1.40, model-derived responses are MAP=104.67 mmHg / CO=4.17 L/min for the upper compensated branch and MAP=75.12 mmHg / CO=2.89 L/min for the lower hypotensive/low-output branch. The model does not explicitly represent coronary flow or myocardial oxygen delivery.
