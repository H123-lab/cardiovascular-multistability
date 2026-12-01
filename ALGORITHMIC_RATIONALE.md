# Numerical integration rationale

The canonical implementation uses fixed-step classical RK4 with dt=0.001 s, T=0.80 s and integer-step cardiac phase indexing. The elastance activation is compact-support 2π double-cosine. Mitral and aortic valve flows use continuous but piecewise-smooth ideal-diode laws.

Fixed-step integration provides a reproducible time grid and consistent sampling of the periodic forcing. This choice does not, by itself, prove that valve-crossing errors are negligible or that a computed orbit is stable. The workflow therefore includes time-step comparison, cycle-to-cycle diagnostics, volume-invariant checks and a reduced fixed-volume Poincaré-map sensitivity calculation at epsilon=1e-5, 1e-6 and 1e-7.

The invariant V_LV+Ca·Pa+Cv·Pv=V_total=1000.0 mL represents active stressed circulating volume, not total anatomical blood volume.

Continuation transition intervals are numerical observations, not formal saddle-node bifurcation proofs. The model is not clinically validated.
