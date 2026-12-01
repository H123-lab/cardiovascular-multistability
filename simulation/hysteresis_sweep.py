"""
EXPERIMENT: BIDIRECTIONAL CONTINUATION & HYSTERESIS SEPARATION (Figures 4 & 5)
Tracks bidirectional afterload continuation and numerical transition brackets.
"""

import numpy as np
from src.model.parameters import get_baseline_parameters
from src.model.cardiovascular_model import run_rk4_integration
from src.utils import calculate_cycle_metrics

def run_hysteresis_experiment():
    print("--- Executing Bidirectional Continuation Sweeps ---")
    
    p = get_baseline_parameters()
    
    # Define systemic vascular resistance stepping array
    rsys_step_space = np.round(np.arange(0.80, 2.0001, 0.02), 2)
    
    map_forward_branch = []
    map_reverse_branch = []
    
    # 1. Forward Continuation Pass (Increasing Afterload Load)
    print("  Running Forward Afterload Progression Loop...")
    active_states = np.array([120.0, 135.0, (p["Vtot"] - 120.0 - p["Ca"] * 135.0) / p["Cv"]])  # Volume-conserving seed
    
    for current_rsys in rsys_step_space:
        history, time_array = run_rk4_integration(active_states, current_rsys, p)
        metrics = calculate_cycle_metrics(history, time_array, p)
        map_forward_branch.append(metrics["MAP"])
        active_states = history[:, -1]  # Continuity step seed pass
        
    # 2. Reverse Continuation Pass (Decreasing Afterload Load)
    print("  Running Reverse Afterload Regression Loop...")
    active_states = np.array([120.0, 135.0, (p["Vtot"] - 120.0 - p["Ca"] * 135.0) / p["Cv"]])  # Independently initialized reverse seed
    
    for current_rsys in reversed(rsys_step_space):
        history, time_array = run_rk4_integration(active_states, current_rsys, p)
        metrics = calculate_cycle_metrics(history, time_array, p)
        map_reverse_branch.insert(0, metrics["MAP"])  # Prepend to keep alignment indices
        active_states = history[:, -1]
        
    print("\n-> Continuation Analysis Completed.")
    print("Transitions are numerical continuation observations, not formal saddle-node bifurcation proofs.")

if __name__ == "__main__":
    run_hysteresis_experiment()
