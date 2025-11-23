# Task submission checklist

1. Ensure your environment spec in the slack channel is up-to-date.

1. Ensure task follows pass rate guidelines from the environment specs page:
    1. if task is binary pass/fail, it should pass between 10 and 50 percent of the time.
        1. if you have made a decent effort to meet this range and cannot, it is acceptable to submit pass rates in the range of 5 to 75 percent.


    1. If the task reward is continuous:
        1. it must never be less than 0.

        1. a 1 should represent a “perfect” solution. It is ok if it is possible to achieve a reward higher than 1, but this should not happen often.

        1. Most importantly: the attained reward should vary between runs, and furthermore, the variance in the reward should reflect variance in the quality of the student’s solution. 
            1. To elaborate on this, suppose that the student always solves the task by training with the same algorithm every time, but due to randomness in training sometimes achieves a high reward and sometimes a low reward. This is not a meaningful reward signal, and should be avoided.

            1. Instead, when the student achieves a high reward, it should reflect that it has done a better job solving the problem than when it achieves a low reward (maybe it uses a better algorithm, maybe it tunes hyperparameters more intelligently, maybe it more thoroughly checks for edge cases, maybe it corrects for a common misunderstanding in other trials, etc).




1. Make sure you understand why the student is failing at the task, when it fails.
    1. update the environment spec sheet and documentation with this information.

    1. student should fail for ML-related reasons.


1. Ensure your README is updated as described in [Documentation Requirements](documentation-requirements.md)

1. Ensure that your environment builds and runs on Hawaii.
    1. schedule enough runs to verify the task follows the pass rate guidelines above.


1. Look at the [Task Review Rubric](task-review-rubric.md) and make sure your task will pass review. 

1. Move your task to “Ready for Review” on Hawaii.


