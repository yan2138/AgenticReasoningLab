from strategies.strategy_base import Strategy, Trace
from tools.calculator import Calculator
import time, random

class SelfConsistency(Strategy):
    name = "Self-Consistency"
    def solve(self, problem: dict) -> Trace:
        steps = []
        start_time = time.time()
        question = problem["question"]

        paths = []
        for i in range(3):
            paths.append(Calculator.run(question.replace("?", "").strip()))
            steps.append({"type": "sample", "path_id": i+1, "content": paths[-1]})

        answer = max(set(paths), key=paths.count)
        latency = time.time() - start_time

        return Trace(
            problem_id=problem["id"],
            strategy_name=self.name,
            steps=steps,
            answer=answer,
            tokens_in=300,
            tokens_out=150,
            latency=latency
        )