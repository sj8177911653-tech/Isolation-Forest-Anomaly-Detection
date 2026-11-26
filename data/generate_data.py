

import os
import numpy as np
import pandas as pd

os.makedirs("data", exist_ok=True)

np.random.seed(42)

normal_data = np.random.normal(
    loc=0,
    scale=1,
    size=(500, 2)
)

anomalies = np.random.uniform(
    low=-6,
    high=6,
    size=(30, 2)
)

data = np.vstack([normal_data, anomalies])

df = pd.DataFrame(
    data,
    columns=["Feature_1", "Feature_2"]
)

df.to_csv("data/sample_anomalies.csv", index=False)

print("Sample dataset created successfully!")
print("Total records:", len(df))
