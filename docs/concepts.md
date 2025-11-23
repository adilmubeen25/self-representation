# Concepts

**Models** solve **tasks** in an **environment**.
The environment computes a **score** for the model's solution to the task.
The model gets **trained** to improve its score on the task.

## Environment

An environment is a container image that provides a controlled, isolated execution context for model evaluation and training. It contains data, tools, and scoring mechanisms necessary for the model to interact with and solve tasks.

### Key Properties

- **Isolation**: Each environment runs in its own container to prevent interference

- **Reproducibility**: Environments are versioned and immutable once built

- **Self-contained**: An environment contains all dependencies, data, and tooling required for task execution

- **Scoring-enabled**: Environments have built-in evaluation mechanisms that are hidden from the model

### Identification

An environment can be uniquely identified by its full container image reference (e.g., `registry.example.com/environments/python-coding:v1.2.3`).

## Task

A task is any kind of input that the model needs to process and generate a response for. Tasks define the specific problem that the model must solve within an environment.

### Task Characteristics

- **Scope**: Tasks can range from simple code completion to complex multi-step workflows

- **Domain**: Programming, data analysis, creative writing, game playing, system administration, etc.

- **Input Format**: Text instructions, file references, API specifications, structured data, etc.

- **Output Expectations**: Code files, analysis reports, trained models, game states, creative content, etc.

### Examples

- "Implement a binary search algorithm in Python with comprehensive tests"

- "Analyze this dataset and provide insights on customer churn patterns"

- "Train a neural network to classify handwritten digits with >95% accuracy"

- "Write a technical specification for a REST API"

## Evaluation Run

An **Evaluation Run** is a single execution instance of a specific environment + task against a specific model. It represents one attempt by a model to solve a task within an environment.

### Run Lifecycle

1. **Setup**: Environment container is instantiated

1. **Mediation**: MCP-based tool interface is established between model and environment

1. **Execution**: Model attempts to solve the task using available tools

1. **Completion**: Model signals task completion or run times out

1. **Scoring**: Hidden evaluation mechanisms assess the solution

1. **Cleanup**: Environment is destroyed and results are recorded

### Run Properties

- **Deterministic ID**: Unique identifier for each run instance

- **Execution Context**: Model version, environment, task, timestamp, resource limits

- **Interaction Log**: Complete transcript of model-environment interactions

- **Score**: How well the model performed

## Score

The score is an assessment of the model's solution quality. Scoring is performed by mechanisms built into the environment but completely hidden from the model during execution.

### Scoring Architecture

- **Multi-step Evaluation**: Scoring can involve multiple independent checks

- **Output Agnostic**: Can evaluate any model output (files, databases, API responses, etc.)

- **Evaluation Methods**: Deterministic testing, AI judge assessment, or hybrid approaches

- **Pass Criteria**: ALL scoring steps must pass for the run to be considered successful

### Pass Rate Calculation

Pass rates are calculated across multiple runs, providing statistical confidence in model capabilities on specific tasks/environments.

## Model-Environment Mediation

A mediation layer manages all interactions between models and environments through the Model Control Protocol (MCP). 

### Responsibilities

- **Tool Discovery**: Identifies available MCP servers within the environment

- **Client Management**: Establishes and maintains MCP client connections

- **Tool Exposure**: Presents environment capabilities to the model as available tools

- **Interaction Routing**: Forwards model requests to appropriate environment services

- **Security Enforcement**: Ensures models cannot access scoring mechanisms or restricted resources

### Architecture

- **MCP Servers**: Environment services expose functionality through MCP protocol

- **MCP Clients**: Mediation layer connects to servers and aggregates capabilities

- **Tool Interface**: Standardized way for models to discover and invoke environment functions

## Promotion Pipeline

Tasks advance through a multi-step pipeline based on quality criteria.

### Promotion Criteria

- **Stability**: The task can be executed without errors.

- **Pass rate**: A model’s pass rate for a task falls within the desired pass rate range.

- **Quality**:** **The task passes all required reviews.



Ready to build environments? [Read the setup guide!](setup.md)


