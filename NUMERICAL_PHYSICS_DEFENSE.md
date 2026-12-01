# Numerical physics: active stressed-volume conservation

The three-state closed-loop model has the invariant

V_total(t) = V_LV(t) + Ca·Pa(t) + Cv·Pv(t).

Here V_total=1000.0 mL is the active stressed circulating volume represented by the reduced-order compartments. It is not total anatomical blood volume.

The governing equations are:
- dV_LV/dt = Q_mv − Q_av
- dPa/dt = (Q_av − Q_sys)/Ca
- dPv/dt = (Q_sys − Q_mv)/Cv

Multiplying the second and third equations by Ca and Cv and adding gives:

dV_total/dt = (Q_mv−Q_av)+(Q_av−Q_sys)+(Q_sys−Q_mv)=0.

This is an exact continuous-equation identity. The numerical audit additionally records floating-point volume drift in the generated execution transcript. Conservation does not, by itself, establish the existence or stability of multiple attractors.
