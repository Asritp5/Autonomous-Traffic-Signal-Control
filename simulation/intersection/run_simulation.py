
import traci
import os

from traffic.simulation_state import update_state
from simulation.intersection.traffic_reader import get_traffic_metrics
from agent.controller import decide_signal, MIN_GREEN


# SUMO configuration path
sumo_config = os.path.abspath(
    "simulation/intersection/simulation.sumocfg"
)


# 1. Start SUMO-GUI and establish TraCI connection
traci.start([
    "sumo-gui",
    "-c", sumo_config,
    "--start",
    "--delay", "200",
    "--quit-on-end", "false"
])


last_controlled_phase = None
green_start_time = 0
early_switch_requested = False

last_decision = {}
applied_green_duration = 0

last_simulation_time = 0


# 2. Simulation loop
try:

    for step in range(600):

        traci.simulationStep()

        current_time = traci.simulation.getTime()
        last_simulation_time = current_time

        phase = traci.trafficlight.getPhase("center")

        # Read live traffic metrics every second
        ns, ew = get_traffic_metrics()


        # -----------------------------------------------
        # 3. NEW GREEN PHASE: INVOKE THE ML AGENT
        # -----------------------------------------------

        if phase in (0, 2) and phase != last_controlled_phase:

            decision = decide_signal(
                ns_vehicles=ns["vehicles"],
                ew_vehicles=ew["vehicles"],
                ns_queue=ns["queue"],
                ew_queue=ew["queue"],
                ns_wait=ns["waiting_time"],
                ew_wait=ew["waiting_time"],
                ns_density=ns["density"],
                ew_density=ew["density"]
            )

            last_decision = decision

            current_direction = "NS" if phase == 0 else "EW"

            if decision["selected"] == current_direction:
                green_duration = decision["green_time"]
            else:
                green_duration = MIN_GREEN

            applied_green_duration = green_duration

            traci.trafficlight.setPhaseDuration(
                "center", green_duration
            )

            green_start_time = current_time
            early_switch_requested = False
            last_controlled_phase = phase

            print("\n--- AGENT CONTROL ---", flush=True)
            print("Current direction:", current_direction, flush=True)
            print("Agent prediction:", decision["prediction"], flush=True)
            print("Agent selected:", decision["selected"], flush=True)
            print("NS demand:", decision["ns_demand"], flush=True)
            print("EW demand:", decision["ew_demand"], flush=True)
            print("Applied green duration:", green_duration, flush=True)


        # -----------------------------------------------
        # 4. CONTINUOUS TRAFFIC MONITORING
        # -----------------------------------------------

        elif phase in (0, 2) and not early_switch_requested:

            if phase == 0:
                current_traffic = ns
                opposite_traffic = ew
                current_direction = "NS"
                opposite_direction = "EW"

            else:
                current_traffic = ew
                opposite_traffic = ns
                current_direction = "EW"
                opposite_direction = "NS"

            elapsed_green = current_time - green_start_time

            if (
                elapsed_green >= MIN_GREEN
                and current_traffic["vehicles"] == 0
                and current_traffic["queue"] == 0
                and (
                    opposite_traffic["vehicles"] > 0
                    or opposite_traffic["queue"] > 0
                )
            ):

                traci.trafficlight.setPhaseDuration("center", 1)

                early_switch_requested = True

                print("\n--- EARLY SWITCH REQUESTED ---", flush=True)
                print("Current direction:", current_direction, flush=True)
                print("Current direction is empty.", flush=True)
                print("Opposite direction:", opposite_direction, flush=True)
                print("Opposite direction has traffic.", flush=True)
                print("Yellow transition will follow.", flush=True)


        # -----------------------------------------------
        # 5. SIMULATION STATUS
        # -----------------------------------------------

        vehicle_count = traci.vehicle.getIDCount()

        print(
            f"Time: {current_time:.1f}s | "
            f"Phase: {phase} | "
            f"Vehicles: {vehicle_count}",
            flush=True
        )


        # -----------------------------------------------
        # 6. PUBLISH LIVE DATA FOR DJANGO
        # -----------------------------------------------

        if phase == 0:
            active_signal = "NS"
        elif phase == 2:
            active_signal = "EW"
        else:
            active_signal = "Transition"

        update_state({
            "running": True,
            "simulation_time": current_time,
            "active_signal": active_signal,
            "green_duration": applied_green_duration,

            "ns_vehicles": ns["vehicles"],
            "ew_vehicles": ew["vehicles"],

            "ns_queue": ns["queue"],
            "ew_queue": ew["queue"],

            "ns_wait": ns["waiting_time"],
            "ew_wait": ew["waiting_time"],

            "ns_density": ns["density"],
            "ew_density": ew["density"],

            "prediction": last_decision.get("prediction", "N/A"),
            "selected": last_decision.get("selected", "N/A")
        })


except Exception as e:

    import traceback

    print("\n!!! SIMULATION EXCEPTION !!!", flush=True)
    print("Simulation time:", last_simulation_time, flush=True)
    print("Error:", repr(e), flush=True)

    traceback.print_exc()

    raise
finally:

    print("\n>>> PYTHON IS CLOSING TRACI NOW <<<", flush=True)

    traci.close()

    print("\n>>> TRACI CLOSED <<<", flush=True)

    update_state({
        "running": False
    })

