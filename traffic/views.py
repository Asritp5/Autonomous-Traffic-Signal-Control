from django.shortcuts import render, redirect

from .simulation_manager import (
    start_simulation,
    stop_simulation,
    get_simulation_status
)

from .simulation_state import read_state


def dashboard(request):

    if request.method == "POST":
        
        action = request.POST.get("action")
        print("DASHBOARD POST REQUEST:", action)
        if action == "start":
            start_simulation()

        elif action == "stop":
            stop_simulation()

        return redirect("dashboard")

    # Read the latest data published by SUMO
    simulation_data = read_state()

    # Default values before the simulation starts
    context = {
        "simulation_status": get_simulation_status(),
        "active_signal": simulation_data.get("active_signal", "--"),
        "green_duration": simulation_data.get("green_duration", 0),

        "ns_vehicles": simulation_data.get("ns_vehicles", 0),
        "ew_vehicles": simulation_data.get("ew_vehicles", 0),

        "ns_queue": simulation_data.get("ns_queue", 0),
        "ew_queue": simulation_data.get("ew_queue", 0),

        "ns_wait": simulation_data.get("ns_wait", 0),
        "ew_wait": simulation_data.get("ew_wait", 0),

        "prediction": simulation_data.get("prediction", "--"),
        "selected": simulation_data.get("selected", "--"),

        "simulation_time": simulation_data.get("simulation_time", 0),
    }

    return render(request, "traffic/dashboard.html", context)