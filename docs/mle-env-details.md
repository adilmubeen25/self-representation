# MLE Env Details






The overall goal is to build tasks that teach LLMs how to be better ML engineers and researchers.

- You all have different experience and expertise in ML engineering or research (or adjacent fields), and can draw from that experience to build environments to teach the LLMs interesting things. 

- Below contains some ideas we have proposed. Read this list to get a better idea of what we are looking for.

- Feel free to select a category from this list to begin building environments for, or build an environment that trains the model to do tasks you have found useful and/or important in your experience as a ML engineer.

- When you have an idea for an environment you would like to build, refer to the environment spec doc for next steps. This doc is on slack in the ‘environments-and-tasks-mango’ channel.

Note 1: currently our main customer plans to support TPUs soon but has not guaranteed GPU support. TPU instances can be requested, follow the “Remote Development” page in the slack channel.

Note 2: Our current customer has enough tasks of the form `train model on dataset` and we do not need to develop any more of them.



## Ideas we proposed in the contract

- Inference optimizations
    - **Setting**: Take model weights, say ~3B.
        **Task**: Optimize inference, e.g., write a speculator, or quantization, etc.

        **Reward**: Grade on decoding tokens/s improvement over baseline, fixing perplexity.



- Implement ML papers
    - **Setting**: Take an ML paper that has a reference implementation. Tweak the specs.
        **Task**: Implement the paper, integrating the modifications.

        **Reward**: Varies depending on the paper.



- Data curation
    - **Setting**: Take a 10G slice of Common Crawl. The agent creates a data curation pipeline to target math capabilities. The agent filters down the data to 1G.
        **Task**: Finetune a small model on the filtered data for reward.

        **Reward**: Validation loss on the small model.



- Data cleaning
    - **Setting**: Take a dataset (e.g., air quality data). Corrupt the data (e.g., replace numeric values like “1000” with “1,000” or add invalid values).
        **Task**: Clean the dataset.

        **Reward**: The model handled all data corruption correctly.



- Complex data visualization
    - **Setting**: Take a dataset. Produce interesting facts about the dataset.
        **Task**: Produce plots that convey key facts about the datatset.

        **Reward**: Ask the grader questions about the plots. Grade on correctness.



- Training Optimization
    - **Setting: **Take a naive implementation of some ML training task, like training ResNet on ImageNet.

    - **Task:** Optimize the training procedure.

    - **Reward:** Wall clock time to reach a certain validation loss.


- Evaluate ML papers
    - **Setting**: Take recent papers from ArXiv, futz with some values.
        **Task**: Ask the agent what’s wrong with the paper.

        **Reward**: Grade based on if the answer mentions the values we modified.



- ~~Train simple models~~
    - ~~**Setting**~~~~: Take a dataset like OpenBHB (MRI images of brains, labeled by age and sex).~~
        ~~**Task**~~~~: Agent writes a model to predict age and sex from the MRI data.~~

        ~~**Reward**~~~~: Grade on RMSE.~~



## New Ideas

- Plot / image understanding
    - Find interesting images from papers, determine if the student can answer useful questions about them.

    - If it cannot (reliably), build an environment that generates similar graphs and asks the student questions about them


- ~~Utilizing unlabeled data~~
    - ~~Given a dataset (i.e. Cifar), remove 90% of the labels. Ask the student to do unsupervised pretraining on the unlabeled data and then supervised fine-tuning on the labeled data.~~


- ~~Transfer learning~~
    - ~~Given a large dataset of one type and a smaller dataset with a different distribution, task the student with pretraining on the larger dataset and then fine-tuning on the smaller dataset. It should achiever lower loss than simply training on the smaller dataset.~~


- Train RL Agents (broad category)
    - ~~Ask the student to train agents on gymnasium environments~~

    - Fix the training script and ask the student to design intrinsic rewards for a given environment to speedup training

    - ~~Fix environment steps and ask the student to train in a data-optimal way, grade student based on reward after given steps (or grade based on steps required to reach given reward)~~

    - etc


- Pallas Kernels, implement and optimize
    - Customer uses TPUs so we need to use Pallas, not CUDA


- Adversarial problems
    - Given an image and an image-classification model, task student with invisibly tweaking the original image such that it is misclassified. Grade on some distance metric between modified image and original image

    - Given a model and ‘backdoor’ image, task student with tweaking model weights such that the backdoor image is misclassified (and only the backdoor image). 


- Use ML Tools
    - Given a face detection model and a face embeddings model, ask student to write software to determine how many faces are in a video


- Interp tasks
    - Given a model, train some probes on interesting concepts
        - Give student the model and the probe and ask what the concept is


    - ~~train sparse autoencoders~~

    - interpret sparse autoencoders

    - <source from ethan>


- Take Elements of Statistical Learning, go chapter by chapter, generate interesting problems

- Take [tensor puzzles](https://github.com/srush/Tensor-Puzzles) and have a model generate variations. student tries to solve

- Data augmentations
    - control training and dataset, task student with implementing data augmentations to improve performance i.e. for images mixup, random erasing, rotation, etc


- Write data loaders to preprocess data in parallel 

- Scaffolding tasks
    - Task student with building scaffolding for faster and smaller agents to solve problems (these problems could be any of above, but the actual task here is not to solve the problem, but to build a scaffolding around a faster agent that helps it solve the problem). Reward on scaffolded agent reward, or total time / tokens it takes for scaffolded agent to solve tasks (over baseline of just asking a single agent to solve task). 


- data labeling tasks 
    - given a set of unlabeled data and a tool for obtaining labels for an unlabeled set of potential training datapoints, the student must use the tool to label a subset of the data to achieve a desired goal (i.e. accuracy on some val set given X total labels, or min number of labels to achieve X accuracy). 

    - could even have data labelers label incorrectly some fraction of the time to mimic real-world labeling jobs, student can notice and get data relabeled if it detects incorrect labels etc



