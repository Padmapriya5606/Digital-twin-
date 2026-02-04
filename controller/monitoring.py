# monitoring.py

import random
from config.network_config import TOTAL_BANDWIDTH_MBPS

def collect_metrics(active_users: int):
    """
    Collect and return current network metrics.
    """

    # Simulate used bandwidth based on users
    used_bandwidth = min(
        TOTAL_BANDWIDTH_MBPS,
        round(active_users * random.uniform(0.8, 1.2), 2)
    )

    bandwidth_usage_ratio = round(
        used_bandwidth / TOTAL_BANDWIDTH_MBPS, 2
    )

    # Simulate delay and packet loss
    delay_ms = round(random.uniform(50, 200), 2)
    packet_loss_percent = round(random.uniform(0.0, 3.0), 2)

    metrics = {
        "active_users": active_users,
        "used_bandwidth_mbps": used_bandwidth,
        "bandwidth_usage": bandwidth_usage_ratio,
        "delay_ms": delay_ms,
        "packet_loss_percent": packet_loss_percent
    }

    return metrics
