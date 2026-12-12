# Groundedness Checker

A small Python command-line tool that splits an AI-generated answer into sentence-like claims and compares their words with a reference policy. It uses deterministic local text matching; it does not call paid APIs or external AI services.

## Requirements

- Python 3.10 or newer
- No runtime dependencies

## Installation

From the project root, install the package in editable mode:

```bash
python -m pip install -e .
```

## Usage

Put the policy and answer in UTF-8 text files, then run:

```bash
groundedness-checker --policy examples/policy.txt --answer examples/supported_answer.txt
```

You can also run it without installing the console command:

```bash
python -m groundedness_checker.cli --policy examples/policy.txt --answer examples/unsupported_answer.txt
```

Run the partly supported example by changing the answer path to `examples/partly_supported_answer.txt`.

Each claim is printed with a verdict:

- `SUPPORTED`: every meaningful word in the claim appears somewhere in the reference.
- `PARTLY_SUPPORTED`: some meaningful words appear, while others do not.
- `UNSUPPORTED`: no meaningful words appear, or the claim contains no meaningful terms to compare.

The checker gives an explanation and lists matched and missing terms. The Python function can also be imported as `from groundedness_checker import check_answer` and called with the reference text and answer text.

## Examples

The `examples/` directory contains one policy and three answers demonstrating a supported claim, an unsupported claim, and a partly supported claim.

## Tests

Run the automated tests from the project root:

```bash
python -m unittest discover -s tests
```

## Limitations

This checker does not understand meaning, context, negation, or paraphrases. It compares individual words without stemming or synonym handling, and a word appearing somewhere in a long policy can count as a match even when the policy does not support the claim's meaning. Sentence splitting is intentionally simple. Treat the verdicts as a basic screening aid and review them yourself for important decisions.
