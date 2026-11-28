from agent.controller import decide_signal


result = decide_signal(
    ns_vehicles=20,
    ew_vehicles=5,
    ns_queue=12,
    ew_queue=2,
    ns_wait=45,
    ew_wait=15,
    ns_density=0.65,
    ew_density=0.20
)

print("Agent decision:", result)