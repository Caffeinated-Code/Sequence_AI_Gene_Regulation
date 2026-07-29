# Sequence AI for Gene Regulation

A beginner-friendly tutorial on Large Language Models, Enformer, and DNABERT-2 for sequence-based regulatory genomics.

This repository is for readers who want to understand what sequence-based AI models do, why they matter for gene regulation, what they can and cannot predict, and how to start comparing them on a small example.

## What You Will Learn

- what an LLM is, without assuming machine learning background
- why DNA can be treated as a sequence language
- how transformer models use attention
- what Enformer predicts from long DNA sequence
- what DNABERT-2 learns from genome-scale sequence pretraining
- how these models can be fine-tuned
- why model outputs need biological interpretation
- how to run a small comparison case study

## Big Picture

Many disease-associated variants sit outside protein-coding regions. They may affect promoters, enhancers, splice signals, transcription factor binding, chromatin accessibility, or tissue-specific expression. Sequence-based AI models try to learn regulatory grammar directly from DNA sequence.

Two useful model families are:

| Model | Main idea | Typical question |
|---|---|---|
| Enformer | Predict functional genomic tracks from long DNA sequence | Will this long genomic region support expression, chromatin accessibility, or TF binding in a tissue or cell type? |
| DNABERT-2 | Learn general DNA sequence representations using a transformer language-model style setup | Does this shorter DNA sequence look like a promoter, enhancer, splice region, motif-containing region, or another labeled class after fine-tuning? |

## Tutorial Map

1. [LLM Basics](docs/01-llm-basics.md)
2. [Transformers For DNA](docs/02-transformers-for-dna.md)
3. [Enformer](docs/03-enformer.md)
4. [DNABERT-2](docs/04-dnabert2.md)
5. [Fine-Tuning](docs/05-finetuning.md)
6. [Case Study](docs/06-case-study.md)
7. [Caveats](docs/07-caveats.md)
8. [References](docs/references.md)

## Visual Overview

![Sequence AI model comparison](assets/sequence_ai_overview.svg)

## Quick Start

Run the small CPU-safe case study:

```bash
python3 scripts/compare_enformer_dnabert2_demo.py
```

Expected output:

```text
sequence_id              enformer_proxy_delta  dnabert2_proxy_shift  interpretation
-----------------------  --------------------  --------------------  -------------------------------
REF_promoter_like                       0.000                 0.000  reference sequence
VAR_TATA_disrupted                     -0.535                -0.177  promoter motif disrupted
VAR_GC_box_strengthened                 0.172                 0.362  promoter motif strengthened
VAR_CTCF_added                         -0.022                 0.150  insulator-like motif introduced
```

The script is intentionally lightweight and has no external Python dependencies. It does not claim to replace real Enformer or DNABERT-2 inference. It teaches what to compare before moving to full pretrained model execution.

## Repository Structure

```text
.
├── assets/
│   └── sequence_ai_overview.svg
├── data/
│   └── regulatory_variant_case_study.csv
├── docs/
│   ├── 01-llm-basics.md
│   ├── 02-transformers-for-dna.md
│   ├── 03-enformer.md
│   ├── 04-dnabert2.md
│   ├── 05-finetuning.md
│   ├── 06-case-study.md
│   ├── 07-caveats.md
│   └── references.md
└── scripts/
    └── compare_enformer_dnabert2_demo.py
```

## Key Takeaway

Enformer and DNABERT-2 are not interchangeable. Enformer is strongest when the question needs long-range regulatory context and functional genomic output tracks. DNABERT-2 is strongest as a general DNA representation model that can be fine-tuned for many sequence classification or embedding tasks.
