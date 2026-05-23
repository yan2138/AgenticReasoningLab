# Agentic Reasoning Lab
A Python implementation and evaluation framework for comparing multiple reasoning strategies on arithmetic problem-solving tasks.

---

##  Project Overview
This project implements three popular reasoning strategies:
- **ReAct**: Combines reasoning and action steps to solve problems
- **Self-Consistency**: Generates multiple solutions and uses majority voting
- **Plan-and-Execute**: Breaks problems into a plan before execution

All strategies are evaluated on a held-out arithmetic problem set using accuracy and 95% confidence intervals.

---

##  How to Run
1.  Install dependencies (via VS2022 Python Package Manager):
    - `openai`
    - `python-dotenv`
    - `numpy`
    - `scipy`
    - `jsonlines`
2.  Execute the main program:
    ```bash
    python AgenticReasoningLab.py


    Test Set (golden_set.json)
 
 



 === Running strategy: ReAct ===
Qq1: Answer=12, Correct=True
Qq2: Answer=30, Correct=True
Qq3: Answer=12, Correct=True
Qq4: Answer=75, Correct=True
Qq5: Answer=42, Correct=True
ReAct - Accuracy: 1.00, 95% CI: (1.0, 1.0)

=== Running strategy: Self-Consistency ===
Qq1: Answer=12, Correct=True
Qq2: Answer=30, Correct=True
Qq3: Answer=12, Correct=True
Qq4: Answer=75, Correct=True
Qq5: Answer=42, Correct=True
Self-Consistency - Accuracy: 1.00, 95% CI: (1.0, 1.0)

=== Running strategy: Plan-and-Execute ===
Qq1: Answer=12, Correct=True
Qq2: Answer=30, Correct=True
Qq3: Answer=12, Correct=True
Qq4: Answer=75, Correct=True
Qq5: Answer=42, Correct=True
Plan-and-Execute - Accuracy: 1.00, 95% CI: (1.0, 1.0)




AgenticReasoningLab/
©À©¤©¤ strategies/
©¦   ©À©¤©¤ strategy_base.py       # Base class for all strategies
©¦   ©À©¤©¤ react.py               # ReAct strategy implementation
©¦   ©À©¤©¤ self_consistency.py    # Self-Consistency strategy
©¦   ©¸©¤©¤ plan_and_execute.py    # Plan-and-Execute strategy
©À©¤©¤ eval/
©¦   ©À©¤©¤ evaluator.py           # Accuracy and CI calculation
©¦   ©¸©¤©¤ golden_set.json        # Held-out test problems
©À©¤©¤ observability/
©¦   ©¸©¤©¤ tracer.py              # Trace logging
©À©¤©¤ tools/
©¦   ©¸©¤©¤ calculator.py          # Shared arithmetic tool
©À©¤©¤ AgenticReasoningLab.py     # Main entry point
©À©¤©¤ baseline.json              # Baseline results
©¸©¤©¤ README.md                  # Project documentation