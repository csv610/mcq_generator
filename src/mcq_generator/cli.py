#!/usr/bin/env python3
"""
MCQ Generate CLI - MCQ creation tool
Creates multiple-choice questions using AI with customizable options and difficulty levels
"""

import argparse
import sys
import json
import re
from datetime import datetime
from pathlib import Path

from mcq_generator.binary_question_generator import (
    BinaryQuestionGenerator,
    QuestionConfig as BinaryQuestionConfig,
)
from mcq_generator.mcq_generator import MCQGenerator, QuestionConfig, setup_logger

logger = None


def _format_model_id(provider: str, model_name: str) -> str:
    """Format model ID for LiteLLM."""
    if "/" in model_name:
        return model_name
    return f"{provider}/{model_name}"


def setup_model(provider: str, model_name: str) -> str:
    """Setup LLM model."""
    model = _format_model_id(provider, model_name)
    print(f"✓ Model: {model_name} ({provider})")
    return model


def _validate_cli_args(args) -> None:
    """Validate command-line arguments.

    Args:
        args: Parsed command-line arguments

    Raises:
        ValueError: If any argument value is invalid
    """
    if not args.field or not args.field.strip():
        raise ValueError("Field must be a non-empty string")

    if args.subfield is not None and not args.subfield.strip():
        raise ValueError("Subfield must be a non-empty string if provided")

    if args.count < 1:
        raise ValueError("Number of questions (--count) must be at least 1")

    if args.max_tokens < 100:
        raise ValueError("Max tokens must be at least 100")

    if args.question_type != "multiple_choice":
        if args.options is not None:
            raise ValueError("--options can only be used with --type multiple_choice")
        if args.correct_answers is not None:
            raise ValueError("--correct-answers can only be used with --type multiple_choice")
        return

    if args.options is None:
        args.options = 4
    if args.correct_answers is None:
        args.correct_answers = 1

    if args.options < 2:
        raise ValueError("Number of options (--options) must be greater than 1")

    if args.correct_answers < 0:
        msg = "Number of correct answers must be at least 0 (0 means 'None of the Above')"
        raise ValueError(msg)

    if args.correct_answers > args.options:
        raise ValueError("Number of correct answers cannot exceed number of options")


def _display_binary_questions(questions: list, question_type: str) -> None:
    label = "True/False" if question_type == "true_false" else "Yes/No"
    print(f"\n{label} Questions ({len(questions)} total)\n")
    for index, question in enumerate(questions, 1):
        print(f"Question {index}:\n  {question['question']}")
        print(f"  Answer: {question['correct_answer']}")
        print(f"  Explanation: {question['explanation']}\n")


def _save_binary_questions(
    questions: list, field: str, question_type: str, filename: str = None
) -> str:
    if not filename:
        safe_field = re.sub(r"[^a-zA-Z0-9_-]+", "_", field.strip().lower()).strip("_")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{question_type}_{safe_field}_{timestamp}.json"

    data = {
        "metadata": {
            "field": field,
            "question_type": question_type,
            "count": len(questions),
            "generated_at": datetime.now().isoformat(),
        },
        "questions": questions,
    }
    filepath = Path(filename)
    with filepath.open("w", encoding="utf-8") as output_file:
        json.dump(data, output_file, indent=2)
    return str(filepath)



def main():
    """Main CLI entry point"""
    global logger
    logger = setup_logger()
    parser = argparse.ArgumentParser(
        prog="mcqgen", description="Generate multiple-choice, True/False, or Yes/No questions"
    )

    parser.add_argument("--field", "-f", type=str, required=True, help="Topic or subject field")
    parser.add_argument("--subfield", "-sf", type=str, help="Sub-category within field (optional)")
    parser.add_argument(
        "--difficulty",
        "-d",
        choices=["easy", "medium", "hard"],
        default="medium",
        help="Difficulty level (default: medium)",
    )
    parser.add_argument(
        "--count", "-c", type=int, default=5, help="Number of questions (default: 5)"
    )
    parser.add_argument(
        "--question-type",
        "--type",
        "-qt",
        choices=["multiple_choice", "true_false", "yes_no"],
        default="multiple_choice",
        help="Question format (default: multiple_choice)",
    )
    parser.add_argument(
        "--options",
        "-o",
        type=int,
        default=None,
        help="Options per multiple-choice question (default: 4)",
    )
    parser.add_argument(
        "--correct-answers",
        type=int,
        default=None,
        help='Correct answers per question (0 for "None of the Above", default: 1)',
    )
    parser.add_argument(
        "--max-tokens", type=int, default=3000, help="Max tokens for LLM (default: 3000)"
    )
    parser.add_argument(
        "--provider",
        choices=["ollama", "openai", "claude", "perplexity", "litellm"],
        default="ollama",
        help="LLM provider (default: ollama)",
    )
    parser.add_argument("--model", type=str, default="gemma4", help="Model name (default: gemma4)")
    parser.add_argument(
        "--save", type=str, help="Save to JSON file (auto-generated if not specified)"
    )

    args = parser.parse_args()

    try:
        _validate_cli_args(args)
        model = setup_model(args.provider, args.model)
        if args.question_type == "multiple_choice":
            engine = MCQGenerator(model)
            config = QuestionConfig(
                field=args.field,
                difficulty=args.difficulty.capitalize(),
                num_questions=args.count,
                num_options=args.options,
                num_correct_answers=args.correct_answers,
                max_tokens=args.max_tokens,
                subfield=args.subfield,
            )
            filepath = engine.generate(config, args.save)
            with open(filepath, encoding="utf-8") as question_file:
                data = json.load(question_file)
            engine.display_questions(data["questions"])
        else:
            generator = BinaryQuestionGenerator(model)
            config = BinaryQuestionConfig(
                field=args.field,
                difficulty=args.difficulty.capitalize(),
                num_questions=args.count,
                question_type=args.question_type,
                max_tokens=args.max_tokens,
                subfield=args.subfield,
            )
            questions = generator.generate_questions(config)
            if not questions:
                raise RuntimeError("No questions were generated")
            _display_binary_questions(questions, args.question_type)
            filepath = _save_binary_questions(
                questions, args.field, args.question_type, args.save
            )
            print(f"✓ Saved to '{filepath}'")
    except ValueError as e:
        print(f"Invalid input: {e}", file=sys.stderr)
        logger.error(f"Validation error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
