
import traci


NS_LANES = [
    "north_to_center_0",
    "north_to_center_1",
    "south_to_center_0",
    "south_to_center_1"
]

EW_LANES = [
    "east_to_center_0",
    "east_to_center_1",
    "west_to_center_0",
    "west_to_center_1"
]



def get_direction_metrics(lanes):
    vehicles = 0
    queue = 0
    waiting_times = []
    density_total = 0

    for lane in lanes:
        vehicle_ids = traci.lane.getLastStepVehicleIDs(lane)

        vehicles += len(vehicle_ids)
        queue += traci.lane.getLastStepHaltingNumber(lane)

        # SUMO returns occupancy as a percentage.
        density_total += traci.lane.getLastStepOccupancy(lane) / 100

        for vehicle_id in vehicle_ids:
            waiting_times.append(
                traci.vehicle.getWaitingTime(vehicle_id)
            )

    avg_wait = (
        sum(waiting_times) / len(waiting_times)
        if waiting_times else 0
    )

    avg_density = density_total / len(lanes)

    return {
        "vehicles": vehicles,
        "queue": queue,
        "waiting_time": round(avg_wait, 2),
        "density": round(avg_density, 3)
    }


def get_traffic_metrics():
    ns = get_direction_metrics(NS_LANES)
    ew = get_direction_metrics(EW_LANES)

    return ns, ew
