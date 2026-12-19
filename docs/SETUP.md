# MCQ Generator - Setup Guide

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- [Ollama](https://ollama.com/download) for the default local Gemma 4 model

## Step 1: Verify Python Installation

```bash
python3 --version
```

Should show Python 3.10 or higher.

## Step 2: Install the Package

From the project root directory:

```bash
pip install -e .
```

This installs the `mcq_generator` package and its dependencies (`litellm`, `tenacity`, `tqdm`).

## Step 3: Download Gemma 4

```bash
ollama pull gemma4
```

Ollama must be running when you generate questions. The default local setup needs no API key. If you select a hosted provider instead, set its API key in your environment.

## Step 4: Verify Installation

```bash
mcqgen --help
python scripts/binary_question_cli.py --help
```

## Step 5: Generate Your First Questions

```bash
python scripts/mcq_generate_cli.py \
  --field "Python Programming" \
  --difficulty medium \
  --count 3 \
  --options 4 \
  --save first_questions.json
```

## Troubleshooting

### "No module named 'tenacity'"

Make sure you installed the package:
```bash
pip install -e .
```

### "Error: field is required"

All CLIs require `--field` (or `-f`) with a non-empty subject.

### API Key Issues

The default Ollama provider runs locally and needs no API key. For a hosted provider, check that its environment variable is set. For example:
```bash
echo $PERPLEXITY_API_KEY
echo $OPENAI_API_KEY
```

## Next Steps

- Read `QUICK_START.md` for common usage patterns
- Check `CLI_USAGE.md` for detailed command documentation
- Review `CLI_FEATURES.md` for all available features
