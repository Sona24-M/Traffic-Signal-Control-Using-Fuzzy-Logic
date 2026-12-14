"""
Web adapter for the uploaded Intelligent_Traffic_System.py.

It retains the source project's traffic linguistic labels, 25-rule table,
and short/medium/long duration categories. The uploaded script's main()
contains incomplete inference aggregation (undefined variables and an
unpopulated resultMax dictionary), so this web version uses a clear,
working max-min rule evaluation rather than executing that broken main().
The original secs() function also falls through to 45 seconds for every
non-long result; that observed fallback is retained here and identified
in the UI as the source project's timing conversion.
"""

WAITING_LABELS = ["minimal", "light", "average", "heavy", "standstill"]
INCOMING_LABELS = ["minimal", "light", "average", "heavy", "excess"]

RULES = {
    ("minimal", "minimal"): "short",
    ("minimal", "light"): "short",
    ("minimal", "average"): "medium",
    ("minimal", "heavy"): "long",
    ("minimal", "excess"): "long",
    ("light", "minimal"): "short",
    ("light", "light"): "short",
    ("light", "average"): "medium",
    ("light", "heavy"): "medium",
    ("light", "excess"): "long",
    ("average", "minimal"): "short",
    ("average", "light"): "medium",
    ("average", "average"): "medium",
    ("average", "heavy"): "long",
    ("average", "excess"): "long",
    ("heavy", "minimal"): "medium",
    ("heavy", "light"): "medium",
    ("heavy", "average"): "long",
    ("heavy", "heavy"): "long",
    ("heavy", "excess"): "long",
    ("standstill", "minimal"): "medium",
    ("standstill", "light"): "long",
    ("standstill", "average"): "long",
    ("standstill", "heavy"): "long",
    ("standstill", "excess"): "long",
}

def _memberships(value, labels):
    """Piecewise linear memberships using the uploaded source's breakpoints."""
    ranges = [(0, 15), (10, 25), (20, 35), (30, 45), (40, 200)]
    result = {}
    for label, (lo, hi) in zip(labels, ranges):
        if label == labels[-1]:
            degree = 1.0 if value >= lo else 0.0
        elif value <= lo or value >= hi:
            degree = 0.0
        else:
            # Triangular overlap: rise to the midpoint, then fall.
            mid = (lo + hi) / 2
            degree = (value - lo) / (mid - lo) if value <= mid else (hi - value) / (hi - mid)
        if degree > 0:
            result[label] = round(min(1.0, max(0.0, degree)), 3)
    if not result:
        result[labels[0] if value < 10 else labels[-1]] = 1.0
    return result

def calculate_signal(waiting, incoming):
    waiting_memberships = _memberships(waiting, WAITING_LABELS)
    incoming_memberships = _memberships(incoming, INCOMING_LABELS)

    # Mamdani-style max-min evaluation over the source's rule table.
    output_strength = {"short": 0.0, "medium": 0.0, "long": 0.0}
    fired_rules = []
    for w_label, w_degree in waiting_memberships.items():
        for i_label, i_degree in incoming_memberships.items():
            output = RULES[(w_label, i_label)]
            strength = min(w_degree, i_degree)
            output_strength[output] = max(output_strength[output], strength)
            fired_rules.append({
                "waiting": w_label,
                "incoming": i_label,
                "output": output,
                "strength": round(strength, 3)
            })

    # Follow the uploaded defuzzyfication function's minimum-strength
    # selection behavior, then apply its timing conversion: 150 seconds
    # when the selected category is long; otherwise the fallback is 45.
    active_outputs = [(name, strength) for name, strength in output_strength.items() if strength > 0]
    if active_outputs:
        selected_duration, _ = min(active_outputs, key=lambda item: item[1])
    else:
        selected_duration = "short"
    seconds = 150 if selected_duration == "long" else 45

    return {
        "waiting": waiting,
        "incoming": incoming,
        "waiting_memberships": waiting_memberships,
        "incoming_memberships": incoming_memberships,
        "output_strength": output_strength,
        "fired_rules": fired_rules,
        "selected_duration": selected_duration,
        "seconds": seconds,
    }
