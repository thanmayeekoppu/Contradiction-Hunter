import re

# Deliberately conservative: only explicit clock times are extracted.
TIME_PATTERN = re.compile(
    r"\b(?:at|around|by|about|approximately|reached|arrived(?:\s+at)?|left(?:\s+at)?)\s+"
    r"(\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?))",
    re.IGNORECASE
)

def extract_facts(text: str):
    facts = []
    for match in TIME_PATTERN.finditer(text):
        raw = match.group(1).strip()
        normalized = re.sub(r"\s+", " ", raw.upper().replace(".", ""))
        approximate = bool(re.search(r"\b(around|about|approximately)\b", text[max(0, match.start()-20):match.start()], re.I))
        facts.append({
            "type": "Time",
            "value": normalized,
            "certainty": "Uncertain / approximate" if approximate else "Explicit",
            "excerpt": text[max(0, match.start()-35):min(len(text), match.end()+35)].strip()
        })
    return facts
