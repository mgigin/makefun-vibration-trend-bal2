"""Label vibration traces by the shape of their excursion above a noise-adaptive threshold."""

import json, os
from statistics import median as med


def S(t, v):
    """Return (label, onset) for one trace; onset is None if no event."""
    peak = max(v)
    # Samples clearly above the noise floor.
    idx = [i for i, x in enumerate(v) if x > 0.1 * peak]
    if len(idx) < 15 or t[idx[-1]] - t[idx[0]] < 14:
        lab = "insufficient_data"
        return lab, None
    n = len(idx)
    q = n // 3
    # Baseline from the first third of the active stretch.
    ref = med(v[i] for i in idx[:q])
    s = [v[i] / ref for i in idx]
    # Threshold adapts to baseline noise.
    z = med(abs(x - 1) for x in s[:q])
    h = 1 + max(0.14, 3.8 * z)
    # First index that clears the threshold and stays clear.
    o = next((i for i in range(n - 1) if s[i] > h and med(s[i + 1:i + 9]) > h), -1)
    if o < 0:
        lab = "no_change"
        return lab, None
    # Not enough trace left after the onset to judge shape.
    if n - o < 6:
        mid = med(s[o:])
        if 2 < mid < 3:
            lab = "insufficient_data"
            return lab, None
        lab = "no_change"
        return lab, None
    # Step back to where the rise began (at most four steps).
    j = o
    while j > 0 and j > o - 4 and s[j - 1] > 1.05:
        j -= 1
    # Shape of the tail decides the label.
    p = s[o:]
    g = len(p) // 3
    la = med(p[-g:])
    lab = "no_change"
    if max(p) > 2 * la - 1 and max(la, s[-1]) < 1.4:
        lab = "spike_recovery"
    elif la / med(p[:q]) > h:
        lab = "sustained_rise"
    elif la > 1.12:
        lab = "step_stable"
    onset = (t[idx[j - 1]] + t[idx[j]]) / 2 if j > 0 else t[idx[0]]
    return lab, onset


def run_all():
    src = os.getenv("MAKEFUN_INPUT_DIR")
    dst = os.getenv("MAKEFUN_OUTPUT_DIR")
    for name in os.listdir(src):
        if ".in" in name:
            with open(os.path.join(src, name)) as f:
                obj = json.load(f)
            tt, vv = obj.values()
            lab, onset = S(tt, vv)
            with open(os.path.join(dst, name[:-2] + "out"), "w") as f:
                json.dump({"label": lab, "onset_time": onset}, f)


if __name__ == "__main__":
    run_all()
