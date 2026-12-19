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

Both CLIs accept `--field` (required), `--subfield`, `--difficulty` (`easy`, `medium`, `hard`), `--count` (default `5`), `--max-tokens`, `--provider` (`openai`, `claude`, `perplexity`, `litellm`), `--model`, and `--save`. The MCQ CLI also requires `--options` and accepts `--correct-answers`. The binary CLI accepts `--question-type` (`true_false` or `yes_no`). `--max-tokens` defaults to `3000` for MCQ and `2000` for binary generation. Binary questions are displayed after generation.

## Python package

The `mcq_generator` package exposes `MCQGenerator`, `BinaryQuestionGenerator`, and the prompt and analysis helpers. See [docs/CLI_USAGE.md](docs/CLI_USAGE.md) for command details and JSON output examples.

## Streamlit apps

The repository includes Streamlit applications. Their setup and launch instructions are in [apps/README.md](apps/README.md). The alternative `mcq_generator.py` app currently uses a separate OpenAI implementation with fixed four-option, single-answer questions; its behavior differs from the configurable LiteLLM CLI.

## Tests

Run the test suite from the repository root:

```bash
python -m unittest discover tests -v
```
