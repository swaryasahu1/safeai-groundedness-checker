"""Check answer claims using simple word overlap, without AI services."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "it", "of", "on", "or", "that", "the", "this", "to",
    "was", "were", "with", "will",
}


@dataclass
class ClaimResult:
    claim: str
    verdict: str
    explanation: str
    matched_terms: list[str]
    missing_terms: list[str]


def split_claims(answer: str) -> list[str]:
    """Split text at sentence punctuation and newlines; discard empty pieces."""
    pieces = re.split(r"(?<=[.!?])\s+|\n+", answer.strip())
    return [piece.strip() for piece in pieces if piece.strip()]


def _terms(text: str) -> set[str]:
    return {
        word.lower()
        for word in re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", text)
        if word.lower() not in STOP_WORDS
    }


def _check_claim(claim: str, reference: str) -> ClaimResult:
    claim_terms = _terms(claim)
    reference_terms = _terms(reference)
    matched = sorted(claim_terms & reference_terms)
    missing = sorted(claim_terms - reference_terms)

    if not claim_terms:
        verdict = "UNSUPPORTED"
        explanation = "No meaningful terms were found to compare with the reference."
    elif not missing:
        verdict = "SUPPORTED"
        explanation = "All meaningful claim terms appear in the reference: " + ", ".join(matched) + "."
    elif matched:
        verdict = "PARTLY_SUPPORTED"
        explanation = (
            "Some meaningful claim terms appear in the reference ("
            + ", ".join(matched)
            + "), while these terms were not found: "
            + ", ".join(missing)
            + "."
        )
    else:
        verdict = "UNSUPPORTED"
        explanation = "No meaningful claim terms were found in the reference. Missing terms: " + ", ".join(missing) + "."

    return ClaimResult(claim, verdict, explanation, matched, missing)


def check_answer(reference: str, answer: str) -> list[dict[str, object]]:
    """Return a verdict and explanation for each sentence-like claim."""
    return [asdict(_check_claim(claim, reference)) for claim in split_claims(answer)]
