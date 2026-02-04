from ml_models.random_forest_classifier import predict_congestion
from digital_twin.twin_manager import test_strategies_in_twin
from controller.bandwidth_control import apply_strategy


def decide_and_apply(metrics):
    """
    Decide bandwidth strategy using ML + Digital Twin
    """

    # Step 1: Predict congestion using ML
    congestion_level = predict_congestion(metrics)
    print("\nPredicted Congestion Level (ML):", congestion_level)

    # Step 2: Evaluate strategies in Digital Twin
    best_strategy, simulation_results = test_strategies_in_twin(metrics)

    print("\n--- Digital Twin Evaluation Results ---")
    for strategy, result in simulation_results.items():
        print(f"{strategy}: {result}")

    print("\nBest Strategy Selected:", best_strategy)

    # Step 3: Apply best strategy
    apply_strategy(best_strategy, simulation_results[best_strategy])

    return best_strategy
