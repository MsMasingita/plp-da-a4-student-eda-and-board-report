import numpy as np
import pandas as pd


def generate_duka_sales(seed: int = 2026, n: int = 1000) -> pd.DataFrame:
    """Generate reproducible H1 2026 sales data for Duka Electronics."""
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
    df = generate_duka_sales()
    df.to_csv("duka_sales.csv", index=False)
    print(f"Generated {len(df):,} rows | Total H1 Revenue (KES): {df['revenue'].sum():,}")
