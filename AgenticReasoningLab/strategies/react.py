from strategies.strategy_base import Strategy, Trace
from tools.calculator import Calculator
import time

class ReAct(Strategy):
    name = "ReAct"
    def solve(self, problem: dict) -> Trace:
        steps = []
        start_time = time.time()
        question = problem["question"]

        thought = f"I need to solve: {question}"
        steps.append({"type": "think", "content": thought})

        action_expr = question.replace("?", "").strip()
        action = f"calculate {action_expr}"
        steps.append({"type": "act", "content": action})

        observation = Calculator.run(action_expr)
        steps.append({"type": "observe", "content": observation})

        answer = observation
        latency = time.time() - start_time

        return Trace(
            problem_id=problem["id"],
            strategy_name=self.name,
            steps=steps,
            answer=answer,
            tokens_in=100, 
            tokens_out=50,
            latency=latency
        )