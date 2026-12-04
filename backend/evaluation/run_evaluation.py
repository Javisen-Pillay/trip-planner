import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

from deepeval.test_case import LLMTestCase

from app.ai.workflow import run_travel_workflow
from evaluation.checks import evaluate_itinerary
from evaluation.dataset import get_evaluation_dataset
from evaluation.metrics import get_evaluation_metrics

REPORT_PATH = Path(__file__).resolve().parent / "results.json"


def evaluate_scenario(scenario):
    trip = scenario["trip"]

    print(f"\nEvaluating: {scenario['name']}")

    result = run_travel_workflow(trip)
    itinerary = result["itinerary"]

    deterministic = evaluate_itinerary(
        trip=trip,
        itinerary=itinerary,
        warnings=result.get("warnings", []),
    )

    print(f"Deterministic checks: {deterministic['passed']}/{deterministic['total']}")

    context = [
        document["content"]
        for document in result.get("retrieved_documents", [])
        if document.get("content")
    ]

    travel_data = result.get("travel_data", {})

    if travel_data:
        context.append(
            json.dumps(
                travel_data,
                ensure_ascii=False,
                default=str,
            )
        )

    actual_output = json.dumps(
        {
            "itinerary": itinerary.model_dump(mode="json"),
            "warnings": result.get("warnings", []),
        },
        ensure_ascii=False,
    )

    test_case = LLMTestCase(
        input=trip.model_dump_json(),
        actual_output=actual_output,
        retrieval_context=context,
    )

    metric_results = []

    for metric in get_evaluation_metrics():
        print(f"Running {metric.name}...")

        try:
            metric.measure(test_case)

            metric_results.append(
                {
                    "metric": metric.name,
                    "score": metric.score,
                    "threshold": metric.threshold,
                    "passed": metric.is_successful(),
                    "reason": metric.reason,
                }
            )

            print(f"Score: {metric.score}")
            print(f"Reason: {metric.reason}")

        except Exception as exc:  # noqa: BLE001
            metric_results.append(
                {
                    "metric": metric.name,
                    "score": None,
                    "passed": False,
                    "error": type(exc).__name__,
                }
            )

            print(f"Evaluation unavailable: {type(exc).__name__}")

    return {
        "scenario": scenario["name"],
        "destination": trip.destination,
        "deterministic": deterministic,
        "metrics": metric_results,
        "completed_agents": result.get("completed_agents", []),
        "itinerary": itinerary.model_dump(mode="json"),
        "warnings": result.get("warnings", []),
    }


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--limit",
        type=int,
        default=1,
        choices=range(1, 5),
    )

    args = parser.parse_args()

    dataset = get_evaluation_dataset()
    results = []

    for scenario in dataset[: args.limit]:
        try:
            results.append(evaluate_scenario(scenario))

        except Exception as exc:  # noqa: BLE001
            results.append(
                {
                    "scenario": scenario["name"],
                    "error": type(exc).__name__,
                }
            )

            print(f"Scenario failed: {type(exc).__name__}")

    report = {
        "generated_at": datetime.now(UTC).isoformat(),
        "scenarios": results,
    }

    REPORT_PATH.write_text(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print("\nEvaluation complete.")
    print(f"Report saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
