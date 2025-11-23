# Documentation Requirements

Each environment must contain a README.md with documentation to help a reviewer or a customer quickly understand its tasks and how the student performs on them. 



The most important information to include in the documentation:



1. What are the tasks? For each task, summarize the prompt, how the task is graded, and include links / code blocks / images as necessary to ensure the reader can completely understand what the student is tasked with doing. 

1. How does the student solve the tasks? Include transcript excerpts showing the student’s best solutions, worst mistakes, and any other interesting solutions it attempts.

1. Details about the environment. Tools, packages, tool limits, datasets details not mentioned in (1), other information provided to the model like papers, reference implementations, scoring scripts, etc.





Additional information that should be included if it applies (for each task):

1. Hints and the design decisions behind them. Did the student need particular types of hints to have a chance of solving the task? Were there other hints tried that resulted in perfect pass rates?

1. Similarly to above, were any modifications to this environment tried in the course of development to make it harder or easier? 

1. Plans for additional tasks to be added to the environment? 

1. Optimal solutions (if known), in particular if the student does not find them. 



Feel free to format the README however you like, it does not have to answer all the above questions exactly in the given order. Different environments may benefit from different documentation decisions. Just make sure that the three bullet points from the most important information section are answered thoroughly.



Here are some examples of READMEs for inspiration:

[https://github.com/preferencemodel/luke-mountaincar-intrinsic-reward/blob/main/README.md](https://github.com/preferencemodel/luke-mountaincar-intrinsic-reward/blob/main/README.md)

[https://github.com/preferencemodel/fractal-image-sim/blob/main/README.md](https://github.com/preferencemodel/fractal-image-sim/blob/main/README.md)


