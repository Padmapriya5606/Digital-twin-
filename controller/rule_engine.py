# rule_engine.py

def equal_sharing(total_bandwidth, users):
    """
    Divide bandwidth equally among users.
    """
    if users == 0:
        return 0
    return round(total_bandwidth / users, 2)


def priority_based(total_bandwidth):
    """
    Fixed priority weights for traffic types.
    """
    return {
        "ONLINE_CLASS": 0.5 * total_bandwidth,
        "BROWSING": 0.3 * total_bandwidth,
        "DOWNLOAD": 0.2 * total_bandwidth
    }


def rate_limiting(total_bandwidth, limit_ratio=0.6):
    """
    Limit heavy traffic usage.
    """
    return round(total_bandwidth * limit_ratio, 2)
