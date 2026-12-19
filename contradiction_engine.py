def _minutes(value):
    import re
    m = re.match(r"(\d{1,2})(?::(\d{2}))?\s*(AM|PM)", value.upper())
    if not m:
        return None
    hour = int(m.group(1)) % 12
    minute = int(m.group(2) or 0)
    if m.group(3) == "PM":
        hour += 12
    return hour * 60 + minute

def compare_statements(facts_by_source):
    """Compare explicit times only; approximate values are excluded from automatic flags."""
    all_facts = []
    for source, facts in facts_by_source.items():
        for fact in facts:
            if fact["type"] == "Time" and fact["certainty"] == "Explicit":
                all_facts.append((source, fact))
    flags = []
    for i in range(len(all_facts)):
        for j in range(i + 1, len(all_facts)):
            source_a, a = all_facts[i]
            source_b, b = all_facts[j]
            if source_a == source_b:
                continue
            ma, mb = _minutes(a["value"]), _minutes(b["value"])
            if ma is not None and mb is not None and ma != mb:
                flags.append({
                    "type": "Time conflict",
                    "source_a": source_a, "source_b": source_b,
                    "value_a": a["value"], "value_b": b["value"],
                    "excerpt_a": a["excerpt"], "excerpt_b": b["excerpt"]
                })
    return flags
