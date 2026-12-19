#!/usr/bin/env python3
"""Backward-compatible wrapper for the MCQ Generator CLI."""

from mcq_generator.cli import _format_model_id, _validate_cli_args, main, setup_model


if __name__ == "__main__":
    main()
