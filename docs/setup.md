# Setup

# Pre-Flight Checks

1. Make sure [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Podman](https://podman.io/docs)/[Docker](https://docs.docker.com/get-started/) are installed. No need to setup a docker account.
    - From the root directory of the repository, run `uv sync --extra dev`.


1. Run `uv run pm_env check`. That should print some information about the environment.

1. Run `uv run pm_env create-run-config`. Add `--help` to see options.

1. Check the created `run_config.json` and make sure that you have a valid API key set for the model you are using.

1. Run `uv run pm_env run -c run_config.json -n 3`. This defaults to Podman. Add `--runtime docker` to run with Docker.

1. Wait for the blue-colored message “You can now view your Streamlit app in your browser”.

1. Navigate to the indicated URL ([`localhost:8000`](http://localhost:8000/) ) in your browser. 
    - If the  `uv run pm_env... ` command finishes before you can open this, just rerun it, or you can also follow the ‘view past transcripts’ section near the bottom of this doc. 

    - If you see weird error messages on the dashboard, try reloading the page.

    - When the command finishes, you may see a Logging Error (aiohttp error). This can be ignored (if the transcripts are saved and the score is displayed above the aiohttp error, the run was successful). 




Do you see 3 transcripts show up in your browser? Awesome! 

Wanna run 5 runs in parallel? Replace `-n 3` with `-n 5`.

Now, open `src/pm_env/tasks.py` and have look at `tasks`.

# Tasks

`get_tasks`  returns a list of tasks that are available inside the environment. Each task must have a unique ID, one or more steps, and a list of required tools. 

Each step consists of instructions for the model and a judge to score the model’s performance.

Feel free to play around with this. Change the instructions, re-execute the evaluation run and see how the model works on it.

⚠️ Make sure to update the `task_id` in the `run_config.json` file if you change a task’s ID or add a new task with a different ID.



## Hints

Often it can be helpful to give the student hints about how to solve a task in order to achieve a desired pass rate or reward distribution. The customer we are building environments for currently wants hints to be toggle able - either they are all on, or all off. The starter `get-python-version` task has an example of how to use hints. Please ensure any hints in your task statement support this toggle. Pass rate requirements apply to the with-hints version of the task statement (`  "use_hints": true,` in the run_config.json) 

# Models

Want to try a different model? Pick one from [https://docs.litellm.ai/docs/providers](https://docs.litellm.ai/docs/providers) and change your API key to that provider, e.g., set an OpenAI API key if you use an OpenAI model.

# Scoring

Executing an evaluation run (combination of environment, task, and model) produces a transcript.

A `Judge` takes a transcript and determines how well the model performed. If the model didn’t produce the desired output for a certain step, the judge will set the `continue_task` flag of its scoring result to `False`. This stops the evaluation run and skips any subsequent steps. Using a step-by-step approach makes sure that the model arrived at the correct final solution based on correct assumptions instead of chance. 

Each step of a task ends with a judge scoring the model’s output. Some judges output a binary score and others output a continuous score. The score has to be in the the range [0, 1].

⚠️ Continuous scores should only be used as the last step of the task because only the last step is used as the overall score. 

- `ExactMatchJudge`: This is the preferred way to evaluate exact answers. In your task statement, ask the model to submit answers via the `submit_answers` tool. Each answer must consist of a key and a value. The scoring is considered failed if any answer is missing or if any value does not match the expected value.

- `RegexJudge`: Use this if you want to evaluate answers with a regular expression instead of an exact value. If possible, pass a dictionary of expected patterns and ask the model to submit answers using `submit_answers`. This will match expected patterns only to submitted answers. You can also provide only the patterns and they will get matched to the whole transcript, but this has a higher chance of false positives if the pattern appeared somewhere in the transcript but wasn’t actually an answer from the model.

- `ExecutableJudge`: This judge is intended to allow easy evaluation of model-written code or other files that the model saves into its workdir. See `executable-judge-example` in the `example-environments` repository for example usage.

If you want to implement your own judge, there are a few things you can base the scoring on:

- `transcript.answers`: A key-value store of answers submitted via the `submit_answers` tool.

- `transcript.messages`: The conversation between the environment and the model. Also includes tool calls.

- `transcript.events`: The raw event log. Check out `src/pm_env/schemas/transcript.py` to see all event types.

# Data

Place any data the model should be able to see during task execution in the `env_data` directory. Reference the env data directory in your task instructions with `get_env_data_dir()` (use f-strings) to get the correct path inside and outside of a containerized run.

⚠️ Make sure that you don’t accidentally place the task solution in the `env_data` directory.

Do you need data during the scoring process? Place it in `scoring_data` and access it via `get_scoring_data_dir()` inside your scoring functionality.

- **If your data consists of big binary blobs:** Write a script called `setup_data.py` that downloads/generates (and maybe pre-processes) the data to make sure that your environment can be built reproducibly.

- **If you are working with small textual datasets:** Commit them to version control. You’ll have to remove `env_data/**` or `scoring_data/**`  from `.gitignore`.

# Python Dependencies

Does the model need certain Python packages (numpy, pytest, …) to solve your task? Add them to `env_requirements.txt`  and they will get installed into the model’s virtual environment in the container image.

Does your environment (tools, scoring, task setup, …) need certain Python packages? Add them as dependencies to `pyproject.toml`.

# System Dependencies

Does the model need access to non-Python packages (git, other programming languages, …) to solve your task? Add them to the `Containerfile` where it says `# INSTALL EXTRA SYSTEM DEPENDENCIES HERE`.

# Tools

The model gets access to certain tools via [Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol) (MCP). These tools get exposed to the model via an MCP server. Check out the `src/pm_env/tools` folder to see examples and feel free to add tools specific to your task.

⚠️ Keep in mind that the MCP server runs as root in the container image. Tools like the bash tool switch to the user with uid/gid 1000 first, to limit the model’s access. Other tools should use the bash tool under the hood to ensure isolation.

# Containerization

Each evaluation run gets executed inside a container. What this does:

- Sets up a container with a root user and a `model` user with uid/gid 1000. The model initially finds itself in the `/workdir` folder when starting a task.

- Installs the `pm_env` package into a virtual environment for the root user. That means the model does not have access to the task running machinery and scoring.

- Creates a virtual environment for the model. This gives the model access to Python and Python packages without leaking the environment tools. 

- Copies data from `env_data` into the `/workdir`.

Have a look at the `Containerfile`  to see all details. If you want to make changes to the container setup, go wild, but make sure to not break the model’s isolation.

Just like before, you can watch the transcript in your console or in your browser. Once the run has finished, you can find the transcript at `out/transcript.json`.

Containerization is great but it requires rebuilding the container before each run. The `pm_env` command has a `--dev` flag to speed up iterating on a task. Setting this flag will skip the container build and directly mount `src/pm_env` into the container. You still have to build the container once initially and after making changes to scoring/env data, the Containerfile, or dependencies.

# Network Access

In containerized runs, the model does not have network access. This means that the model cannot access the internet to look up docs, download packages, etc. Make sure you provide the model with all the information and tools it needs to solve the task.

# Running Un-containerized

You can execute a single evaluation run without containerization by passing the `—no-containerized` flag. However, that means the model will have network access and can run arbitrary commands on your machine through the bash tool. Usually this just means bloating your repo with model-generated files, but still, better safe than sorry. We recommend always running with containerized.

# Randomness and Seeding

For environments/tasks that use randomness, it is important to be able to reproduce certain runs. Each evaluation run configuration contains a random seed. It is up to you to seed any random number generators in your environment with that seed, e.g., in a pre-execution hook. 

`run_config.json` omits `random_seed` by default, so that you get a new random seed for each run. If you want to execute runs with a specific seed, add it to `run_config.json`.

# Pre-Execution Hooks

Sometimes your tasks might require some setup before execution, e.g., to initialize a game state or to randomly corrupt a dataset. Define a `pre_hook` on a task to do exactly that. The hook receives the task it is defined on, but you can also pass it other information like the evaluation run configuration. You can do pretty much anything you want in the hook, like connecting to the MCP server or generating data based on the random seed.

The return value of a pre-execution hook gets added as additional metadata to a run’s transcript, so you can inspect it later.

Note that if you use the pre-hook to populate the model’s workdir with files, i.e. a `template.py`with a template for the model to fill out, you should not ask the model to modify `template.py` in place. Instead, ask the model to write a new file with the same spec as `template.py`. This is because `pre_hook` may be called an additional time before grading the problem, in some edge cases (if the MCP tool server needs to be restarted).

# View past Transcripts

If you want to look at transcript from past runs, run `uv run pm_env dashboard <transcript-folder>` with the path to the folder that contains the transcripts. Transcripts are saved to ./out by default (you can change this in the config file). 

# Linting/Testing

Environment repositories ship with tooling to lint and test your code. Much of the existing functionality is covered by unit tests. You can execute them by running pytest. Feel free to run the existing unit tests and write new ones as you make changes, to ensure that nothing breaks. Execute ruff format to format your code and `ruff check` to perform static analysis.

# Use a Fake Model

If you need the model to say something specific, e.g., to try out some of your tooling, insert what the model should say in `fake_model.py`. Then set `use_fake_model` in your `run_config.json` to true. This can also be used to quickly test out part of your environment without waiting for model API calls.





Now you are good to go and build your own environments 🎉 . Understand all of the documentation in this repo within your first day or two:



- The [Playbook](playbook.md) has tips and tricks for quickly building high quality tasks and environments.

- The [MLE Env Details ](mle-env-details.md)page has more information about what kinds of tasks we are currently focused on building, and a list of ideas.

- The [MNIST-RL-Env-Tutorial ](mnist-rl-env-tutorial.md)is a step-by-step tutorial that will walk you through the process of building a new task from scratch. 

- The [Reward Hacking](reward-hacking.md) page has important information about reward hacking and how to avoid it when designing your task and grader. 

- The[ Task Submission Checklist ](task-submission-checklist.md)contains a list of things to check before submitting your task.

- The [Task Review Rubric](task-review-rubric.md) page contains all the criteria your tasks will be reviewed on, before they are marked as complete and ready to submit to the customer. 

- The [Documentation Requirements ](documentation-requirements.md)page contains important information about what documentation to provide for each environment. 

- The [FAQ](faq.md)


