# strategy_evaluator.py

from digital_twin.simulation_engine import simulate_strategy

def evaluate_strategies(metrics):
    """
    Evaluate all strategies in the digital twin
    and select the best one.
    """

    strategies = ["EQUAL_SHARING", "RATE_LIMITING", "PRIORITY_BASED"]
    results = {}

    for strategy in strategies:
        results[strategy] = simulate_strategy(strategy, metrics)

    # Scoring function: higher throughput, lower delay & loss
    best_strategy = min(
        results,
        key=lambda s: (
            -results[s]["throughput"],
            results[s]["delay"],
            results[s]["packet_loss"]
        )
    )

    return best_strategy, results
