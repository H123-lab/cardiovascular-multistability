# Governing equations and sign conventions

## State and conserved volume

The state is x(t)=[V_LV(t), Pa(t), Pv(t)]. The active stressed-volume invariant is V_total=V_LV+Ca·Pa+Cv·Pv=1000.0 mL. This is the volume represented by the reduced-order compartments, not total anatomical blood volume.

## Time-varying elastance and feedback

P_LV(t)=E(t)[V_LV(t)−V0]. The compact-support 2π double-cosine activation is a(phase)=0.5[1−cos(2π·phase/T_sys)] for 0≤phase≤T_sys, and zero otherwise; T_sys=0.24 s.

drive=Pa−beta_R·Rsys−P_crit
perf=alpha+(1−alpha)/(1+exp(−drive/k_sig))
Emax,eff=Emax·perf
E(t)=Emin+(Emax,eff−Emin)·a(phase)

Locked feedback values are alpha=0.50, k_sig=2.0 mmHg, P_crit=50.0 mmHg and beta_R=40.0 mL/s.

## Flow laws

Q_av=max(P_LV−Pa,0)/Rav
Q_mv=max(Pv−P_LV,0)/Rmv
Q_sys=(Pa−Pv)/Rsys

## Coupled equations

dV_LV/dt=Q_mv−Q_av
dPa/dt=(Q_av−Q_sys)/Ca
dPv/dt=(Q_sys−Q_mv)/Cv

The equations conserve V_total at the continuous-equation level. The ideal-diode valve law is continuous but piecewise smooth at switching surfaces.

## Interpretation boundary

There is no explicit coronary compartment, coronary flow, autoregulation or myocardial oxygen-delivery state. The lower operating branch may be described as hypotensive, low-output and perfusion-compromised within the model; coronary hypoperfusion is not directly calculated.
