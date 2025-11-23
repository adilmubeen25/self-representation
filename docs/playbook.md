# Playbook

Your [environment building setup](setup.md) is good to go? Nice! This playbook will equip you with approaches, tips, and tricks to build high quality environments quickly.



The probability of a model correctly solving a task is called the **pass rate**. Your goal is to come up with tasks that hit the sweet spot between too hard and too easy. A pass rate in the range 10-50%  presumably leads to a strong training signal for the model, so that’s what you are aiming for.

If your task is more naturally suited to a continuous reward rather than a binary pass/fail (i.e. accuracy on test set, time spent to solve problem, speedup over baseline, etc), you can return rewards approximately scaled to the range [0,1], where 0 is a complete failure, and 1 is a perfect solution. See the task submission checklist for more information on reward.

To reduce the time spent on each task, follow these guidelines.

1. **Focus first on quickly determining model capabilities. **We have found different methods to work well for different task ideas, but this may mean starting simple and adding steps to the task until the model begins to fail, or it may mean something closer to a ‘binary search’ over task difficulty. A large part of task creation is determining what tasks lie on the boundary of what the model is capable of, in order to get the desired pass rate.

1. **Look for inconsistent model answers. **Tasks that always yield the same answers from a model are not very interesting because they either have a pass rate of 0% or 100%. You can take advantage of this by searching for unambiguous task statements that lead to different answers from the same model. If there is no ambiguity in the task statement, the model must be struggling with some element of the task, which makes it a good candidate for further investigation.

1. **Wait for confirmation before implementing a reference solution. **This ties into the previous two points. LLMs are often either surprisingly competent or surprisingly incompetent. In both cases, it’s not a good idea to spend a lot of time upfront on a reference solution for a hard task, because the model is either going to fail miserably or solve it with ease. Instead, only implement a reference solution for a task if you have verified that it is unambiguous and still leads to different answers from the same model.

1. **Once you have found a task with the desired pass rate, verify that it is targeting a desired skill. **Sometimes, the model may fail because the task statement was ambiguous in an unanticipated way, or fail due to a weakness you did not anticipate. In this case, you may need to do more ‘searching’ over the task definition to find what exactly it is struggling with. You may need to reword your task statement to target a newfound weakness.

1. **If you cannot identify what the model is struggling with, try breaking up your task statement into parts**. For example, when asking a model to work with some data, ask it some basic questions first. How many samples are in the training and validation set? What is the mean and standard deviation of some feature? These questions can also be kept as grading steps, if they help the model get into the right ‘space’ to target specific skills later.

1. **Get a second pair of eyes on your tasks and reference solutions. **You will probably be working on some challenging tasks and getting the task statements and reference solutions right is going to be tough. Errors in our environments will teach models the wrong thing, so have someone double-check what you did.

1. **Make sure that each part of the task statement matters. **If you add any extra instructions, hints, or constraints to your task statement, make sure that they actually influence the outcome of the task. For example, when asking a model about the numbers of commits in a repository in a certain time range, only specify whether it should use author or committer date if that leads to a different answer. Rule of thumb: Input that doesn’t change the output is noise.

1. **Don’t include unnecessary assumptions in the task statement. **Be aware that the way you phrase a task statement acts as a prior for the model’s answer. For example, the question “Who fixed this bug?” implies that the bug was fixed. If the bug has indeed been fixed, you could instead ask, “Has this bug been fixed? If yes, who fixed it?” Or “Does this bug still exist? If no, who fixed it?” Try different variations to see how they impact model performance.

1. **Don’t include the answer in your task statement. **You will probably give the model an example of the output format. Don’t use an example that is very close to the correct answer. For example, if you give the model data from 2024, use 1986 in your output example.

1. **Make tasks trickier while staying unambiguous. **Try things like “Sort files ascending by YYYY-MM in which they were last modified. Break ties by file name in descending alphabetical order.” Or “Exclude commits from auto-rollers (they contain ‘roll’ in their email address)”. In the latter case, the model is likely to exclude all commits with ‘roll’ in email address, although regular people might have ‘roll’ in their name.

1. **Try little variations of the same task. **For example, asking for the top files by commit count can uncover failure modes depending on whether you ask for the top 3, 10, or 100. 

1. **Tell models to zoom in on images if necessary.** If a model is struggling to interpret an image (for example a line graph) correctly, if you remind it that it can cut an image up into parts, enlarge the parts, and view them one at a time, it may perform better (make sure to install something that allows it to do this, like ImageMagick or Pillow).

1. **Good practice is to give the model as many capabilities as it wants to solve a task. **I.e. if a model is trying to import pandas and scikit-learn and you haven’t given it access to them, give it access. 

1. **Give the model a way to ensure its solutions match expectations.** This mostly applies when using ExecutableJudge to test the model - if you ask the model to implement an optimizer, for example, give it a training script that it can plug the optimizer into. You can even give it the exact script you will use to test it (just make sure you don’t have any reference solutions / hints in there). This also makes it easier to ensure there’s no ambiguity in the prompt - if the model knows how it will be tested, it knows exactly what’s being asked of it.

1. **Build environments that support multiple tasks.** It may be easier to brainstorm individual tasks than environments directly, but once you have a task in mind, think about whether the associated environment will be able to support more than one task. Environments may support 3-10 tasks on average (depending on the environment). It can save a lot of work if multiple interesting tasks can all be implemented in a single environment.


