function E_t = elastance_function(t, p)
    % Compact-support 2*pi double-cosine activation used by the canonical model.
    tc = mod(t, p.T);
    T_sys = 0.30 * p.T;
    if tc <= T_sys
        activation = 0.5 * (1.0 - cos(2.0 * pi * tc / T_sys));
    else
        activation = 0.0;
    end
    E_t = p.emin + (p.emax - p.emin) * activation;
end
