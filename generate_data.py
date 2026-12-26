"""Create synthetic retail orders. Not real customer data."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
END = pd.Timestamp("2026-11-30")
rows = []
for customer in range(1, 2001):
    # Each customer has their own habits: order count, spend and how long ago they stopped
    orders = 1 + rng.poisson(rng.gamma(1.2, 4))
    spend = rng.lognormal(7, 0.6)
    quiet = min(int(rng.exponential(110)), 600)
    for _ in range(orders):
        day = END - pd.Timedelta(days=quiet + int(rng.integers(0, 365)))
        rows.append((customer, day.date(), round(spend * rng.lognormal(0, 0.35), 2)))

df = pd.DataFrame(rows, columns=["customer_id", "order_date", "amount"]).sort_values("order_date")
df.insert(0, "order_id", range(1, len(df) + 1))
path = Path(__file__).parent / "data" / "orders.csv"
df.to_csv(path, index=False)
print(len(df), "orders written")
