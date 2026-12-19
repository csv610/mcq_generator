# MCQ Generator - Quick Start

## Installation

```bash
pip install -e .
```

The default provider is local Ollama. Install Ollama, then download Gemma 4:

```bash
ollama pull gemma4
```

## Basic Usage

### Generate MCQs

```bash
python scripts/mcq_generate_cli.py \
  --field "Python" \
  --difficulty medium \
  --count 5 \
  --options 4 \
  --save python.json
```

### Generate True/False Questions

```bash
python scripts/binary_question_cli.py \
  --field "Biology" \
  --difficulty easy \
  --count 5 \
  --question-type true_false
```

## Help

```bash
python scripts/mcq_generate_cli.py --help
python scripts/binary_question_cli.py --help
```

## Common CLI Options

| Flag | Description | Default |
|------|-------------|---------|
| `--field, -f` | Subject field (required) | - |
| `--difficulty, -d` | easy, medium, hard | medium |
| `--count, -c` | Number of questions | 5 |
| `--provider` | ollama, openai, claude, perplexity, litellm | ollama |
| `--model` | Model name | gemma4 |
| `--save` | Output JSON file | auto-generated |

For detailed documentation, see the other docs in this directory.
