import json
from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="Sarkari Path — B.Tech Exam Tracker",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data
def load_exams():
    data_path = Path(__file__).with_name("exam_data.json")
    return json.loads(data_path.read_text(encoding="utf-8"))


EXAMS = load_exams()
STATUS_LABELS = {
    "confirmed": "Official date",
    "tentative": "Official tentative",
    "annual": "Annual window",
    "watch": "Watchlist",
}
ELIGIBILITY_LABELS = {
    "final": "Final-year friendly",
    "degree": "Degree by cutoff",
    "subject": "Subject / branch specific",
    "pg": "Requires PG / higher study",
    "lower": "Also open with lower qualification",
}
CATEGORY_ORDER = [
    "Engineering & GATE",
    "PSU & Technical",
    "UPSC",
    "Defence & Uniformed",
    "SSC & Central",
    "Banking & Insurance",
    "Railways",
    "Research & NET",
    "State & Local",
    "Teaching",
]


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
    :root { --ink:#102033; --muted:#647285; --teal:#1b8b83; --navy:#0b1220; --line:#e5eaf0; }
    html, body, [class*="css"] { font-family:'DM Sans', sans-serif; }
    h1, h2, h3 { font-family:'Space Grotesk', sans-serif; letter-spacing:-.035em; }
    .hero { padding:16px 0 26px; }
    .eyebrow { color:#126c68; font-size:.72rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; }
    .hero h1 { font-family:'Space Grotesk'; font-size:clamp(2.4rem,5vw,4.7rem); line-height:.98; letter-spacing:-.06em; margin:.45rem 0 1rem; color:#102033; }
    .hero h1 span { color:#1b8b83; }
    .hero p { color:#647285; font-size:1.08rem; max-width:650px; }
    .notice { background:#eef7f6; border:1px solid #d8ece8; border-radius:12px; padding:12px 15px; color:#2c605d; font-size:.83rem; }
    .metric-card { background:#fff; border:1px solid #e5eaf0; border-radius:12px; padding:15px 17px; }
    .metric-number { font:700 1.8rem 'Space Grotesk'; color:#102033; }
    .metric-label { color:#647285; font-size:.77rem; }
    .exam-card { border:1px solid #e5eaf0; border-radius:14px; padding:17px; min-height:300px; margin-bottom:14px; background:#fff; }
    .exam-card:hover { border-color:#a9d7d0; }
    .chip { display:inline-block; border-radius:6px; padding:4px 7px; margin:0 5px 5px 0; background:#f4f6f8; color:#718094; font-size:.68rem; }
    .category-chip { background:#edf5f4; color:#126c68; font-weight:700; letter-spacing:.06em; text-transform:uppercase; }
    .status-chip { border:1px solid #e5eaf0; font-weight:700; }
    .status-confirmed { background:#edfbf4; color:#277d5a; border-color:#bfe5d4; }
    .status-tentative { background:#fff9ec; color:#967023; border-color:#f2dfb1; }
    .status-watch { background:#f6f5ff; color:#665eb6; border-color:#d7d5f2; }
    .eligibility { background:#f7f9fb; border-radius:9px; padding:10px; color:#435268; font-size:.78rem; margin:12px 0; }
    .timeline { font-size:.78rem; color:#102033; }
    .muted { color:#647285; font-size:.76rem; }
    .route { background:#eef6f4; border:1px solid #dcebe8; border-radius:12px; padding:17px; min-height:150px; }
    a { color:#126c68; }
    section[data-testid="stSidebar"] { background:#0b1220; }
    section[data-testid="stSidebar"] * { color:#eef5fb; }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">India · final-year B.Tech · government opportunities</div>
      <h1>Find your next <span>government exam.</span></h1>
      <p>One source-linked shortlist of national exams, PSU routes, research institutes, banks and technical recruitment for B.Tech students.</p>
    </div>
    <div class="notice"><strong>Read this first:</strong> final-year eligibility can depend on the result/degree cutoff in the notification. Dates marked annual or watchlist are planning windows, not official announcements. Updated 21 Dec 2026.</div>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:
    st.markdown("## Sarkari Path")
    st.caption("B.Tech government exam tracker")
    st.divider()
    query = st.text_input("Search", placeholder="GATE, BARC, RBI, ISRO…")
    category = st.selectbox("Category", ["All categories"] + CATEGORY_ORDER)
    eligibility = st.selectbox("Eligibility", ["Any eligibility"] + list(ELIGIBILITY_LABELS.values()))
    status = st.selectbox("Schedule status", ["Any status"] + list(STATUS_LABELS.values()))
    st.divider()
    st.caption("Official-first policy")
    st.caption("Every exam card links to an official portal or recruiting body. Always read the live notice before applying.")


final_year_count = sum(e["eligibilityType"] == "final" for e in EXAMS)
dated_count = sum(e["status"] in {"confirmed", "tentative"} for e in EXAMS)
metric_cols = st.columns(4)
for col, number, label in zip(
    metric_cols,
    [len(EXAMS), dated_count, final_year_count, len({e["category"] for e in EXAMS})],
    ["tracked routes", "official / tentative dates", "final-year friendly", "career lanes"],
):
    with col:
        st.markdown(f'<div class="metric-card"><div class="metric-number">{number}</div><div class="metric-label">{label}</div></div>', unsafe_allow_html=True)


def matches(exam):
    haystack = " ".join(
        [exam["name"], exam["org"], exam["category"], exam["eligibility"], *exam["tags"]]
    ).lower()
    category_ok = category == "All categories" or exam["category"] == category
    eligibility_value = next((key for key, value in ELIGIBILITY_LABELS.items() if value == eligibility), None)
    eligibility_ok = eligibility == "Any eligibility" or exam["eligibilityType"] == eligibility_value
    status_value = next((key for key, value in STATUS_LABELS.items() if value == status), None)
    status_ok = status == "Any status" or exam["status"] == status_value
    return (not query or query.lower() in haystack) and category_ok and eligibility_ok and status_ok


filtered = [exam for exam in EXAMS if matches(exam)]
st.caption(f"Showing {len(filtered)} of {len(EXAMS)} routes")


def card(exam):
    status_class = f"status-{exam['status']}"
    chips = "".join(f'<span class="chip">{tag}</span>' for tag in exam["tags"])
    st.markdown(
        f"""
        <div class="exam-card">
          <span class="chip category-chip">{exam['category']}</span>
          <span class="chip status-chip {status_class}">{STATUS_LABELS[exam['status']]}</span>
          <h3>{exam['name']}</h3>
          <div class="muted">{exam['org']}</div>
          <div class="eligibility"><strong>Eligibility:</strong> {exam['eligibility']}</div>
          <div class="timeline"><strong>Timeline:</strong> {exam['timeline']}</div>
          <div style="margin-top:10px">{chips}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    link_cols = st.columns([1, 1, 1])
    with link_cols[0]:
        st.link_button("Official site ↗", exam["link"], use_container_width=True)
    with link_cols[1]:
        st.link_button("Eligibility / notice ↗", exam["info"], use_container_width=True)
    with link_cols[2]:
        with st.expander("Why it matters"):
            st.write(exam["note"])


cards_tab, timeline_tab, plan_tab = st.tabs(["Exam cards", "Timeline", "Plan"])

with cards_tab:
    if not filtered:
        st.info("No matching exams. Try a broader search or change a filter.")
    else:
        for start in range(0, len(filtered), 3):
            cols = st.columns(3, gap="medium")
            for col, exam in zip(cols, filtered[start:start + 3]):
                with col:
                    card(exam)

with timeline_tab:
    groups = {}
    for exam in filtered:
        groups.setdefault(exam["month"], []).append(exam)
    if not groups:
        st.info("No timeline entries match the current filters.")
    else:
        for month, exams_in_month in groups.items():
            st.subheader(month)
            for exam in exams_in_month:
                st.markdown(
                    f"- **[{exam['name']}]({exam['link']})** · {exam['category']} · {exam['timeline']} · `{STATUS_LABELS[exam['status']]}`"
                )

with plan_tab:
    st.subheader("A practical 12-month plan")
    routes = [
        ("01 · Keep GATE central", "One score can open IIT/IISc PG admissions, several PSU shortlists, BARC screening and some research routes.", "GATE"),
        ("02 · Add one generalist exam", "UPSC CSE, SSC CGL, IBPS PO and RBI Grade B reward broad aptitude more than a specific engineering branch.", "Generalist"),
        ("03 · Keep research specific", "TIFR, JEST and CSIR-NET can be excellent, but each has a subject-board or higher-study condition.", "Research"),
    ]
    plan_cols = st.columns(3)
    for col, (title, text, label) in zip(plan_cols, routes):
        with col:
            st.markdown(f'<div class="route"><strong>{title}</strong><p class="muted">{text}</p><span class="chip">{label}</span></div>', unsafe_allow_html=True)
    st.warning("Do not treat a planning window as an open application. Verify the live notification, cutoff date, branch, marks, age, medical and domicile rules.")


st.divider()
st.markdown("**Scope:** major national and recurring routes for B.Tech final-year students, plus state-level exam families. The data is seeded as of 21 December 2026 and should be refreshed from official notifications before each application.")
