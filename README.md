# Exploratory Data Analysis & Board Reporting (PLP Data Analysis — Assignment 4)

This repository contains two end-to-end data analysis deliverables:

1. **Engagement 1 (`student_eda.ipynb`):** Exploratory Data Analysis (EDA) of 1,200 secondary school students (`seed = 55`) to guide the County Education Office's learner-support budget proposal.
2. **Engagement 2 (`board_report.ipynb` & `dashboard.md`):** An executive one-page H1 2026 sales performance board report and live Looker Studio dashboard for **Duka Electronics** (`seed = 2026`).

---

## Engagement 1: Five Key EDA Insights

1. **Study Hours Drive Academic Performance:** Weekly `study_hours` shows the strongest positive association with `average_score`, with every additional hour of weekly study lifting expected average scores along a clear upward linear trend (though association does not prove causation).
2. **Attendance Reinforces Achievement:** Higher `attendance_pct` consistently correlates with stronger results across Mathematics, English, and Science, whereas chronic absenteeism clusters heavily inside the `At Risk` (< 60) band.
3. **Persistent School-Type Performance Gap:** Students in Private and Public Boarding schools outperform peers in Public Day schools, and multivariate pivot tables confirm this gap persists even within the same study-hour quartiles and attendance bands.
4. **Geographic Concentration of At-Risk Learners:** `At Risk` learners are disproportionately concentrated in under-resourced counties and Public Day schools, identifying clear priority targets for remedial funding.
5. **Subject-Wide Consistency:** Mathematics, English, and Science scores correlate strongly with one another, indicating that struggling learners face cross-curricular academic barriers rather than isolated single-subject deficits.

---

## Engagement 2: Duka Electronics H1 2026 Board Report

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

### Board Summary

In the first half of 2026, Duka Electronics processed 1,000 customer orders across five branches, maintaining steady monthly sales momentum from January through June. However, revenue is heavily concentrated in two areas: Laptops and Phones generate the vast majority of total sales, while Nairobi alone accounts for roughly forty percent of company revenue. Although low-priced accessories such as Chargers and Headphones sell in comparable order quantities, they contribute minimal revenue, and regional branches outside Nairobi alongside digital channels remain under-leveraged. To maximize second-half growth, leadership should focus on three practical priorities: protect inventory availability for high-demand Laptops and Phones in Nairobi and Mombasa so stockouts never stall core revenue; introduce automatic checkout bundles pairing Laptops and Phones with Chargers and Headphones to lift average order values; and deploy targeted online promotions across Kisumu, Nakuru, and Eldoret to accelerate regional digital sales.

---

## Repository Structure

```text
plp-da-a4-student-eda-and-board-report/
├── student_eda.ipynb              # Engagement 1: 5-step EDA, pivot tables, trend line & insights
├── board_report.ipynb             # Engagement 2: SCR storyboard, chart makeover & board report
├── dashboard.md                   # Interactive Looker Studio dashboard link & screenshots
├── generate_data.py               # Reproducible dataset generators (seed 55 & seed 2026)
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation, 5 EDA insights & Board Summary
├── figures/                       # Saved EDA charts, before/after makeover & dashboard views
│   ├── bar_county_at_risk.png
│   ├── box_score_by_school_type.png
│   ├── hist_average_score.png
│   ├── before.png
│   ├── after.png
│   ├── dashboard_overview.png
│   └── dashboard_filtered.png
└── reports/
    └── duka_board_report.png      # Single-page H1 2026 executive board report
```
