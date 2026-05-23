from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class Trace:
    problem_id: str
    strategy_name: str
    steps: List[Dict]
    answer: str
    correct: Optional[bool] = None
    tokens_in: int = 0
    tokens_out: int = 0
    latency: float = 0.0

class Strategy:
    name: str
    def solve(self, problem: dict) -> Trace:
        raise NotImplementedError("Subclasses must implement solve method")