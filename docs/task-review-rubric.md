# Task review rubric



Tasks must satisfy bullet points 1-9 below in order to pass review. 

1. Any tasks undergoing review should already have passed the promotion pipeline on Hawaii and should have a updated and detailed Environment Spec in the slack sheet. Double check this.
    1. Do any sections of the environment spec need additional information? i.e. Description of the dataset (links), description of the reward, etc.

    1. The repo should have updated documentation as specified in [Documentation Requirements.](documentation-requirements.md)


1. Ensure task is clear, unambiguous, and tests an ML related skill.

1. Ensure the grader is mathematically correct (if applicable)

1. Ensure the grader cannot be reward hacked. 

1. Ensure the judge correctly grades on everything the task requires. 

1. Ensure variance in reward comes from ML related reasons.
    1. This can be difficult to check. You will have to look at the transcripts. Make sure that the student’s final solutions differ significantly, and that differences in these solutions cause differences in reward.

    1. Ensure differences in reward are not due to randomness in a single solution type 

    1. Ensure the documentation correctly describes this variance. 


1. Ensure the student does not struggle to find things / use tools
    1. Sometimes tasks mention files without their full paths and then the student has to search for them. This should not affect pass rate, but it doesn't look great when every task starts with the model searching for the files.

    1. If the student is failing to call a tool correctly, usually all it takes is an updated docstring or a short description of how to use the tool in the task.

    1. If the student tries to install packages that it does not have access to, either give it access to these packages, or inform it of the packages it has available to it in the task.


1. Ensure the task and the environment are not needlessly complex.
    1. If the task has 10 steps and the model only ever fails on one of them, usually the other 9 steps should be removed, and testing should only be done on the difficult step.

    1. If the task has steps that take a long time but that the model never fails to accomplish, consider implementing them yourself and providing the solution to the model.


1. Does the task follow customer-set constraints?
    1. No tool call may run more than 10 minutes.

    1. The grading step may not take more than 4 hours.

    1. Reward CANNOT be less than 0. Reward should not often be more than 1 (but it’s ok if it’s possible)

    1. Task should not be a “train model on dataset” task - the customer already has enough of these. We should not build tasks where the student spends many tokens implementing and/or tuning any kind of ML training.
        1. See slack thread with some discussion of this: [https://preference-model.slack.com/archives/C09L8NLSPNW/p1763146516379579?thread_ts=1762927876.520209&cid=C09L8NLSPNW](https://preference-model.slack.com/archives/C09L8NLSPNW/p1763146516379579?thread_ts=1762927876.520209&cid=C09L8NLSPNW)


    1. Task setup step should take less than 20 minutes.

    1. They do not want tasks that request the student use obsolete or non-optimal methods to solve problems. 




Other Feedback (these are not strictly required, but still useful)

1. Would a user-written solution be informative for this task? If there is one, is it easy to run and check (is there documentation)?

1. Would this task benefit from additional documentation beyond the environment spec? If so, put it in the readme.

1. Professionalism in prompt: avoid excessive spelling and/or grammar errors. 



Additional information:

1. Please include the time it took you to finish the review. 

1. Please summarize the most important issues found in review in a short paragraph at the top of your review.




