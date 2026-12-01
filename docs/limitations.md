# Model scope and limitations

- This is a reduced-order, three-state, periodically forced computational model. It is not clinically validated or calibrated to an individual patient.
- V_total=1000.0 mL is the active stressed circulating volume represented by V_LV+Ca·Pa+Cv·Pv. It is not total anatomical blood volume.
- The model omits right ventricular mechanics, atria, pulmonary circulation, spatial vascular heterogeneity, arterial wave propagation, baroreflex/autonomic control, coronary circulation, coronary autoregulation and myocardial oxygen delivery.
- The lower branch is a model-derived hypotensive, low-output, perfusion-compromised regime. Coronary hypoperfusion, myocardial ischemia and tissue oxygen deficit are not directly simulated.
- Mitral and aortic valves use strict one-way ideal-diode flow laws. These are continuous, piecewise-smooth switching relations and omit valve inertia, regurgitation and leaflet mechanics.
- The afterload-dependent contractility relation is phenomenological. Its parameters are locked for reproducibility but have not been independently calibrated against coronary or clinical measurements.
- Continuation intervals depend on initial conditions, settling duration, parameter-grid resolution and the MAP-jump criterion. They are not formal analytical bifurcation locations.
- Finite-difference stability estimates can be sensitive near valve-switching surfaces. The workflow reports epsilon sensitivity at 1e-5, 1e-6 and 1e-7; sensitivity failure must be treated as unresolved.
- The model-derived operating regimes are hypotheses for further mathematical and experimental investigation, not established patient phenotypes.
