def linear_schedule(t, t_max, T_start, T_end):
    """
    線形アニーリング T(t)
    """
    return T_start + (T_end - T_start) * (t / t_max)
