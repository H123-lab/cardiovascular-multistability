"""Canonical three-state cardiovascular equations for the secondary Python API."""
import numpy as np

def time_varying_elastance(t, p, P_a=None, Rsys=None):
    phase = float(t) % p["T"]
    t_sys = p.get("T_sys_fraction", 0.30) * p["T"]
    activation = 0.5 * (1.0 - np.cos(2.0*np.pi*phase/t_sys)) if phase <= t_sys else 0.0
    emax_eff = p["Emax"]
    if P_a is not None and Rsys is not None:
        drive = P_a - p["beta_R"]*Rsys - p["P_crit"]
        z = np.clip(drive/p["k_sig"], -50.0, 50.0)
        perf = p["alpha"] + (1.0-p["alpha"])/(1.0+np.exp(-z))
        emax_eff *= perf
    return p["Emin"] + (emax_eff-p["Emin"])*activation

def compute_derivatives(t, state_vector, Rsys, p):
    V_lv, P_a, P_v = state_vector
    E_t = time_varying_elastance(t, p, P_a=P_a, Rsys=Rsys)
    P_lv = E_t*(V_lv-p["V0"])
    q_mv = (P_v-P_lv)/p["R_mv"] if P_v>P_lv else 0.0
    q_av = (P_lv-P_a)/p["R_av"] if P_lv>P_a else 0.0
    q_sys = (P_a-P_v)/Rsys
    return np.array([q_mv-q_av, (q_av-q_sys)/p["Ca"], (q_sys-q_mv)/p["Cv"]])
