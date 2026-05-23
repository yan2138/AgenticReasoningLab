import json
import numpy as np
from strategies.strategy_base import Trace

class Evaluator:
    def __init__(self, golden_set_path: str):
        with open(golden_set_path, "r", encoding="utf-8") as f:
            self.golden_set = json.load(f)

    def exact_match(self, pred: str, true: str) -> bool:
        return pred.strip() == true.strip()

    def calculate_accuracy(self, traces: list[Trace]) -> float:
        correct = sum(1 for t in traces if t.correct)
        return correct / len(traces) if traces else 0.0

    def calculate_95_ci(self, traces: list[Trace]) -> tuple[float, float]:
        acc = self.calculate_accuracy(traces)
        n = len(traces)
        if n == 0:
            return (0.0, 0.0)
        margin = 1.96 * np.sqrt((acc * (1 - acc)) / n)
        return (float(max(0.0, acc - margin)), float(min(1.0, acc + margin)))