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

By default, the CLIs use Gemma 4 locally through Ollama. Install [Ollama](https://ollama.com/download), then download the model and start Ollama:

```bash
ollama pull gemma4
```

No API key is needed for the default local model. If you select a hosted provider, set its corresponding API key in your environment and keep it private.

## Generate questions

### Multiple choice

```bash
mcqgen \
  --field "Physics" \
  --subfield "Mechanics" \
  --difficulty hard \
  --count 5 \
  --options 4 \
  --correct-answers 1 \
  --save questions.json
```

After installation, run `mcqgen --help` from the project root to see the available arguments.

`--correct-answers 0` requests a “None of the Above” key; a value equal to `--options` requests “All of the Above.” Other values request that exact number of option letters. The tool validates parsed answer labels and reports an error if it cannot parse the requested number of questions.

### True/False or Yes/No

```bash
mcqgen \
  --field "Biology" \
  --difficulty easy \
  --count 5 \
  --type true_false
```

Use `--type yes_no` for Yes/No questions. The same `mcqgen` command handles all three formats.

### Input parameters

| Parameter | Applies to | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `--field`, `-f` | All | Yes | — | Main subject or topic, such as `Physics` or `Biology`. |
| `--subfield`, `-sf` | All | No | None | Narrower topic within the field, such as `Mechanics`. |
| `--difficulty`, `-d` | All | No | `medium` | Difficulty: `easy`, `medium`, or `hard`. |
| `--count`, `-c` | All | No | `5` | Number of questions to generate; must be at least 1. |
| `--max-tokens` | All | No | `3000` | Maximum output tokens requested from the language model; must be at least 100. |
| `--provider` | All | No | `ollama` | Provider: `ollama`, `openai`, `claude`, `perplexity`, or `litellm`. The default runs locally; hosted providers need their matching API key. |
| `--model` | All | No | `gemma4` | Model name for the selected provider. With Ollama, install Gemma 4 locally using `ollama pull gemma4`. |
| `--save` | All | No | Generated filename | JSON output path. If omitted, the command creates a filename automatically. |
| `--type`, `--question-type`, `-qt` | All | No; required to select a non-default type | `multiple_choice` | Select the overall format: `multiple_choice`, `true_false`, or `yes_no`. For multiple choice, use `--correct-answers` to choose how many answers are correct. |
| `--options`, `-o` | Multiple choice | No | `4` | Number of answer options per question; must be greater than 1. Supplying this with `true_false` or `yes_no` returns an error. |
| `--correct-answers` | Multiple choice | No | `1` | Sets the number of correct option letters: `1` makes a single-answer MCQ; `2` or more makes a multiple-answer MCQ. Use `0` for “None of the Above,” or set it equal to `--options` for “All of the Above.” Supplying this with `true_false` or `yes_no` returns an error. |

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
