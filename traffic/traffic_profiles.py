# traffic_profiles.py

# Traffic types used in the Wi-Fi network
TRAFFIC_PROFILES = {
    "ONLINE_CLASS": {
        "priority": "HIGH",
        "avg_bandwidth": 2.0   # Mbps
    },
    "BROWSING": {
        "priority": "MEDIUM",
        "avg_bandwidth": 1.0   # Mbps
    },
    "DOWNLOAD": {
        "priority": "LOW",
        "avg_bandwidth": 4.0   # Mbps
    }
}
