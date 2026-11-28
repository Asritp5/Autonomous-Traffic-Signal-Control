import numpy as np
import pandas as pd

np.random.seed(42)

NUM_SAMPLES = 10000

data = []
#queue          -> waiting vehicles 
#vehicle count  -> total vehicles 
#density        -> total vehicles density 

for _ in range(NUM_SAMPLES):

    # 1. Generate vehicle counts
    ns_vehicles = np.random.randint(0, 31)
    ew_vehicles = np.random.randint(0, 31)

    # 2. Generate queues correlated with vehicle counts (waiting vehicle count)
    ns_queue = np.random.randint(0, ns_vehicles + 1) if ns_vehicles > 0 else 0
    ew_queue = np.random.randint(0, ew_vehicles + 1) if ew_vehicles > 0 else 0

    # 3. Generate waiting times
    ns_wait = np.random.randint(0, 121) if ns_queue > 0 else 0
    ew_wait = np.random.randint(0, 121) if ew_queue > 0 else 0

    # 4. Generate traffic density (0 to 1)
    ns_density = min(1.0, ns_vehicles / 30 + np.random.uniform(-0.05, 0.05))
    ew_density = min(1.0, ew_vehicles / 30 + np.random.uniform(-0.05, 0.05))

    ns_density = max(0.0, ns_density)
    ew_density = max(0.0, ew_density)

    # 5. Normalize features for demand score (because the ranges are different to make them as equal weightage)
    ns_v = ns_vehicles / 30
    ew_v = ew_vehicles / 30

    ns_q = ns_queue / 30
    ew_q = ew_queue / 30

    ns_w = ns_wait / 120
    ew_w = ew_wait / 120

    # 6. Calculate demand scores
    ns_demand = 0.3 * ns_v + 0.4 * ns_q + 0.3 * ns_w
    ew_demand = 0.3 * ew_v + 0.4 * ew_q + 0.3 * ew_w

    # 7. Generate decision label using policy
    if ns_wait >= 90 and ns_wait > ew_wait:
        decision = "NS"

    elif ew_wait >= 90 and ew_wait > ns_wait:
        decision = "EW"

    elif ns_demand >= ew_demand:
        decision = "NS"

    else:
        decision = "EW"

    # 8. Store one sample
    data.append({
        "ns_vehicles": ns_vehicles,
        "ew_vehicles": ew_vehicles,
        "ns_queue": ns_queue,
        "ew_queue": ew_queue,
        "ns_wait": ns_wait,
        "ew_wait": ew_wait,
        "ns_density": ns_density,
        "ew_density": ew_density,
        "decision": decision
    })


# 9. Convert into a DataFrame
df = pd.DataFrame(data)

# 10. Save to CSV
df.to_csv("traffic_dataset.csv", index=False)

print(df.head(10))
print("\nDataset shape:", df.shape)
print("\nLabel distribution:")
print(df["decision"].value_counts())