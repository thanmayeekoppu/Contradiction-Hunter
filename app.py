
import streamlit as st
import re
import json
import html
from datetime import datetime
from collections import defaultdict
import pandas as pd

st.set_page_config(
    page_title="Contradiction Hunter",
    page_icon="🔎",
    layout="wide"
)

# =====================================================
# COMPLETE DARK THEME
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    color-scheme: dark;
    --bg: #0B1020;
    --panel: #131E34;
    --panel2: #192640;
    --border: #35486B;
    --white: #F4F7FF;
    --muted: #B7C5DE;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background: var(--bg) !important;
    color: var(--white) !important;
}

.stApp p, .stApp span, .stApp label,
.stApp li, .stApp h1, .stApp h2,
.stApp h3, .stApp h4, .stApp h5 {
    color: var(--white);
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #111A30 !important;
    border-right: 1px solid #25324D;
}

section[data-testid="stSidebar"] * {
    color: #F4F7FF !important;
}

/* HERO */
.hero {
    background: linear-gradient(120deg,#172747,#202D50 55%,#39275D);
    border: 1px solid #35466C;
    border-radius: 22px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 38px;
    color: #FFFFFF !important;
    margin: 0;
}

.hero p {
    color: #DCE5FA !important;
    font-size: 15px;
}

.eyebrow {
    color: #B6C5FF !important;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

/* METRICS */
.metric {
    background: #141F36;
    border: 1px solid #2A3958;
    border-radius: 16px;
    padding: 19px;
    min-height: 115px;
}

.metric-label {
    color: #C1CDE5 !important;
    font-size: 13px;
}

.metric-value {
    color: #FFFFFF !important;
    font-family: 'Space Grotesk';
    font-size: 31px;
    font-weight: 700;
    margin-top: 8px;
}

/* PANELS */
.panel {
    background: #131E34 !important;
    border: 1px solid #2B3A58;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
}

/* FINDINGS */
.finding {
    background: #192640 !important;
    border: 1px solid #394B70;
    border-left: 4px solid #F0B45B;
    border-radius: 12px;
    padding: 18px;
    margin: 14px 0;
}

.finding * {
    color: #F4F7FF !important;
}

.finding-title {
    color: #FFD18B !important;
    font-weight: 800;
    font-size: 16px;
}

.finding-detail {
    color: #E0E8F8 !important;
    font-size: 14px;
    margin-top: 9px;
}

/* EVIDENCE CARDS */
.evidence-card {
    background: #111D32 !important;
    border: 1px solid #405477;
    border-radius: 12px;
    padding: 15px;
    margin-top: 9px;
    color: #FFFFFF !important;
    line-height: 1.6;
}

.evidence-card * {
    color: #FFFFFF !important;
}

.evidence-label {
    color: #AFC0FF !important;
    font-weight: 700;
    font-size: 12px;
    margin-bottom: 7px;
}

/* TAGS */
.source-tag {
    display: inline-block;
    background: #26395D;
    color: #E1E9FF !important;
    padding: 5px 10px;
    border-radius: 7px;
    font-size: 12px;
    margin: 3px;
}

.small-note {
    color: #B7C5DE !important;
    font-size: 12px;
}

/* INPUTS */
.stTextArea textarea,
.stTextInput input {
    background: #101A2E !important;
    color: #FFFFFF !important;
    border: 1px solid #50658A !important;
    border-radius: 12px !important;
    caret-color: white !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #A9B7D0 !important;
}

.stTextArea label,
.stTextInput label {
    color: #FFFFFF !important;
}

/* SELECTS */
div[data-baseweb="select"] > div {
    background: #17243B !important;
    border-color: #50658A !important;
    color: #FFFFFF !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background: #17243B !important;
    color: #FFFFFF !important;
}

div[data-baseweb="popover"] *,
div[data-baseweb="menu"] *,
ul[role="listbox"] * {
    color: #FFFFFF !important;
}

li[role="option"] {
    background: #17243B !important;
    color: #FFFFFF !important;
}

li[role="option"]:hover {
    background: #34476A !important;
}

/* BUTTONS */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg,#6578F5,#8B5CF6) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button *,
.stDownloadButton > button * {
    color: #FFFFFF !important;
}

/* TABS */
button[data-baseweb="tab"],
button[data-baseweb="tab"] p {
    color: #EAF0FF !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #B9C5FF !important;
}

/* EXPANDERS */
[data-testid="stExpander"],
[data-testid="stExpander"] details {
    background: #131E34 !important;
    border: 1px solid #35486B !important;
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #FFFFFF !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    background: #192640 !important;
    border: 1px solid #405477 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #FFFFFF !important;
}

/* TABLE */
[data-testid="stDataFrame"] {
    background: #131E34 !important;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {
    color: #B7C5DE !important;
}

hr {
    border-color: #344461 !important;
}

::selection {
    background: #6578F5;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# FACT EXTRACTION
# =====================================================

MONTHS = (
    "January|February|March|April|May|June|July|August|"
    "September|October|November|December"
)


def extract_facts(text, source):
    facts = []

    def add(category, value, excerpt):
        facts.append({
            "category": category,
            "value": str(value),
            "source": source,
            "excerpt": excerpt.strip()
        })

    # DATE
    date_patterns = [
        r"\b\d{4}-\d{2}-\d{2}\b",
        r"\b\d{1,2}/\d{1,2}/\d{4}\b",
        rf"\b(?:{MONTHS})\s+\d{{1,2}},?\s+\d{{4}}\b"
    ]

    for pattern in date_patterns:
        for match in re.finditer(pattern, text, re.I):
            raw = match.group()

            try:
                if re.match(r"\d{4}-", raw):
                    normalized = datetime.strptime(
                        raw, "%Y-%m-%d"
                    ).date().isoformat()
                elif "/" in raw:
                    normalized = datetime.strptime(
                        raw, "%d/%m/%Y"
                    ).date().isoformat()
                else:
                    normalized = datetime.strptime(
                        raw.replace(",", ""), "%B %d %Y"
                    ).date().isoformat()
            except ValueError:
                continue

            excerpt = text[
                max(0, match.start()-65):
                min(len(text), match.end()+65)
            ]
            add("Date", normalized, excerpt)

    # TIME
    time_pattern = (
        r"\b(?:[01]?\d|2[0-3]):[0-5]\d\s*(?:AM|PM)?\b"
        r"|\b(?:1[0-2]|0?[1-9])\s*(?:AM|PM)\b"
    )

    for match in re.finditer(time_pattern, text, re.I):
        before = text[max(0, match.start()-25):match.start()].lower()

        if re.search(
            r"(around|about|approximately|roughly|near|nearly)\s*$",
            before
        ):
            continue

        excerpt = text[
            max(0, match.start()-65):
            min(len(text), match.end()+65)
        ]
        add("Time", match.group().strip().upper(), excerpt)

    # LOCATION
    location_pattern = (
        r"\b(?:at|inside|outside|near|in)\s+"
        r"(?:the\s+)?"
        r"([A-Z][A-Za-z]*(?:\s+[A-Z][A-Za-z]*){0,3})"
    )

    for match in re.finditer(location_pattern, text):
        location = match.group(1).strip()

        if location.lower() in {"the", "about", "around"}:
            continue

        excerpt = text[
            max(0, match.start()-55):
            min(len(text), match.end()+55)
        ]
        add("Location", location, excerpt)

    # QUANTITY
    quantity_pattern = (
        r"\b\d+(?:\.\d+)?\s*"
        r"(?:people|persons|individuals|boxes|packages|items|"
        r"vehicles|cars|doors|bags|kg|kilograms|meters|metres|"
        r"litres|liters|units|pieces)\b"
    )

    for match in re.finditer(quantity_pattern, text, re.I):
        excerpt = text[
            max(0, match.start()-60):
            min(len(text), match.end()+60)
        ]
        add("Quantity", match.group().strip(), excerpt)

    return facts


# =====================================================
# COMPARISON ENGINE
# =====================================================

def compare_facts(facts):
    grouped = defaultdict(list)

    for fact in facts:
        grouped[fact["category"]].append(fact)

    findings = []

    for category, items in grouped.items():
        sources = {item["source"] for item in items}
        values = {item["value"].lower() for item in items}

        if len(sources) >= 2 and len(values) >= 2:
            findings.append({
                "category": category,
                "items": items,
                "values": sorted(values),
                "sources": sorted(sources)
            })

    return findings


# =====================================================
# REUSABLE DARK EVIDENCE CARD
# =====================================================

def show_evidence(item):
    source = html.escape(item["source"])
    value = html.escape(item["value"])
    excerpt = html.escape(item["excerpt"])

    st.markdown(
        f"""
        <div class="evidence-card">
            <div class="evidence-label">
                ORIGINAL SOURCE EVIDENCE
            </div>
            <b>{source} — {value}</b>
            <p style="color:#FFFFFF !important; margin-top:10px;">
                {excerpt}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">FORENSIC ANALYSIS • FOR07</div>
    <h1>🔎 CONTRADICTION HUNTER</h1>
    <p>Cross-statement fact checking · Evidence comparison · Incident intelligence</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown("## 🔎 Contradiction Hunter")
    st.caption("Investigation workspace")
    st.divider()

    st.markdown("### Analysis categories")
    st.markdown("📅 Date comparison")
    st.markdown("🕒 Time comparison")
    st.markdown("📍 Location comparison")
    st.markdown("🔢 Quantity comparison")

    st.divider()
    st.markdown("### Workflow")
    st.markdown("1. Add statements")
    st.markdown("2. Extract reported facts")
    st.markdown("3. Compare across sources")
    st.markdown("4. Review original evidence")

    st.divider()
    st.caption("All findings require human review.")


# =====================================================
# STATEMENT WORKSPACE
# =====================================================

st.markdown("## 01 / Statement workspace")
st.caption(
    "Enter the statements you want to compare. "
    "Use fictional or authorized information."
)

col1, col2 = st.columns(2)

with col1:
    statement_a = st.text_area(
        "📄 Statement A",
        value="I arrived at the warehouse on 12/12/2026 at 9:15 PM. I was near the main gate. I saw 4 boxes.",
        height=180
    )

with col2:
    statement_b = st.text_area(
        "📄 Statement B",
        value="I arrived at the warehouse on 13/12/2026 at 10:40 PM. I was inside the storage room. I saw 7 boxes.",
        height=180
    )

statement_c = st.text_area(
    "📄 Statement C (optional)",
    value="",
    height=130,
    placeholder="Paste another statement here..."
)

statements = {}

if statement_a.strip():
    statements["Statement A"] = statement_a

if statement_b.strip():
    statements["Statement B"] = statement_b

if statement_c.strip():
    statements["Statement C"] = statement_c


# =====================================================
# ANALYZE
# =====================================================

if st.button("⚡ ANALYZE STATEMENTS", use_container_width=True):

    if len(statements) < 2:
        st.error("Please enter at least two statements.")
    else:
        all_facts = []

        for source, content in statements.items():
            all_facts.extend(extract_facts(content, source))

        findings = compare_facts(all_facts)

        st.session_state["facts"] = all_facts
        st.session_state["findings"] = findings
        st.session_state["statements"] = statements
        st.session_state["analyzed"] = True


# =====================================================
# RESULTS
# =====================================================

if st.session_state.get("analyzed", False):

    facts = st.session_state["facts"]
    findings = st.session_state["findings"]
    statements = st.session_state["statements"]

    st.divider()
    st.markdown("## 02 / Analysis overview")

    categories = set(f["category"] for f in facts)

    m1, m2, m3, m4 = st.columns(4)

    metrics = [
        ("Statements", len(statements)),
        ("Facts extracted", len(facts)),
        ("Potential differences", len(findings)),
        ("Categories checked", len(categories))
    ]

    for col, (label, value) in zip(
        [m1, m2, m3, m4], metrics
    ):
        with col:
            st.markdown(
                f'<div class="metric">'
                f'<div class="metric-label">{label}</div>'
                f'<div class="metric-value">{value}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown("")

    tab1, tab2, tab3, tab4 = st.tabs([
        "🚩 Findings",
        "🧾 Extracted facts",
        "🕒 Timeline",
        "📚 Evidence viewer"
    ])

    # FINDINGS
    with tab1:
        st.markdown("### Potential differences across statements")

        if not findings:
            st.markdown("""
            <div class="good">
                ✓ No cross-statement differences were detected
                in the extracted facts.
            </div>
            """, unsafe_allow_html=True)

        else:
            st.caption(
                "Differences are not proof of an inconsistency "
                "or wrongdoing."
            )

            for index, finding in enumerate(findings, 1):

                st.markdown(
                    f"""
                    <div class="finding">
                        <div class="finding-title">
                            ⚠ {index}. Potential {html.escape(finding["category"])} difference
                        </div>
                        <div class="finding-detail">
                            Reported values: {html.escape(", ".join(finding["values"]))}
                        </div>
                        <div class="finding-detail">
                            Sources: {html.escape(", ".join(finding["sources"]))}
                        </div>
                        <div class="finding-detail">
                            <b>Review status:</b> Needs Human Review
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Display every source in a dark card
                for item in finding["items"]:
                    show_evidence(item)

    # EXTRACTED FACTS
    with tab2:
        st.markdown("### Structured fact register")

        if facts:
            display_data = [
                {
                    "Category": f["category"],
                    "Reported value": f["value"],
                    "Source": f["source"],
                    "Evidence excerpt": f["excerpt"]
                }
                for f in facts
            ]

            st.dataframe(
                pd.DataFrame(display_data),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No supported facts were extracted.")

    # TIMELINE
    with tab3:
        st.markdown("### Incident timeline")

        timeline_items = [
            f for f in facts
            if f["category"] in ["Date", "Time"]
        ]

        if timeline_items:
            for item in timeline_items:
                show_evidence(item)
        else:
            st.markdown("""
            <div class="panel">
                No exact dates or times were detected.
            </div>
            """, unsafe_allow_html=True)

    # EVIDENCE VIEWER
    with tab4:
        st.markdown("### Original statement evidence")

        for source, content in statements.items():
            with st.expander(f"📄 {source}", expanded=True):
                st.markdown(
                    f"""
                    <div class="evidence-card">
                        {html.escape(content).replace(chr(10), '<br>')}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.caption(
            "Always verify extracted facts against the original statement."
        )

    # REPORT EXPORT
    st.divider()
    st.markdown("## 03 / Investigation report")

    report = {
        "project": "Contradiction Hunter",
        "problem_statement": "FOR07",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "statement_count": len(statements),
        "statements": statements,
        "extracted_facts": facts,
        "potential_differences": findings,
        "review_notice": (
            "All findings are potential differences and require "
            "human review. They are not proof of wrongdoing."
        )
    }

    json_report = json.dumps(
        report,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="⬇ Download analysis report (JSON)",
        data=json_report,
        file_name="contradiction_hunter_report.json",
        mime="application/json",
        use_container_width=True
    )

else:
    st.markdown("""
    <div class="panel">
        <h3>🧠 Ready for analysis</h3>
        <p>
            Add at least two statements and select Analyze Statements.
            The workspace will extract supported facts, compare reported
            values and display original evidence for review.
        </p>
    </div>
    """, unsafe_allow_html=True)
