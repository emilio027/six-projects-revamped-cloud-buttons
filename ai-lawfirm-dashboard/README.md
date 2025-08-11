
<p align="left">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.11-blue.svg"></a>
  <a href="#"><img alt="License" src="https://img.shields.io/badge/License-MIT-green.svg"></a>
  <a href="https://github.com/emilio027/ai-lawfirm-dashboard/actions"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/emilio027/ai-lawfirm-dashboard/ci.yml?label=CI"></a>
  <a href="https://github.com/emilio027/ai-lawfirm-dashboard/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/emilio027/ai-lawfirm-dashboard"></a>
  <a href="#"><img alt="Code style" src="https://img.shields.io/badge/style-ruff-informational"></a>
</p>

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/emilio027/ai-lawfirm-dashboard/blob/main/notebooks/quickstart.ipynb) [![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/emilio027/ai-lawfirm-dashboard/main/app.py)


![Preview](docs/img/preview.png)

    # AI Law Firm Workflow Automation Dashboard (Streamlit)

    ## Executive Summary
    Executive-grade legal operations dashboard that unifies matters, billable utilization, WIP/A/R aging,
deadline risk, and revenue by client/practice. Built with Streamlit and a clean ETL so partners and
operations get decision-ready KPIs in one minimal, Japanese-inspired interface.

    **ATS Keywords:** Python, SQL, Power BI, Tableau, Pandas, NumPy, scikit-learn, ETL, data pipeline, automation, business intelligence, KPI dashboard, predictive modeling, time series forecasting, feature engineering, stakeholder management, AWS, GitHub Actions, Streamlit, Prophet, SARIMAX, SHAP, risk analytics, calibration, cross-validation, A/B testing

    ## Skills & Tools
    - Streamlit
- Python
- Pandas
- SQL (SQLite/Postgres)
- ETL
- Automation
- KPI dashboard
- GitHub Actions
- Data Quality Checks

    ## Deliverables
    - Streamlit web app with executive tiles and drill-down filters (attorney, practice, date)
- ETL that ingests CSV/APIs (e.g., billing/case systems) into clean relational tables
- Automated refresh via cron or GitHub Actions; logs + data-quality checks
- Report including ROI model (utilization ↑, collections cycle ↓) and risk alert playbooks

    ## Key Metrics / Evaluation
    - Active & closing matters
- Billable utilization vs target
- Revenue by client/practice
- WIP/A/R aging
- Deadlines due in ≤7/14/30 days

    ## How to Run
    ```bash
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    make data
    make report
    ```
    *Law Firm demo:* `streamlit run app.py`

    ## Impact Highlights (from my work history)
    - Saved $3M by automating workflows and migrating Excel processes to SAP HANA at NRG
- Resolved data issues saving $500k annually at CenterPoint Energy
- Improved stakeholder transparency by 15% via SQL + Power BI/Tableau dashboards at Robin Hood
- Scaled an AI automation agency from $750 to $28k weekly revenue as Founder/CEO

    ## Repo Structure
    ```
    src/  notebooks/  data/{raw,processed}  models/  scripts/  tests/  docs/img/  reports/
    ```
