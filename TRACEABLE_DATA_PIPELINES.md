# Reproducible data pipeline

The canonical numerical source is `simulations/run_fast_rk4_audit.py`. It reads the locked model constants documented in `configs/baseline_params.yaml` and generates the reproducibility outputs under `results/processed/`.

The full GitHub Actions workflow executes the 300-s-per-point continuation audit, validates output dimensions and numerical checks, and uploads the generated files as a workflow artifact. The run metadata records the source commit and Python environment.

The workflow no longer depends on presentation PowerPoint files. Presentation alignment is a separate manuscript-production task and must not block numerical reproduction.

All numerical outputs are model-derived. V_total=1000.0 mL denotes active stressed volume, not total anatomical blood volume. Transition intervals are numerical continuation observations, not formal saddle-node bifurcation proofs.
