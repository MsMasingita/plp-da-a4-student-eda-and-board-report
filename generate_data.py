import numpy as np
import pandas as pd


def generate_student_performance(seed: int = 55, n: int = 1200) -> pd.DataFrame:
    """Generate reproducible secondary school student performance data (seed 55)."""
    rng = np.random.default_rng(seed)
    counties = ["Nairobi", "Kiambu", "Machakos", "Nakuru", "Kisumu", "Uasin Gishu"]
    school_types = ["Public Day", "Public Boarding", "Private"]
    genders = ["Female", "Male"]

    county = rng.choice(counties, n, p=[0.22, 0.18, 0.16, 0.16, 0.15, 0.13])
    school_type = rng.choice(school_types, n, p=[0.50, 0.32, 0.18])
    gender = rng.choice(genders, n, p=[0.51, 0.49])
    study_hours = np.round(np.clip(rng.normal(14.0, 4.5, n), 1.0, 32.0), 1)
    attendance_pct = np.round(np.clip(rng.normal(86.0, 8.5, n), 50.0, 100.0), 1)

    school_boost = np.where(school_type == "Private", 9.0, np.where(school_type == "Public Boarding", 4.5, 0.0))
    base_ability = 32.0 + 1.15 * study_hours + 0.22 * attendance_pct + school_boost

    math_score = np.round(np.clip(base_ability + rng.normal(0, 7.5, n), 15, 100), 1)
    english_score = np.round(np.clip(base_ability + 2.0 + rng.normal(0, 7.0, n), 18, 100), 1)
    science_score = np.round(np.clip(base_ability - 1.0 + rng.normal(0, 7.2, n), 15, 100), 1)

    return pd.DataFrame({
        "student_id": [f"STU{10001 + i}" for i in range(n)],
        "gender": gender,
        "county": county,
        "school_type": school_type,
        "study_hours": study_hours,
        "attendance_pct": attendance_pct,
        "math_score": math_score,
        "english_score": english_score,
        "science_score": science_score,
    })


def generate_duka_sales(seed: int = 2026, n: int = 1000) -> pd.DataFrame:
    """Generate reproducible H1 2026 sales data for Duka Electronics (seed 2026)."""
    rng = np.random.default_rng(seed)
    products = {
        "Phone": 15000,
        "Laptop": 65000,
        "Headphones": 2500,
        "Tablet": 28000,
        "Charger": 1200,
    }

    sales = pd.DataFrame({
        "order_id": range(1001, 1001 + n),
        "order_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D"),
        "branch": rng.choice(
            ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
            n,
            p=[0.4, 0.2, 0.15, 0.15, 0.1],
        ),
        "product": rng.choice(list(products), n),
        "quantity": rng.integers(1, 6, n),
        "channel": rng.choice(
            ["In-store", "Online", "Phone order"],
            n,
            p=[0.55, 0.35, 0.10],
        ),
    })
    sales["unit_price"] = sales["product"].map(products)
    sales["revenue"] = sales["quantity"] * sales["unit_price"]
    sales["month"] = sales["order_date"].dt.to_period("M").astype(str)
    return sales


if __name__ == "__main__":
    students = generate_student_performance()
    students.to_csv("student_performance.csv", index=False)
    sales = generate_duka_sales()
    sales.to_csv("duka_sales.csv", index=False)
    print(f"Generated student_performance.csv ({len(students):,} rows) and duka_sales.csv ({len(sales):,} rows).")
