# Locked model parameters and interpretation

The values below define the locked reduced-order model. They are model inputs, not patient-specific calibration.

| Parameter | Symbol | Value | Units |
|---|---|---:|---|
| Heart rate | HR | 75 | beats/min |
| Cardiac period | T | 0.80 | s |
| Systolic activation duration | T_sys | 0.24 | s |
| Maximum LV elastance | Emax | 2.0 | mmHg/mL |
| Minimum LV elastance | Emin | 0.06 | mmHg/mL |
| Unstressed LV volume | V0 | 10 | mL |
| Arterial / venous compliance | Ca / Cv | 1.5 / 100 | mL/mmHg |
| Aortic / mitral resistance | Rav / Rmv | 0.01 / 0.008 | mmHg·s/mL |
| Active stressed circulating volume | V_total | 1000.0 | mL |
| Feedback factor | alpha | 0.50 | dimensionless |
| Feedback pressure threshold | P_crit | 50.0 | mmHg |
| Feedback pressure scale | k_sig | 2.0 | mmHg |
| Resistance feedback coefficient | beta_R | 40.0 | mL/s |

V_total is the active stressed volume represented by V_LV + Ca·Pa + Cv·Pv. It is not total anatomical blood volume.

At Rsys=1.40 mmHg·s/mL, the upper compensated branch has MAP=104.67 mmHg and CO=4.17 L/min. The lower hypotensive/low-output branch has MAP=75.12 mmHg and CO=2.89 L/min. The model has no explicit coronary flow, autoregulation or myocardial oxygen-delivery variables; coronary hypoperfusion is not directly established.

The model is not clinically validated. These values and branch labels describe the mathematical framework and must not be represented as empirically calibrated adult reference values.
