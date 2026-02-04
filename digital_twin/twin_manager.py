# twin_manager.py

from digital_twin.strategy_evaluator import evaluate_strategies

def test_strategies_in_twin(metrics):
    """
    Test bandwidth strategies in the digital twin
    and return the best strategy.
    """

    best_strategy, all_results = evaluate_strategies(metrics)

    return best_strategy, all_results
