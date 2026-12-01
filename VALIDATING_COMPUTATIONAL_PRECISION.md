# Computational precision and valve-switching sensitivity

The canonical model uses fixed-step RK4 (dt=0.001 s), integer-step phase indexing, compact-support 2π double-cosine activation and strict one-way ideal-diode valve flows. The valve laws are continuous and piecewise smooth, so finite-difference derivatives can depend on perturbation size near switching events.

The workflow compares physical transverse multipliers from the one-cycle Poincaré map restricted to the two-dimensional fixed-volume manifold at epsilon=1e-5, 1e-6 and 1e-7. The maximum multiplier spread and all multiplier moduli are reported. Sensitivity failure is not silently converted into a stability pass.

The exact invariant is V_LV+Ca·Pa+Cv·Pv=V_total=1000.0 mL active stressed volume; it is not total anatomical blood volume. Numerical convergence and stability checks are not clinical validation or formal bifurcation proof.
