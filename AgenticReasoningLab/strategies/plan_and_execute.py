from strategies.strategy_base import Strategy, Trace
from tools.calculator import Calculator
import time

class PlanAndExecute(Strategy):
    name = "Plan-and-Execute"
    def solve(self, problem: dict) -> Trace:
        steps = []
        start_time = time.time()
        question = problem["question"]

        plan = [
            f"Step 1: Parse the question: {question}",
            "Step 2: Calculate the expression",
            "Step 3: Return the result"
        ]
        steps.append({"type": "plan", "content": plan})

        expr = question.replace("?", "").strip()
        result = Calculator.run(expr)
        steps.append({"type": "execute", "result": result})

        answer = result
        latency = time.time() - start_time

        return Trace(
            problem_id=problem["id"],
            strategy_name=self.name,
            steps=steps,
            answer=answer,
            tokens_in=150,
            tokens_out=70,
            latency=latency
        )