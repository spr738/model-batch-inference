# Versioned threshold classifier with batch metrics

**Target role:** Machine Learning Engineer

A standalone portfolio exercise implementing versioned threshold classifier with batch metrics. The input in `demo.json` is synthetic. The implementation uses Python's standard library.

## Run

```bash
python project.py
python -m unittest -v
```

Provide your own JSON input using `python project.py path/to/input.json`. The demo file shows the expected shape. Output is printed as JSON.

## Method and scope

The calculation is implemented in `project.py`. Tests check known results from the example. Review input assumptions and validate against domain data before using the result in production.

## Evidence to add

Document the source and limitations of a real dataset, compare against a baseline and explain the decisions you made. No production deployment or measured business impact is claimed.

## Method and assumptions

A versioned threshold converts precomputed scores into labels and reports precision and recall. This example does not train a model. Select thresholds on validation data and monitor drift in deployment.
