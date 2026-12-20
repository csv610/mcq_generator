# MCQ Generator - Usage Guide

Use the single `mcqgen` command for multiple-choice, True/False, and Yes/No questions. Select the format with `--type`.

## Installation

```bash
pip install -e .
```

## Setup

The default provider is local Ollama. Install Ollama and pull Gemma 4:

```bash
ollama pull gemma4
```

## Unified Generation CLI

### Basic Usage

```bash
mcqgen \
  --field "Physics" \
  --difficulty hard \
  --count 5 \
  --options 4 \
  --correct-answers 1 \
  --save physics.json
```

### Options

| Flag | Required | Description | Default |
|------|----------|-------------|---------|
| `--field, -f` | Yes | Subject field | - |
| `--subfield, -sf` | No | Sub-category within field | None |
| `--difficulty, -d` | No | easy, medium, hard | medium |
| `--count, -c` | No | Number of questions | 5 |
| `--type` | No; specify to select True/False or Yes/No | multiple_choice, true_false, yes_no | multiple_choice |
| `--options, -o` | No | Options per multiple-choice question (> 1) | 4 |
| `--correct-answers` | No | Correct option letters: 1 for single-answer MCQ; 2+ for multiple-answer MCQ. 0 means None of the Above; equal to `--options` means All of the Above. | 1 |
| `--max-tokens` | No | Max tokens for LLM | 3000 |
| `--provider` | No | ollama, openai, claude, perplexity, litellm | ollama |
| `--model` | No | Model name | gemma4 |
| `--save` | No | Output JSON file | auto-generated |

`--options` and `--correct-answers` apply only to `multiple_choice`. Supplying either with `--type true_false` or `--type yes_no` produces a validation error.

### Examples

```bash
# Minimum required
mcqgen --field "History"

# Custom difficulty and count
mcqgen -f "Biology" -d easy -c 10 -o 4 --save biology.json

# Multiple correct answers ("Select all that apply")
mcqgen -f "Math" -o 5 --correct-answers 2

# "None of the Above" questions
mcqgen -f "Chemistry" -o 4 --correct-answers 0
```

### True/False and Yes/No examples

```bash
# True/False questions
mcqgen -f "Physics" --type true_false

# Yes/No questions
mcqgen -f "History" --type yes_no
```

## JSON Output Format

### MCQ Format

```json
{
  "field": "Physics",
  "subfield": "Mechanics",
  "generated_at": "2024-11-23T10:30:45.123456",
  "question_count": 5,
  "questions": [
    {
      "question": "What is the SI unit of force?",
      "options": ["Newton", "Joule", "Watt", "Pascal"],
      "correct_answer": ["A"]
    }
  ]
}
```

### Binary Question Format

```json
{
  "metadata": {
    "field": "Biology",
    "question_type": "true_false",
    "count": 3,
    "generated_at": "2024-11-23T10:30:45.123456"
  },
  "questions": [
    {
      "question": "The heart has four chambers.",
      "correct_answer": "True",
      "explanation": "The human heart has four chambers: two atria and two ventricles."
    }
  ]
}
```

## Logging

- The `mcqgen` command logs to `mcq_generate.log`

## Troubleshooting

### Validation Errors

```
Invalid input: Field must be a non-empty string
Invalid input: Number of options (--options) must be greater than 1
Invalid input: Max tokens must be at least 100
```

### Provider Errors

For the default local provider, make sure Ollama is running and Gemma 4 is installed with `ollama pull gemma4`. For a hosted provider, check that its API key is set and valid.
