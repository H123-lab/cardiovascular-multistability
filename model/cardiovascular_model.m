function dxdt = cardiovascular_model(t, x, Rsys, p)
    % Three-state periodically forced cardiovascular model.
    % Conserved active stressed volume: V_LV + Ca*P_a + Cv*P_v = p.Vtot.
    V_LV = x(1); P_a = x(2); P_v = x(3);
    % Phenomenological afterload-dependent contractility feedback.
    % This is not an explicit coronary-flow or myocardial oxygen-delivery model.
    drive = P_a - p.beta_R * Rsys - p.P_crit;
    perf = p.alpha + (1.0 - p.alpha) / (1.0 + exp(-drive / p.k_sig));
    p_eff = p;
    p_eff.emax = p.emax * perf;
    E = elastance_function(t, p_eff);
    P_LV = E * (V_LV - p.v0);
    [q_mv, q_av] = flow_and_valves(P_LV, P_a, P_v, p);
    q_sys = (P_a - P_v) / Rsys;
    dxdt = [q_mv-q_av; (q_av-q_sys)/p.Ca; (q_sys-q_mv)/p.Cv];
end
