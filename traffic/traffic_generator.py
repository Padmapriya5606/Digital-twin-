# traffic_generator.py

import random
from .traffic_profiles import TRAFFIC_PROFILES

def generate_user_traffic(num_users):
    """
    Generate traffic types for each user in the network.
    """
    traffic_data = []

    traffic_types = list(TRAFFIC_PROFILES.keys())

    for user_id in range(1, num_users + 1):
        traffic_type = random.choice(traffic_types)

        traffic_data.append({
            "user_id": user_id,
            "traffic_type": traffic_type,
            "priority": TRAFFIC_PROFILES[traffic_type]["priority"],
            "bandwidth_demand": TRAFFIC_PROFILES[traffic_type]["avg_bandwidth"]
        })

    return traffic_data
