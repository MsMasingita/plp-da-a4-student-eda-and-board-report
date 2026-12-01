# Exploratory Data Analysis & Board Reporting (PLP Data Analysis — Assignment 4)

This repository contains two end-to-end data analysis deliverables:
1. **Engagement 1 (`student_eda.ipynb`):** Exploratory Data Analysis (EDA) of 1,200 secondary school students (`student_performance.csv`, `seed = 55`) to guide the County Education Office learner-support budget proposal.
2. **Engagement 2 (`board_report.ipynb` & `dashboard.md`):** An executive one-page H1 2026 sales performance board report and live Looker Studio dashboard for **Duka Electronics** (`duka_sales.csv`, `seed = 2026`).

---

## Engagement 1: Five Key EDA Insights

1. **Study Hours Show the Strongest Behavioral Link to Performance:** Weekly `study_hours` correlates strongly with `average_score`, with an OLS trend-line slope of **1.18 points per additional weekly study hour** ($R^2 = 0.471$, explaining 47.1% of score variance), though association does not prove causation.
2. **Attendance Reinforces Achievement:** Higher `attendance_pct` consistently correlates with stronger results across Mathematics, English, and Science, whereas low attendance (`<=80%`) concentrates heavily inside the `At Risk` (< 60) band (7.8% of all learners overall).
3. **Persistent 10-Point School-Type Gap:** Private schools average **77.2**, outperforming Public Boarding (**72.1**) by 5.1 points and Public Day (**67.2**) by 10.0 points; multivariate pivot tables confirm this gap persists even within the same study-hour quartiles and attendance bands.
4. **Kisumu Has the Highest Share of At-Risk Learners:** **Kisumu** leads all six counties with **13.2%** of students in the `At Risk` band (more than triple Machakos at 4.2%, followed by Kiambu and Nakuru at 8.0%), identifying Kisumu Public Day schools as the top priority for remedial funding.
5. **Subject-Wide Consistency:** Mathematics, English, and Science scores correlate tightly with one another, indicating that struggling learners face cross-curricular academic barriers rather than isolated single-subject deficits.

---

## Engagement 2: Duka Electronics H1 2026 Board Report

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

### Board Summary

In the first half of 2026, Duka Electronics processed 1,000 customer orders across five branches, maintaining steady monthly sales momentum from January through June. However, revenue is heavily concentrated in two areas: Laptops and Phones generate the vast majority of total sales, while Nairobi alone accounts for roughly forty percent of company revenue. Although low-priced accessories such as Chargers and Headphones sell in comparable order quantities, they contribute minimal revenue, and regional branches outside Nairobi alongside digital channels remain under-leveraged. To maximize second-half growth, leadership should focus on three practical priorities: protect inventory availability for high-demand Laptops and Phones in Nairobi and Mombasa so stockouts never stall core revenue; introduce automatic checkout bundles pairing Laptops and Phones with Chargers and Headphones to lift average order values; and deploy targeted online promotions across Kisumu, Nakuru, and Eldoret to accelerate regional digital sales.

---

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Generate datasets (optional, as CSVs are included): `python generate_data.py`
3. Open and run `student_eda.ipynb` and `board_report.ipynb` from top to bottom.
4. View the live Looker Studio dashboard and filter screenshots in [`dashboard.md`](dashboard.md).
