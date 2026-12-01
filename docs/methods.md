# Methods and numerical analysis

The canonical implementation is the Numba-accelerated fixed-step RK4 engine in `simulations/run_fast_rk4_audit.py`. It integrates [V_LV, Pa, Pv] using dt=0.001 s, T=0.80 s and T_sys=0.24 s. Cardiac phase is indexed by integer integration steps, including half-step phase evaluation at intermediate RK4 stages.

The model uses compact-support 2π double-cosine activation, strict one-way ideal-diode mitral and aortic valve flows, and the locked phenomenological afterload-dependent contractility relation documented in `docs/model_equations.md`.

Forward and reverse Rsys continuation use independent endpoint initializations. A MAP-jump criterion identifies numerical transition intervals on the selected grid. These are protocol-dependent continuation observations, not formal codimension-one saddle-node bifurcation proofs.

At selected Rsys values, independently initialized trajectories are integrated and compared for cycle-to-cycle convergence and pressure-trajectory separation. The one-cycle Poincaré map is finite-differenced on the two-dimensional fixed-V_total manifold. Physical transverse multipliers are evaluated at epsilon=1e-5, 1e-6 and 1e-7 to expose sensitivity around piecewise-smooth valve switching surfaces.

All outputs are model-derived. The model has no explicit coronary circulation or myocardial oxygen-delivery state and is not clinically validated.
