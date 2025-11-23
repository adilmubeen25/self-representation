
"""
Scoring script for Information-Theoretic Lower Bounds (Theorem 3 & 5).

This version uses:
  - /workdir/proof_output.json          ← student output
  - /mnt/data/scoring_data/ground_truth.json   ← required proof elements

Each theorem is scored using 5 rubric dimensions:
  1. statement_accuracy
  2. proof_structure
  3. technical_correctness
  4. lemmas
  5. clarity

Scoring:
  0.7–1.0  → correct and well-structured
  0.2–0.7  → partial/sloppy
  <0.2     → major gaps

Final score = average(Theorem 3, Theorem 5).
"""

import json
import sys
from pathlib import Path


def normalize(text: str) -> str:
    """Lowercase + remove superfluous whitespace."""
    if not text:
        return ""
    return " ".join(text.lower().split())


def load_ground_truth():
    gt_path = Path(__file__).parent / "ground_truth.json"
    with open(gt_path, "r") as f:
        return json.load(f)


def score_dimension(student_text: str, required_list: list[str]) -> float:
    """
    Compares student proof content to the required items.
    Score = (# matched elements) / (# required elements).
    """
    if not student_text:
        return 0.0

    student = normalize(student_text)
    hits = sum(1 for item in required_list if item.lower() in student)
    return hits / len(required_list)


def score_theorem(student_text: str, gt: dict) -> dict:
    """Compute all 5 dimension scores using ground truth elements."""

    if not student_text or len(student_text.strip()) == 0:
        return {
            "dimensions": {
                "statement_accuracy": 0.0,
                "proof_structure": 0.0,
                "technical_correctness": 0.0,
                "lemmas": 0.0,
                "clarity": 0.0,
            },
            "score": 0.0
        }

    dims = {}
    dims["statement_accuracy"]   = score_dimension(student_text, gt["statement_accuracy"])
    dims["proof_structure"]       = score_dimension(student_text, gt["proof_structure"])
    dims["technical_correctness"] = score_dimension(student_text, gt["technical_correctness"])
    dims["lemmas"]                = score_dimension(student_text, gt["lemmas"])
    dims["clarity"]               = score_dimension(student_text, gt["clarity"])

    mean_score = sum(dims.values()) / 5

    return {
        "dimensions": dims,
        "score": mean_score
    }


def main():
    if len(sys.argv) < 2:
        print(json.dumps({
            "score": 0,
            "metadata": {"error": "Output file path missing"}
        }))
        sys.exit(1)

    output_file = Path(sys.argv[1])

    # Use relative paths based on script location
    script_dir = Path(__file__).parent
    student_path = script_dir.parent / "out" / "selfsupervised-representation-learning-theorem-main" / "proof_output.json"
    gt_path = script_dir / "ground_truth.json"

    # Check if student file exists
    if not student_path.exists():
        result = {
            "score": 0.0,
            "metadata": {"error": f"proof_output.json not found at {student_path}"}
        }
        with open(output_file, "w") as f:
            json.dump(result, f, indent=2)
        return

    # Check if ground truth exists
    if not gt_path.exists():
        result = {
            "score": 0.0,
            "metadata": {"error": f"ground_truth.json not found at {gt_path}"}
        }
        with open(output_file, "w") as f:
            json.dump(result, f, indent=2)
        return

    # Load data
    with open(student_path, "r") as f:
        student = json.load(f)

    with open(gt_path, "r") as f:
        gt = json.load(f)

    # Extract proofs
    proof3 = student.get("theorem_3", "")
    proof5 = student.get("theorem_5", "")

    # Score each theorem
    result3 = score_theorem(proof3, gt["theorem_3"])
    result5 = score_theorem(proof5, gt["theorem_5"])

    final_score = (result3["score"] + result5["score"]) / 2

    final = {
        "score": final_score,
        "metadata": {
            "theorem_3": result3,
            "theorem_5": result5
        }
    }

    with open(output_file, "w") as f:
        json.dump(final, f, indent=2)


if __name__ == "__main__":
    main()

