from ml.predictor import predict_signal


MIN_GREEN = 18
MAX_GREEN = 40
MAX_WAIT_THRESHOLD = 90


def calculate_demand(vehicles, queue, waiting_time):
    # Normalize the inputs
    v = vehicles / 30
    q = queue / 30
    w = waiting_time / 120

    # Calculate demand score
    demand = 0.3 * v + 0.4 * q + 0.3 * w

    return demand


def decide_signal(ns_vehicles,ew_vehicles,ns_queue,ew_queue,ns_wait,ew_wait,ns_density,ew_density):

    # 1. Ask the ML model for its prediction
    prediction = predict_signal(
        ns_vehicles,
        ew_vehicles,
        ns_queue,
        ew_queue,
        ns_wait,
        ew_wait,
        ns_density,
        ew_density
    )

    # 2. Calculate demand for both directions(demand-> green duration)
    ns_demand = calculate_demand(
        ns_vehicles, ns_queue, ns_wait
    )

    ew_demand = calculate_demand(
        ew_vehicles, ew_queue, ew_wait
    )

    # 3. Apply fairness override
    if ns_wait >= MAX_WAIT_THRESHOLD and ns_wait > ew_wait:
        selected = "NS"

    elif ew_wait >= MAX_WAIT_THRESHOLD and ew_wait > ns_wait:
        selected = "EW"

    else:
        selected = prediction

    # 4. Calculate green duration
    total_demand = ns_demand + ew_demand

    if total_demand == 0:
        demand_share = 0.5

    elif selected == "NS":
        demand_share = ns_demand / total_demand

    else:
        demand_share = ew_demand / total_demand

    green_time = MIN_GREEN + (
        (MAX_GREEN - MIN_GREEN) * demand_share
    )

    # 5. Keep duration within safety bounds
    green_time = max(MIN_GREEN, min(MAX_GREEN, green_time))

    green_time = round(green_time)

    # 6. Return the decision
    return {
        "prediction": prediction,
        "selected": selected,
        "ns_demand": round(ns_demand, 3),
        "ew_demand": round(ew_demand, 3),
        "green_time": green_time
    }