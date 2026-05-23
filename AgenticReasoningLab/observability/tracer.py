import jsonlines
from strategies.strategy_base import Trace

class Tracer:
    def __init__(self, log_path: str = "traces.jsonl"):
        self.log_path = log_path

    def log_trace(self, trace: Trace):
        with jsonlines.open(self.log_path, mode="a") as writer:
            writer.write({
                "problem_id": trace.problem_id,
                "strategy_name": trace.strategy_name,
                "answer": trace.answer,
                "correct": trace.correct,
                "tokens_in": trace.tokens_in,
                "tokens_out": trace.tokens_out,
                "latency": trace.latency,
                "steps": trace.steps
            })