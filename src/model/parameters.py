"""Canonical parameter dictionary for the secondary Python reference implementation."""

def get_baseline_parameters():
    return {
        "HR": 75.0, "T": 0.80, "T_sys_fraction": 0.30,
        "Emax": 2.0, "Emin": 0.06, "V0": 10.0,
        "Ca": 1.5, "Cv": 100.0, "Vtot": 1000.0,
        "R_av": 0.01, "R_mv": 0.008,
        "P_crit": 50.0, "k_sig": 2.0, "alpha": 0.50, "beta_R": 40.0,
        "dt": 0.001, "tsim": 300.0,
    }
