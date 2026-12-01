import argparse
import json
from pathlib import Path


def labels(results):
    return sorted({label for r in results if r.get("type") == "choices"
                   for label in r.get("value", {}).get("choices", [])})


def audit(tasks, threshold):
    for task in tasks:
        predictions = task.get("predictions") or []
        prediction = predictions[-1] if predictions else {}
        valid = [a for a in task.get("annotations") or [] if not a.get("was_cancelled")]
        latest = max(valid, key=lambda a: (a.get("updated_at") or a.get("created_at") or "", a["id"]), default={})
        guessed = labels(prediction.get("result", []))
        accepted = labels(latest.get("result", []))
        confidence = prediction.get("score")
        yield {"task_id": task["id"], "model_version": prediction.get("model_version"),
               "predicted": guessed, "reviewed": accepted, "annotation_id": latest.get("id"),
               "needs_review": not accepted or confidence is None or confidence < threshold,
               "overridden": bool(guessed and accepted and guessed != accepted)}


def verify():
    def result(choice):
        return [{"type": "choices", "value": {"choices": [choice]}}]

    tasks = [{"id": 1, "predictions": [{"model_version": "baseline", "score": 0.9, "result": result("IT")}],
              "annotations": [{"id": 7, "result": result("Billing")}]},
             {"id": 2, "predictions": [{"score": 0.4, "result": result("IT")}], "annotations": []},
             {"id": 3, "annotations": [{"id": 8, "result": result("IT")}]}]
    rows = list(audit(tasks, 0.6))
    assert rows[0]["overridden"] and not rows[0]["needs_review"]
    assert rows[1]["needs_review"] and rows[2]["needs_review"]
    assert rows[2]["reviewed"] == ["IT"] and rows[2]["model_version"] is None
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tasks", type=Path, nargs="?")
    parser.add_argument("--threshold", type=float, default=0.6)
    args = parser.parse_args()
    if not 0 <= args.threshold <= 1:
        parser.error("threshold must be in [0,1]")
    rows = list(audit(json.loads(args.tasks.read_text(encoding="utf-8")), args.threshold)) if args.tasks else verify()
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
