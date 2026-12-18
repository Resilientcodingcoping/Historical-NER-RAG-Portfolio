"""Check consistency of the published aggregate research tables (no API calls).

Portfolio helper added after the original thesis submission with AI assistance.
It does not evaluate model outputs or reproduce the historical benchmark.
"""

import csv
import math
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
METHODS = {"Naive RAG", "Zero-shot", "Structured", "spaCy"}


def rows(filename):
    with (RESULTS / filename).open(encoding="utf-8", newline="") as handle:
        records = list(csv.DictReader(handle))
    if len(records) != len(METHODS) or {r["Method"] for r in records} != METHODS:
        raise ValueError(f"Unexpected method coverage in {filename}")
    return records


def close(actual, reported, name):
    # Tables were saved to three decimal places.
    if not math.isclose(actual, float(reported), abs_tol=0.000501, rel_tol=0):
        raise ValueError(f"{name}: expected {actual:.3f}, got {reported}")


def main():
    print("Original thesis aggregate consistency checks")
    for r in rows("pilot_micro_results_table.csv"):
        tp, fp, fn = (int(r[k]) for k in ("tp", "fp", "fn"))
        if min(tp, fp, fn) < 0 or tp + fn != 71:
            raise ValueError(f"Unexpected counts for {r['Method']}")
        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
        for k, value in (("precision", precision), ("recall", recall), ("f1", f1)):
            close(value, r[k], f"{r['Method']} {k}")
        print(f"  {r['Method']:<12} P={precision:.3f} R={recall:.3f} F1={f1:.3f}")

    for r in rows("pilot_macro_results_table.csv"):
        for k in ("macro_precision", "macro_recall", "macro_f1"):
            if not 0 <= float(r[k]) <= 1:
                raise ValueError(f"Invalid {k} for {r['Method']}")
        # Macro-F1 is the mean of per-sentence F1, not the harmonic mean of macro P/R.

    for r in rows("negative_results_table.csv"):
        accuracy = float(r["negative_accuracy"])
        mean_fp = float(r["avg_false_positives"])
        correct = round(accuracy * 6)
        total_fp = round(mean_fp * 6)
        if not 0 <= correct <= 6 or total_fp < 6 - correct:
            raise ValueError(f"Inconsistent negative counts for {r['Method']}")
        close(correct / 6, accuracy, f"{r['Method']} negative accuracy")
        close(total_fp / 6, mean_fp, f"{r['Method']} negative false positives")

    print("All aggregate consistency checks passed (no model/API execution).")


if __name__ == "__main__":
    main()
