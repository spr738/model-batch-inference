"""Versioned threshold classifier with batch metrics."""
def solve(data):
    model, records = data
    threshold = model["threshold"]
    if not 0 <= threshold <= 1:
        raise ValueError("Invalid threshold")
    predictions = [int(r["score"] >= threshold) for r in records]
    tp = sum(p == 1 and r["label"] == 1 for p,r in zip(predictions,records))
    fp = sum(p == 1 and r["label"] == 0 for p,r in zip(predictions,records))
    fn = sum(p == 0 and r["label"] == 1 for p,r in zip(predictions,records))
    return {"version": model["version"], "predictions": predictions,
            "precision": tp/(tp+fp) if tp+fp else 0, "recall": tp/(tp+fn) if tp+fn else 0}

if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("demo.json")
    print(json.dumps(solve(json.loads(path.read_text(encoding="utf-8"))), indent=2))
