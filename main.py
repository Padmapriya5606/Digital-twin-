from controller.monitoring import collect_metrics
from controller.decision_manager import decide_and_apply


def main():
    print("======================================")
    print(" Digital Twin Wi-Fi System Running ")
    print("======================================")

    metrics = collect_metrics(active_users=35)
    decide_and_apply(metrics)

    print("\nSystem execution completed.")


if __name__ == "__main__":
    main()
