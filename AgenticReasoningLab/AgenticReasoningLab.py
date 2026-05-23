from strategies.react import ReAct
from strategies.self_consistency import SelfConsistency
from strategies.plan_and_execute import PlanAndExecute
from eval.evaluator import Evaluator
from observability.tracer import Tracer

def main():
    evaluator = Evaluator("eval/golden_set.json")
    tracer = Tracer()
    strategies = [ReAct(), SelfConsistency(), PlanAndExecute()]

    all_results = {}
    for strategy in strategies:
        print(f"\n=== Running strategy: {strategy.name} ===")
        traces = []
        for problem in evaluator.golden_set:
            trace = strategy.solve(problem)
            trace.correct = evaluator.exact_match(trace.answer, problem["answer"])
            traces.append(trace)
            tracer.log_trace(trace)
            print(f"Q{problem['id']}: Answer={trace.answer}, Correct={trace.correct}")

        accuracy = evaluator.calculate_accuracy(traces)
        ci = evaluator.calculate_95_ci(traces)
        all_results[strategy.name] = {"accuracy": accuracy, "95%CI": ci}
        print(f"\n{strategy.name} - Accuracy: {accuracy:.2f}, 95% CI: {ci}")

    print("\n=== Final Results ===")
    for name, res in all_results.items():
        print(f"{name}: Acc={res['accuracy']:.2f}, 95%CI={res['95%CI']}")

if __name__ == "__main__":
    main()
