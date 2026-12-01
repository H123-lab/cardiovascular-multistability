# Volume conservation and model interpretation

The conserved scalar in this three-compartment model is

V_total = V_LV + Ca·Pa + Cv·Pv = 1000.0 mL.

It represents active stressed volume in the reduced-order circuit. It is not the total anatomical circulating blood volume and should not be compared directly with a whole-body blood-volume estimate.

From the governing equations:
dV_LV/dt = Q_mv−Q_av,
Ca·dPa/dt = Q_av−Q_sys,
Cv·dPv/dt = Q_sys−Q_mv.

Summing the three terms yields dV_total/dt=0. This proves conservation for the continuous equations; the numerical integration transcript separately reports observed floating-point drift.

The invariant is not proof of multistability, orbital stability or clinical validity. Those questions require independent periodic-response, reduced Poincaré-map and experimental validation.
