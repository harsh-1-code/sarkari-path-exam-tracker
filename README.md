# Sarkari Path — B.Tech Government Exam Tracker

Open `index.html` in a browser. It is a dependency-free static application: no build step, server or API key is required.

## What is included

- Search and filter by category, eligibility, and schedule confidence.
- Card view with exam purpose, eligibility warning, timeline and official links.
- Timeline view grouped by expected/official windows.
- National routes across GATE, PSU/research, UPSC, SSC, defence, banking, railways, NET/research, teaching and state-exam families.
- Honest labels for official dates, official tentative dates, annual planning windows and vacancy watchlists.

## Important data note

The app is seeded as of **21 December 2026**. Official dates are linked to the source body. “Annual window”, “watchlist” and state-level families are planning aids; they are not active notifications. Always open the official notice before applying, especially for final-year result cutoffs, branch matching, marks, age, medical and domicile rules.

## Run locally

```bash
streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud

Create a public GitHub repository from this folder, then choose `streamlit_app.py` as the app file. `requirements.txt` is included for the deployment environment.
