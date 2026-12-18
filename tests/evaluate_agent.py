
import json
from datetime import datetime, timezone
from pathlib import Path

from agents.requirements_agent import RequirementsAnalysisAgent


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "tests"
    / "fixtures"
    / "requirements_dataset.json"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports"
    / "evaluation_results.json"
)


def load_dataset():
    """Load the sample requirements from JSON."""

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    if not dataset:
        raise ValueError("Evaluation dataset is empty.")

    return dataset


def calculate_metrics(results):
    """Calculate classification and issue detection metrics."""

    total = len(results)

    correct_classifications = sum(
        1 for result in results
        if result["classification_correct"]
    )

    true_positive = 0
    false_positive = 0
    false_negative = 0

    for result in results:

        expected = set(result["expected_issue_categories"])
        predicted = set(result["predicted_issue_categories"])

        true_positive += len(expected & predicted)
        false_positive += len(predicted - expected)
        false_negative += len(expected - predicted)

    classification_accuracy = (
        correct_classifications / total
        if total else 0
    )

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    return {
        "total_requirements": total,
        "correct_classifications": correct_classifications,
        "classification_accuracy": round(
            classification_accuracy, 4
        ),
        "true_positive": true_positive,
        "false_positive": false_positive,
        "false_negative": false_negative,
        "issue_precision": round(precision, 4),
        "issue_recall": round(recall, 4),
        "issue_f1_score": round(f1_score, 4)
    }


def evaluate_agent():

    print("\nREQUIREMENTS AGENT EVALUATION")
    print("=" * 45)

    # Load test data
    dataset = load_dataset()

    # Create AI agent
    agent = RequirementsAnalysisAgent()

    results = []

    print(f"Model: {agent.model}")
    print(f"Total requirements: {len(dataset)}")

    # Analyse every requirement
    for item in dataset:

        print(f"\nTesting {item['id']}...")

        try:

            analysis = agent.analyze_requirement(
                item["requirement"]
            )

            predicted_classification = (
                analysis.classification
            )

            predicted_categories = sorted({
                finding.category
                for finding in analysis.findings
            })

            expected_classification = (
                item["expected_classification"]
            )

            expected_categories = sorted(
                item["expected_issue_categories"]
            )

            classification_correct = (
                predicted_classification
                == expected_classification
            )

            results.append({
                "id": item["id"],
                "requirement": item["requirement"],
                "expected_classification":
                    expected_classification,
                "predicted_classification":
                    predicted_classification,
                "classification_correct":
                    classification_correct,
                "expected_issue_categories":
                    expected_categories,
                "predicted_issue_categories":
                    predicted_categories,
                "status": "success"
            })

            status = (
                "PASS"
                if classification_correct
                else "FAIL"
            )

            print(
                f"Expected: {expected_classification}"
            )

            print(
                f"Predicted: {predicted_classification}"
            )

            print(f"Classification: {status}")

        except Exception as error:

            print(f"ERROR: {error}")

            results.append({
                "id": item["id"],
                "requirement": item["requirement"],
                "expected_classification":
                    item["expected_classification"],
                "predicted_classification": None,
                "classification_correct": False,
                "expected_issue_categories":
                    item["expected_issue_categories"],
                "predicted_issue_categories": [],
                "status": "error",
                "error": str(error)
            })

    # Calculate evaluation metrics
    metrics = calculate_metrics(results)

    # Prepare report
    report = {
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "model": agent.model,
        "summary": metrics,
        "results": results
    }

    # Create report directory
    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save evaluation report
    with open(
        REPORT_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Display final results
    print("\nEVALUATION SUMMARY")
    print("=" * 45)

    print(
        f"Classification Accuracy: "
        f"{metrics['classification_accuracy']:.1%}"
    )

    print(
        f"Issue Precision: "
        f"{metrics['issue_precision']:.1%}"
    )

    print(
        f"Issue Recall: "
        f"{metrics['issue_recall']:.1%}"
    )

    print(
        f"Issue F1 Score: "
        f"{metrics['issue_f1_score']:.1%}"
    )

    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    evaluate_agent()
