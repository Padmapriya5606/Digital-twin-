# simulation_engine.py

import random

def simulate_strategy(strategy_name, metrics):
    """
    Simulate network performance for a given strategy.
    Returns simulated throughput, delay, and packet loss.
    """

    base_throughput = 50 * (1 - metrics["bandwidth_usage"])

    if strategy_name == "PRIORITY_BASED":
        throughput = base_throughput + random.uniform(8, 12)
        delay = random.uniform(40, 80)
        packet_loss = random.uniform(0.2, 0.8)

    elif strategy_name == "RATE_LIMITING":
        throughput = base_throughput + random.uniform(4, 7)
        delay = random.uniform(70, 120)
        packet_loss = random.uniform(0.8, 1.5)

    else:  # EQUAL_SHARING
        throughput = base_throughput + random.uniform(1, 3)
        delay = random.uniform(120, 180)
        packet_loss = random.uniform(1.5, 3.0)

    return {
        "throughput": round(throughput, 2),
        "delay": round(delay, 2),
        "packet_loss": round(packet_loss, 2)
    }
