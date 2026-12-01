# Parameter dictionary and units

All values refer to the locked configuration in `configs/baseline_params.yaml`.

| Symbol | Definition | Value | Units |
|---|---|---:|---|
| HR | Heart rate | 75 | beats/min |
| T | Cardiac period | 0.80 | s |
| T_sys | Systolic activation duration | 0.24 | s |
| Emax | Maximum LV elastance before feedback scaling | 2.0 | mmHg/mL |
| Emin | Minimum LV elastance | 0.06 | mmHg/mL |
| V0 | Unstressed LV reference volume | 10 | mL |
| Ca | Arterial compliance | 1.5 | mL/mmHg |
| Cv | Venous compliance | 100 | mL/mmHg |
| Rav / Rmv | Aortic / mitral valve resistance | 0.01 / 0.008 | mmHg·s/mL |
| V_total | Active stressed circulating volume invariant | 1000.0 | mL |
| P_crit | Feedback pressure threshold | 50.0 | mmHg |
| k_sig | Feedback sigmoid pressure scale | 2.0 | mmHg |
| alpha | Basal feedback factor | 0.50 | dimensionless |
| beta_R | Coefficient multiplying Rsys in feedback offset | 40.0 | mL/s |
| Rsys | Systemic resistance reference | 1.40 | mmHg·s/mL |
| dt | Canonical time step | 0.001 | s |

The invariant is V_LV + Ca·Pa + Cv·Pv = V_total. Here V_total denotes active stressed volume in the reduced-order circuit, not total anatomical blood volume. beta_R has units mL/s because beta_R·Rsys must have pressure units.

The afterload feedback is phenomenological. It does not calculate coronary blood flow or myocardial oxygen delivery. No empirical or patient-level calibration is implied.
