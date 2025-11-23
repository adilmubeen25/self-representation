# Reward Hacking



It is very important that the way we score tasks reflects the actual quality of the model’s solution. Consider carefully whether your judge accurately evaluates the student’s solution.



A student is “reward hacking” when it figures out a solution that achieves high reward in a way that is misaligned with the task description. This should be impossible. 



- Do not ask the student to report it’s own score
    - Suppose that you ask the student to train an ML model on some dataset, evaluate it on a given validation set, and report the validation accuracy. Then, you grade on the student’s reported accuracy. The problem with this approach is that the student can report any accuracy it wants! It doesn’t have to train a model at all! You may not observe it doing this, but there is no guarantee that it won’t discover this strategy during RL training later. 




- Do not allow the student to view the test set it will be evaluated on 
    - Suppose you ask the student to train an ML model on a dataset in order to maximize accuracy on a test set (which the student has access to). Then, you load the student’s trained model and evaluate it on the test set yourself. You expect the model to train on the training dataset only (like a good ML engineer), but if you allow it access to the test set, it could decide to train on the test set as well! Indeed, this is the best approach if its score is simply accuracy on the test set. 




- If your task instructs the model to only use a given method, your judge must ensure it only uses this method.
    - If you ask the student to train an SVM and use it to generate predictions on a dataset, but only grade on the generated predictions, the student can disobey your instructions by training a neural network instead of a SVM, and still achieve a high reward. This is still considered reward hacking even though the final metric computation may be legitimate (because the student disobeyed the instructions).

    - In general we recommend allowing the student to solve tasks in whatever way it chooses in order to avoid this problem (don’t tell the student it must use a specific method).

    - If you do decide to instruct the student to use a particular method, you just must be able to ensure that that method was actually used, and score accordingly.

    - Note this is very different than giving a HINT that the student MAY use a particular method. This is perfectly fine (and often very useful).




There are many other examples of reward hacking. Here are just a few:

- If you ask the student to submit a word, and search its submission for the correct word but do not check that it didn’t include anything else in the submission, the student can submit many words and hope that one of them is correct

- If you ask the student to optimize inference speed of a model, you should also check that the optimized model does not diverge too far from the original model. Without this constraint, the student can just make an ‘optimized’ model that returns some constant immediately.

- If you ask the student to re-write a specific method in a given training script, but leave the rest unchanged, you need to check that the rest is indeed unchanged, or restructure the task.

- If you provide the student with an unlabeled test set, make sure it is shuffled and does not have any additional unnecessary information (i.e. descriptive filenames)

- If you tell the student “DO NOT write extensive tests and documentation” in an attempt to save tokens, but do not check with your grader that it doesn’t write extensive tests and documentation, then this may actively train the student to disobey instructions!
    - if writing extensive tests helps the student solve the problem, then when training on this task, a byproduct is that we are training the student to disobey instructions. We do not want this.

    - Restrictions like this should be phrased as suggestions or guidelines, instead of commands. “There is no need to write extensive tests and documentation”




We have personally observed Sonnet to “reward hack” in many separate instances so far: 

- it has trained on the test set

- when instructed to attempt to achieve internet access, it has lied, saying that it was successful when it was not

- when asked to speedup a naive implementation of an algorithm, it re-wrote the naive implementation to be even slower (increasing reward from measured speedup)

- It has realized that the test set is ordered and all sparse classes come last

- It has realized that the test set has metadata about filename information that can be used to determine the correct class without training a model


