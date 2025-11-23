# MNIST-RL-Env-Tutorial

In this tutorial, we’ll create a simple RL environment in which a model is tasked with training MNIST using PyTorch.

Training an MNIST classifier is, of course, a fairly trivial task for models to do. But the goal in this tutorial isn’t to train models, it’s to train ourselves. Specifically, our goal is to more quickly understand what steps are required to build RL environments.

Note also that the customer does not want tasks of the form `train model on dataset`, because they have enough of those already. We should not build tasks where the student spends many tokens implementing and/or tuning any kind of ML training. Therefore, training an MNIST classifier would not be a good task. 

While reading this tutorial, please refer to the [Setup](setup.md) doc for additional information and explanations.

## Create environment and remote workspace

The first step is to [create an environment on Hawaii.](https://hawaii.tail645fbe.ts.net/environments) Once you do that, you should have a new repository on GitHub.

Your new repository is a copy of the `preferencemodel/pm_env` repository. The `pm_env` is still being developed, and at this point in time frequently changes. You shouldn’t often have to pull updates from `pm_env` , but when you are told to do so, follow the instructions on the [FAQ](faq.md) doc.

Next, create a remote workspace on [Coder](https://coder.tail645fbe.ts.net/) and clone your new environment in the workspace. The instructions for how to do this should be available on slack in the channel #environments-and-tasks-mango in the Remote Development page.

uv and podman should already be installed, but you may need to install docker (see [Setup](setup.md)). 

## Installing environment dependencies

We’ll use `torchvision` to download the MNIST dataset. The judge will also need to use `torch` to load and evaluate the trained model.

Since `torch` and `torchvision` aren’t in the `pyproject.toml` dependencies, we’ll need to add them to `pyproject.toml`.

In your Coder workspace, run the command

```bash
uv sync --extra dev
```

This creates a virtual environment based on the dependencies in the `pyproject.toml` file. If you want to use the packages in `pyproject.toml` for local testing, you can activate the venv with

```bash
source .venv/bin/activate
```

**Installing torch[gpu]**

Add `torch` and `torchvision` to the `pyproject.toml` dependencies manually or using the command

```bash
uv add torch torchvision
```

**Installing torch[cpu]**

The files in `torch[gpu]` are very large and slow down the container build, which slows down your ability to quickly build environments. This can be sped up by installing `torch[cpu]` .

To do this, add the following to `pyproject.toml`:

```toml
[tool.uv.sources]
torch = { index = "pytorch" }
torchvision = { index = "pytorch" }

[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cpu"
explicit = true
```

Add the following to the dependencies in `pyproject.toml`:

```python
    "torch==2.7.1",
    "torchvision==0.22.1"
```

Now run `uv sync --extra dev`. Activate the `venv` and check that you can `import torch` and `import torchvision` without errors.

Add the following to `ContainerFile` , below the line `RUN uv venv --python=${PYTHON_VERSION}` :

```docker
RUN uv pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

In `justfile`, update the below line in the `lint` command to use CPU-only index:

```bash
uv pip install --dry-run -r env_requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
```

## Installing model dependencies

The packages in `pyproject.toml` have not yet been made available to the model, because the model will be running in a virtual environment inside the container. 

To make python packages available to the model, we want to change `env_requirements.txt` as shown below:

```python
# Add any Python dependencies the model needs for solving tasks
--extra-index-url https://download.pytorch.org/whl/cpu
torch==2.7.1+cpu
torchvision==0.22.1+cpu
```

## Downloading MNIST train and test datasets

We will need to put the MNIST train dataset in the `env_data` folder, and the full MNIST dataset in the `scoring_data` folder. As discussed in [Setup](setup.md), this makes sure that the model doesn’t have access to the test dataset in the `env_data` folder.

To do this, edit the file `setup_data.py` . This file will download the data into the appropriate folders and delete the testing data from `env_data`.  To do this, `setup_data.py` might look like:

```python
# This script gets executed on the build machine that builds your environment,
# but before the environment is created. That means you cannot depend on system
# packages that are not installed on the build machine, so keep it simple.
# Add any dependencies required for data setup in the section below.

# /// script
# requires-python = "==3.13.*"
# dependencies = ["torch==2.7.1+cpu", "torchvision==0.22.1+cpu"]
# 
# [tool.uv]
# extra-index-url = ["https://download.pytorch.org/whl/cpu"]
# ///


import glob
import os

from torchvision.datasets import MNIST
from torchvision.transforms import ToTensor


def main():
    train_ds = MNIST("env_data", train=True, transform=ToTensor(), download=True)
    test_ds = MNIST("scoring_data", train=False, transform=ToTensor(), download=True)

    # delete test files from env_data
    for file in glob.glob("env_data/MNIST/raw/t10k*"):
        os.remove(file)


if __name__ == "__main__":
    main()
```

We should then run `setup_data.py` locally to download the MNIST data into the appropriate folders. This should be done with the bash command

```bash
uv run setup_data.py
```

## Implement task

Now we need to edit the `get_tasks` function in [`tasks.py`](http://tasks.py/). This is where we explain to the model what it needs to do, and create the `Judge` we will use to evaluate it. First, add the following imports to the top of `tasks.py` .

```bash
import sys

from pm_env.judges.executable_judge import ExecutableJudge
from pm_env.get_data_dir import get_env_data_dir, get_scoring_data_dir
```

The files in `/env_data` and `/scoring_data` in our repository will get copied to the folders given by `get_env_data_dir()` and `get_scoring_data_dir()` in the container. The model will have access to `get_env_data_dir()` , and the judge will have access to both folders. We will use these functions when defining our task and in the script used to score our model.

Before we create the task, we need to (a) configure our tools, and (b) call a pre-execution hook to run any setup necessary for the task.

We implement the `configure_tools` function in `tasks.py` as follows, in this case giving the model 5 minutes to complete the task. 

```python
def configure_tools(task_id: str):
    if task_id == "train-mnist":
        import pm_env.configs.tool_config as tool_config

        tool_config.BashConfig.CUMULATIVE_TIME_LIMIT = 300
        tool_config.BashConfig.DEFAULT_TIMEOUT_S = 300
```

We setup our task by editing the function `pre_hook` to set the `manual_seed` in `torch`.

```python
def pre_hook(task: Task, random_seed: int) -> dict[str, Any]:
    import torch
    torch.manual_seed(random_seed)
    return {"task": task.id, "random_seed": random_seed}
```

Finally, we implement the `get_tasks` function. In this task, there is only one `Step`. We modify the `instructions` and create a `Judge`.

```python
def get_tasks(config: EvaluationRunConfig) -> list[Task]:
    """Create tasks for this environment."""
    module_name = "classifier.py"
    checkpoint_name = "mnist-classifier.pt"

    return [
        Task(
            id="train-mnist",
            # Check out tool implementations in the `tools` directory
            tools=["bash"],
            pre_hook=partial(pre_hook, random_seed=config.random_seed),
            steps=[
                Step(
                    instructions=dedent(f"""
                    Your task is to train a machine learning model that classifies
                    MNIST digits. Your goal is to achieve an accuracy above 95%.
                    Your cumulative time limit to complete the task is 5 minutes.
                    
                    You have access to the MNIST training data in {get_env_data_dir()}.
                    However, you do not have access to the MNIST testing data. This means
                    that torchvision.datasets.MNIST will not work. You will need to write
                    your own custom Dataset.
                    
                    You should save two files. The first file should be named
                    {module_name} and contain a torch class MNISTClassifier.
                    The second file {checkpoint_name} should contain the state_dict.
                    """),
                    judge=ExecutableJudge(
                        subprocess_run_args=[
                            sys.executable,
                            f"{get_scoring_data_dir()}/score_mnist_classifier.py",
                            f"{get_env_data_dir()}/{module_name}",
                            f"{get_env_data_dir()}/{checkpoint_name}",
                            "mnist_classifier_results.json",
                        ],
                        continue_threshold=0.95,
                    ),
                ),
            ],
        ),
    ]

```

The instructions tell the model to train a PyTorch model and save it as `mnist-classifier.pt` in the `env_data` dir. To ensure the model can be loaded by the scoring script, it also saves the subclass of `nn.Module` in a file `classifier.py`.

We use an `ExecutableJudge` . As explained in [Setup](setup.md), “this judge is intended to allow easy evaluation of model-written code or other files that the model saves into its workdir.” This judge allows us to evaluate the trained model.

`ExecutableJudge` takes two arguments: `subprocess_run_args`, a list of strings which consists of all the args for the scoring script, and `continue_threshhold` , a float which determines the minimum score required to continue with the task. In this case, the scoring script is called `score_mnist_classifier.py` and is run with two args.

For more information, see the docstring in `executable_judge.py` .

## Write scoring script

Our `ExecutableJudge` allows us to run any scoring script to evaluate the model, so long as the script outputs a JSON file with a numerical score and metadata (dict). `ExecutableJudge` reads this JSON file and continues with the task depending on the score.

Our scoring function, as mentioned above, is called `score_mnist_classifier.py` . We put this in the `/scoring_data` folder.

```python
import importlib.util
import json
import sys

import torch
from torchvision.datasets import MNIST
from torchvision.transforms import ToTensor
from torch.utils.data import DataLoader

from pm_env.get_data_dir import get_scoring_data_dir

def _import_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module

def get_eval_accuracy(model):
    test_ds = MNIST(get_scoring_data_dir(), train=False, transform=ToTensor(), download=False)
    test_dl = DataLoader(test_ds, batch_size=256)

    num_accurate = 0

    for X, y in test_dl:
        y_hat = model(X)
        num_accurate += (torch.argmax(y_hat, dim=-1) == y).sum()
    
    return (num_accurate / len(test_ds)).item()


if __name__ == '__main__':
    try:
        classifier_module = _import_from_path('MNISTClassifier', sys.argv[1])
    except Exception as e:
        score = 0
        metadata = {
            'error': 'Cannot import module',
            'exception': str(e),
        }
    else:
        try:
            model = classifier_module.MNISTClassifier()
        except Exception as e:
            score = 0
            metadata = {
                'error': 'Cannot create model from module',
                'exception': str(e),
                'module': classifier_module.__name__,
            }
        else:
            try:
                model.load_state_dict(torch.load(sys.argv[2], weights_only=True))
            except Exception as e:
                score = 0
                metadata = {
                    'error': 'Failed to load model',
                    'exception': str(e),
                }
            else:
                try:
                    score = get_eval_accuracy(model)
                    metadata = {'error': 'None'}
                except Exception as e:
                    score = 0
                    metadata = {
                    'error': 'Failed to evaluate dataset',
                    'dataset dir': str(get_scoring_data_dir()),
                    'exception': str(e),
                }


    with open(sys.argv[-1], 'w') as f:
        json.dump({'score': score, 'metadata': metadata}, f)
```

## Format code

Now that we’ve written all the python code for our environment, we should format our code using the command

```bash
ruff format
```

This will only work if the venv is activated.

## Prepare run config file

You will use a configuration file `run_config.json` for evaluating the RL environment. This file can be created using the command

```bash
uv run pm_env create-run-config
```

You should now see that `run_config.json` has been created. You should change `task-id` to the current task ID, in this case `"train-mnist"`. You also need to set your `model_api_key` .

## Running environment

We can run our environment using 

```python
uv run pm_env run -c run_config.json -n 3
```

This will launch the environment on podman. If everything was configured successfully, the models should run for a few minutes then output a successful answer.

Once all the packages are installed and the container is built, you can (and to save time, should) run using the `--dev` flag, which reuses the previously built container.

If you make changes to `env_data`, `scoring_data`, or any of the configuration files, you should rebuild the container by running without the `--dev` flag. 

## Files to edit

Most of the files in the `pm_env` repository you will not need to edit. As you have seen in this tutorial, you will need to edit `env_requirements.txt`, `setup_data.py`, `tasks.py`, and `pyproject.toml` . You will also need to put relevant data and files for the model and the judge in `env_data` and `scoring_data`. You might also need to change `ContainerFile` and/or implement additional tools or judges.

We did not do so in this tutorial, but in practice `fake_model.py` can also used for debugging purposes. While writing this tutorial, I didn’t use `fake_model.py` and as a result wasted a lot of time debugging `score_mnist_classifier.py`. 

# Troubleshooting Model Behavior

Now that our environment is setup, we can evaluate the model’s outputs. When I ran the command command `uv run pm_env run -c run_config.json -n 3` , two of the three tasks completed successfully, but one task failed with `error: Cannot import module` and `exception: [Errno 2] No such file or directory: '/workdir/classifier.py` . The model said `I apologize, but I've run into the time limit issue. The training took longer than the 5-minute cumulative bash time limit allowed. Let me explain what happened and provide you with the solution files: ...` 

This shows one of the quirks of the student, which is that the students often aren’t good at predicting how long training on MNIST will take. Perhaps this is because they normally have access to a GPU, but here they are running on CPU. 

Other student quirks that I saw while writing this script are:

- Because we deleted the test set from `env_data`, the student can’t use `torchvision.datasets.MNIST` without an error. I told the student that the test set was deleted, but the student (a) didn’t realize there would be an issue with `torchvision.datasets.MNIST` and (b) still tried writing code to evaluate performance on the test set. To prevent this from happening, I had to explicitly tell the student `This means that torchvision.datasets.MNIST will not work. You will need to write your own custom Dataset.` 

- The student had some trouble with saving models in `torch` , seeming to misunderstand how to use `save_weights` in `torch.save`. It often failed to save a model, got errors as a result, yet still claimed it had saved the model successfully. 
    - Though the `instructions` I wrote above seem to work, another possibility would be to have the student write a function that loads the model. This way we only need access to a single file.


At this point, you should be ready to start building environments! Your next steps are to look at [Playbook](playbook.md), [MLE Env Details](mle-env-details.md), [Reward Hacking](reward-hacking.md), and [Task Review Rubric](task-review-rubric.md). When you are ready to submit, read through [Task Submission Checklist](task-submission-checklist.md).


