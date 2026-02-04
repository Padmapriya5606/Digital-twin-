# twin_topology.py

class DigitalTwinTopology:
    """
    Represents the digital twin of the campus Wi-Fi network.
    """

    def __init__(self, router="Router", access_point="AP", users=0):
        self.router = router
        self.access_point = access_point
        self.users = users

    def build_topology(self):
        """
        Build and return the digital twin topology as a dictionary.
        """
        topology = {
            "router": self.router,
            "access_point": self.access_point,
            "users": self.users
        }
        return topology

    def describe(self):
        print("Digital Twin Wi-Fi Topology")
        print(f"Router       : {self.router}")
        print(f"Access Point : {self.access_point}")
        print(f"Users        : {self.users}")
