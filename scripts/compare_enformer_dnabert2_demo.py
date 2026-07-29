#!/usr/bin/env python3
"""Small educational comparison of Enformer-like and DNABERT-2-like questions.

The scores in this script are transparent toy proxies. They are not pretrained
model outputs. The goal is to teach how to compare sequence-centered regulatory
questions before moving to full Enformer or DNABERT-2 inference.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "regulatory_variant_case_study.csv"


@dataclass(frozen=True)
class SequenceRecord:
    sequence_id: str
    sequence: str
    change: str
    expected_biology: str


def load_records(path: Path = DATA_PATH) -> list[SequenceRecord]:
    with path.open() as handle:
        reader = csv.DictReader(handle)
        return [
            SequenceRecord(
                sequence_id=row["sequence_id"],
                sequence=row["sequence"].upper(),
                change=row["change"],
                expected_biology=row["expected_biology"],
            )
            for row in reader
        ]


def count_motif(sequence: str, motif: str) -> int:
    return sum(1 for index in range(len(sequence) - len(motif) + 1) if sequence[index : index + len(motif)] == motif)


def gc_fraction(sequence: str) -> float:
    informative = [base for base in sequence if base in {"A", "C", "G", "T"}]
    if not informative:
        return 0.0
    return sum(base in {"G", "C"} for base in informative) / len(informative)


def enformer_proxy(sequence: str) -> float:
    """Toy proxy for expression-linked regulatory signal from sequence context."""
    tata = count_motif(sequence, "TATAAA")
    gc_boxes = count_motif(sequence, "GGGCGG") + count_motif(sequence, "GCGCGG")
    ctcf_like = "CCGCGNGGNGGCAG" in sequence
    score = 0.55 * tata + 0.08 * gc_boxes + 0.20 * gc_fraction(sequence)
    if ctcf_like:
        score += 0.05
    return score


def dnabert2_proxy(sequence: str) -> float:
    """Toy proxy for short-window embedding or classifier movement."""
    kmers = [sequence[index : index + 6] for index in range(len(sequence) - 5)]
    motif_richness = len({kmer for kmer in kmers if "N" not in kmer}) / max(len(kmers), 1)
    promoter_tokens = count_motif(sequence, "TATAAA") + count_motif(sequence, "GGGCGG")
    ctcf_like = "CCGCGNGGNGGCAG" in sequence
    score = 0.35 * motif_richness + 0.18 * promoter_tokens + 0.10 * gc_fraction(sequence)
    if ctcf_like:
        score += 0.12
    return score


def interpretation(record: SequenceRecord, enf_delta: float, dna_delta: float) -> str:
    if record.sequence_id.startswith("REF"):
        return "reference sequence"
    if enf_delta < -0.1 and dna_delta < -0.1:
        return "promoter motif disrupted"
    if enf_delta > 0.05 and dna_delta > 0.03:
        return "promoter motif strengthened"
    if "CTCF" in record.sequence_id or "CTCF" in record.change:
        return "insulator-like motif introduced"
    return record.expected_biology


def main() -> None:
    records = load_records()
    reference = records[0]
    ref_enformer = enformer_proxy(reference.sequence)
    ref_dnabert2 = dnabert2_proxy(reference.sequence)

    print("sequence_id              enformer_proxy_delta  dnabert2_proxy_shift  interpretation")
    print("-----------------------  --------------------  --------------------  -------------------------------")

    for record in records:
        enf_delta = enformer_proxy(record.sequence) - ref_enformer
        dna_delta = dnabert2_proxy(record.sequence) - ref_dnabert2
        print(
            f"{record.sequence_id:<23}  "
            f"{enf_delta:>20.3f}  "
            f"{dna_delta:>20.3f}  "
            f"{interpretation(record, enf_delta, dna_delta)}"
        )


if __name__ == "__main__":
    main()

