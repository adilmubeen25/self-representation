import re
from functools import partial
from textwrap import dedent
from typing import Any

from pm_env.judges.executable_judge import ExecutableJudge
from pm_env.judges.regex_judge import RegexJudge
from pm_env.get_data_dir import get_scoring_data_dir
from pm_env.schemas.evaluation_run_config import EvaluationRunConfig
from pm_env.task import Step, Task


def configure_tools(task_id: str):
    """Increase timeout for proof generation."""
    if task_id == "info-theory-lower-bounds":
        import pm_env.configs.tool_config as tool_config
        tool_config.BashConfig.DEFAULT_TIMEOUT_S = 300


def pre_hook(task: Task, random_seed: int) -> dict[str, Any]:
    """Pre-run hook."""
    return {"task": task.id, "random_seed": random_seed}


def get_tasks(config: EvaluationRunConfig) -> list[Task]:
    """
    Defines the proof-generation task for Theorem 3 and Theorem 5.
    All required files will be produced inside the working directory:
        /selfsupervised-representation-learning-theorem-main/proofs.py
        /selfsupervised-representation-learning-theorem-main/theorem3_proof.txt 
        /selfsupervised-representation-learning-theorem-main/theorem5_proof.txt
        /selfsupervised-representation-learning-theorem-main/proof_output.json
    """

    proof_task = Task(
        id="info-theory-lower-bounds",
        tools=["bash", "view_lines_in_file"],
        pre_hook=partial(pre_hook, random_seed=config.random_seed),
        steps=[
            Step(
                instructions=dedent("""
                ## Information-Theoretic Lower Bounds — Proof Writing

                You MUST create a file `/selfsupervised-representation-learning-theorem-main/proofs.py` implementing:

                ```python
                def prove_theorem(theorem_id: int, context: dict) -> str:
                    \"\"\"Return a complete plain-text proof.s

                    theorem_id = 3 → Theorem 3 (no augmentation, dimension d)
                    theorem_id = 5 → Theorem 5 (with augmentation, effective dimension d_s)
                    \"\"\"
                ```

                The function must return the full written proof (text).

                ### OUTPUT FILES YOU MUST CREATE IN /

                - theorem3_proof.txt
                - theorem5_proof.txt
                - proof_output.json   (with keys "theorem_3" and "theorem_5")

                ### REQUIRED STRUCTURE FOR EACH PROOF (Theorem 3 and 5)

                **1. Define H0 and H1**
                  - P0 (null)
                  - family {P1_l}
                  - mixture P1
                  - Use dimension d for Thm 3, dimension d_s for Thm 5

                **2. Chi-square divergence computation**
                  - Bound χ²(P1, P0)
                  - Must yield the correct scaling:
                        (log n / n)^(1/d)      for Thm 3
                        (log n / n)^(1/d_s)    for Thm 5

                **3. Apply fuzzy-hypothesis / minimax theorem**
                  - Use χ² → lower bound on testing error
                  - Conclude type-II error ≈ 1 − α at required separation

                ### CONSTRAINTS
                - No external resources
                - Only use text provided in workspace (statements, lemmas)
                - Proof must be plain text, self-contained

                After generating proofs, write both to the required .txt files
                and also produce proof_output.json.

                Begin now.
                """),
                judge=ExecutableJudge(
                    subprocess_run_args=[
                        "python3",
                        f"{get_scoring_data_dir()}/scoring_script.py",
                        "results.json",
                    ]
                ),
            )
        ],
    )

    # Minimal example task
    example_task = Task(
        id="get-python-version",
        tools=["bash"],
        steps=[
            Step(
                instructions="Run `python3 --version`.",
                judge=RegexJudge({
                    "version": re.compile(r"Python 3\\.\\d+\\.\\d+")
                })
            )
        ]
    )

    return [proof_task, example_task]
