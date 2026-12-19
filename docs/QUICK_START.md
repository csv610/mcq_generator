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
mcqgen \
  --field "Python" \
  --difficulty medium \
  --count 5 \
  --options 4 \
  --save python.json
```

### Generate True/False Questions

```bash
mcqgen \
  --field "Biology" \
  --difficulty easy \
  --count 5 \
  --type true_false
```

## Help

```bash
mcqgen --help
```

## Common CLI Options

| Flag | Description | Default |
|------|-------------|---------|
| `--field, -f` | Subject field (required) | - |
| `--difficulty, -d` | easy, medium, hard | medium |
| `--count, -c` | Number of questions | 5 |
| `--type` | multiple_choice, true_false, yes_no | multiple_choice |
| `--options, -o` | Options per multiple-choice question | 4 |
| `--provider` | ollama, openai, claude, perplexity, litellm | ollama |
| `--model` | Model name | gemma4 |
| `--save` | Output JSON file | auto-generated |

For detailed documentation, see the other docs in this directory.
