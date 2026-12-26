"""CLI entry point for the Intelligent Maintenance Agent."""
import argparse
import json

from classifier import classify_complaint
from database import init_db, insert_complaint
from models import MaintenanceResult


def process_complaint(complaint: str) -> MaintenanceResult:
    complaint = complaint.strip()
    if not complaint:
        raise ValueError("Complaint cannot be empty.")

    classification = classify_complaint(complaint)
    result = MaintenanceResult(
        complaint=complaint,
        category=classification.category,
        priority=classification.priority,
        explanation=classification.explanation,
        method=classification.method,
    )
    record_id = insert_complaint(result)
    result.id = record_id
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify and store industrial maintenance complaints.")
    parser.add_argument("--complaint", help="Process one complaint and exit. Omit for interactive mode.")
    args = parser.parse_args()

    init_db()
    if args.complaint:
        complaints = [args.complaint]
    else:
        print("=== Intelligent Maintenance Agent ===")
        print("Describe the equipment issue. Type 'exit' to quit.\n")
        complaints = None

    if complaints is not None:
        result = process_complaint(complaints[0])
        print(json.dumps(result.model_dump(mode="json"), indent=4))
        print(f"\nSaved to SQLite (record ID: {result.id}).")
        return

    while True:
        try:
            complaint = input("Enter maintenance complaint: ").strip()
            if complaint.lower() in {"exit", "quit"}:
                print("Goodbye.")
                break
            if not complaint:
                print("Please enter a complaint.\n")
                continue
            result = process_complaint(complaint)
            print("\nClassified result:")
            print(json.dumps(result.model_dump(mode="json"), indent=4))
            print(f"Saved to SQLite (record ID: {result.id}).\n")
        except (ValueError, RuntimeError) as exc:
            print(f"Could not process complaint: {exc}\n")


if __name__ == "__main__":
    main()
