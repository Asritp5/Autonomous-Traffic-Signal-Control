
import subprocess
import sys
import os

simulation_process = None

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def start_simulation():
    global simulation_process

    if simulation_process is not None and simulation_process.poll() is None:
        return "Simulation is already running."

    command = [
        sys.executable,
        "-m",
        "simulation.intersection.run_simulation"
    ]

    log_path = os.path.join(PROJECT_ROOT, "simulation_debug.log")

    print("Starting SUMO process...")

    with open(log_path, "w", buffering=1) as log_file:
        simulation_process = subprocess.Popen(
            command,
            cwd=PROJECT_ROOT,
            stdout=log_file,
            stderr=subprocess.STDOUT
        )

    print("SUMO process PID:", simulation_process.pid)

    return "Simulation started."


def stop_simulation():
    global simulation_process

    if simulation_process is None or simulation_process.poll() is not None:
        return "Simulation is not running."

    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/PID", str(simulation_process.pid), "/T", "/F"],
            capture_output=True
        )
    else:
        simulation_process.terminate()
        simulation_process.wait()

    simulation_process = None

    return "Simulation stopped."


def get_simulation_status():
    global simulation_process

    if simulation_process is None:
        return "stopped"

    exit_code = simulation_process.poll()

    print("SUMO PID:", simulation_process.pid)
    print("SUMO EXIT CODE:", exit_code)

    if exit_code is None:
        return "running"

    print("SUMO PROCESS EXITED")
    print("Exit code:", exit_code)

    return "stopped"
