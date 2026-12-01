# Numerical reproducibility protocol

## Locked integration settings
- Fixed-step classical fourth-order Runge–Kutta.
- Canonical time step 0.001 s.
- Cardiac period 0.80 s (800 steps/cycle); systolic activation duration 0.24 s (240 steps).
- Compact-support 2π double-cosine activation.
- Integer-step cardiac phase indexing, including half-step RK4 phases.
- Conserved active stressed volume 1000.0 mL.

## Periodicity and branch checks
The canonical workflow compares successive cardiac cycles after the configured settling period and reports full-precision Cycle_Diff values and trajectory separation for both independently initialized responses at Rsys=1.24, 1.32 and 1.40.

## Poincaré-map sensitivity
The Poincaré map is evaluated at a fixed cardiac phase. Since V_LV+Ca·Pa+Cv·Pv is invariant, physical transverse multipliers are computed from the reduced two-dimensional map restricted to the fixed-volume manifold. Central differences are repeated at epsilon=1e-5, 1e-6 and 1e-7. The generated CSV records both multipliers at each epsilon, maximum absolute multiplier spread and whether all estimated moduli remain below one. The ideal-diode valve law is piecewise smooth; sensitivity failure must be reported as unresolved.

## Continuation terminology
The fine-grid intervals [0.930, 0.940] (decreasing Rsys) and [1.400, 1.410] (increasing Rsys) are numerical observations under the stated initialization, settling duration, grid and MAP-jump criterion. They are not formal saddle-node bifurcation locations.

Workflow success verifies configured computational checks and output files; it does not establish clinical calibration or empirical validity.
