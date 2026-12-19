# MCQ Generator

Generate multiple-choice, True/False, and Yes/No questions from the command line using language models through LiteLLM. The prompts encourage clear, varied questions, but generated content is not independently fact-checked.

## Installation

Use Python 3.10 or newer. From the project root, create and activate a virtual environment, then install the package and its dependencies:

```bash
python3 -m venv mcqenv
source mcqenv/bin/activate
python -m pip install -e .
```

On Windows PowerShell, activate it with `mcqenv\Scripts\Activate.ps1` instead of `source mcqenv/bin/activate`. Activate the environment again in each new terminal before running the commands below. Your shell prompt should then show `(mcqenv)`.

Set the API key for the provider you plan to use. For example:

```bash
export PERPLEXITY_API_KEY="your-key"
# Or use OPENAI_API_KEY for OpenAI, or ANTHROPIC_API_KEY for Claude.
```

On Windows PowerShell, use `$env:PERPLEXITY_API_KEY="your-key"` for the current terminal session. Keep keys private and do not commit them to the repository.

## Generate questions

### Multiple choice

```bash
python scripts/mcq_generate_cli.py \
  --field "Physics" \
  --subfield "Mechanics" \
  --difficulty hard \
  --count 5 \
  --options 4 \
  --correct-answers 1 \
  --provider perplexity \
  --model sonar \
  --save questions.json
```

`--correct-answers 0` requests a “None of the Above” key; a value equal to `--options` requests “All of the Above.” Other values request that exact number of option letters. The tool validates parsed answer labels and reports an error if it cannot parse the requested number of questions.

### True/False or Yes/No

```bash
python scripts/binary_question_cli.py \
  --field "Biology" \
  --difficulty easy \
  --count 5 \
  --question-type true_false \
  --provider openai \
  --model gpt-4o-mini
```

### Input parameters

Both commands accept these parameters:

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `--field`, `-f` | Yes | — | Main subject or topic, such as `Physics` or `Biology`. |
| `--subfield`, `-sf` | No | None | Narrower topic within the field, such as `Mechanics`. |
| `--difficulty`, `-d` | No | `medium` | Difficulty: `easy`, `medium`, or `hard`. |
| `--count`, `-c` | No | `5` | Number of questions to generate; must be at least 1. |
| `--max-tokens` | No | MCQ: `3000`; binary: `2000` | Maximum output tokens requested from the language model; must be at least 100. |
| `--provider` | No | `perplexity` | Provider: `openai`, `claude`, `perplexity`, or `litellm`. Set the matching provider API key in your environment. |
| `--model` | No | `sonar` | Model name for the selected provider. You may pass a provider-qualified LiteLLM model ID, for example `openai/gpt-4o-mini`. |
| `--save` | No | Generated filename | JSON output path. If omitted, the command creates a filename automatically. |

The multiple-choice command also accepts:

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `--options`, `-o` | Yes | — | Number of answer options per question; must be greater than 1. |
| `--correct-answers` | No | `1` | Number of correct option letters. Use `0` for “None of the Above,” or set it equal to `--options` for “All of the Above.” It cannot exceed the number of options. |

The binary command also accepts `--question-type`, `-qt` (default `true_false`), which selects `true_false` or `yes_no`. Binary questions are displayed after generation.

## Python package

The `mcq_generator` package exposes `MCQGenerator`, `BinaryQuestionGenerator`, and the prompt and analysis helpers. See [docs/CLI_USAGE.md](docs/CLI_USAGE.md) for command details and JSON output examples.

## Streamlit apps

The repository includes Streamlit applications. Their setup and launch instructions are in [apps/README.md](apps/README.md). The alternative `mcq_generator.py` app currently uses a separate OpenAI implementation with fixed four-option, single-answer questions; its behavior differs from the configurable LiteLLM CLI.

## Tests

The test suite uses Python's built-in `unittest` and covers the CLI output and validation, prompt construction, and question parsing. From the repository root, activate the `mcqenv` virtual environment created during installation and run:

```bash
make test
```

You can also run the tests directly with the active Python environment:

```bash
python -m unittest discover tests -v
```
