# Case Study: Comparing Enformer And DNABERT-2

## Goal

Compare how Enformer and DNABERT-2 would be used to reason about a small promoter-like regulatory sequence and three synthetic variants.

This case study is designed to run on any laptop. It uses educational proxy scores so readers can learn the workflow before installing heavy model dependencies.

## Biological Setup

We start with a short promoter-like sequence that contains:

- a TATA-like motif
- GC-rich promoter context
- a short motif that resembles a transcription factor binding site

Then we create variants that:

- disrupt the TATA-like motif
- strengthen a GC-rich motif
- introduce a CTCF-like motif

## Why Compare These Models?

The same DNA change can be asked as two different modeling questions.

| Question | Better model family |
|---|---|
| Does long-range context change predicted expression-linked tracks? | Enformer |
| Does a short sequence window look more promoter-like, enhancer-like, or motif-rich? | DNABERT-2 after task-specific fine-tuning |

## Run The Demo

From the repository root:

```bash
python3 scripts/compare_enformer_dnabert2_demo.py
```

The script reads:

```text
data/regulatory_variant_case_study.csv
```

It prints a compact comparison table.

## How To Read The Output

| Column | Meaning |
|---|---|
| `sequence_id` | reference or variant sequence |
| `enformer_proxy_delta` | toy score standing in for long-context regulatory output change |
| `dnabert2_proxy_shift` | toy score standing in for embedding or classifier shift |
| `interpretation` | plain-language explanation |

Negative values suggest loss of promoter-like regulatory signal in the toy setup. Positive values suggest gain of motif or regulatory-like signal.

## What A Real Enformer Run Would Do

A real Enformer workflow would:

1. extract a long reference genome sequence around the variant
2. create a matched alternate sequence
3. run both through Enformer
4. select relevant output tracks, such as a tissue-specific CAGE track
5. compute alternate minus reference prediction
6. rank variants by predicted regulatory effect

## What A Real DNABERT-2 Run Would Do

A real DNABERT-2 workflow would:

1. extract shorter sequence windows around variants or regulatory elements
2. tokenize sequences with the DNABERT-2 tokenizer
3. generate embeddings or fine-tune a classifier
4. compare reference and alternate embeddings or class probabilities
5. validate whether the predicted class shift makes biological sense

## What This Demo Teaches

This case study teaches the comparison logic:

- Enformer is closer to functional genomics prediction.
- DNABERT-2 is closer to reusable sequence representation learning.
- Both can score variants, but they score them through different model outputs.
- Neither output should be interpreted without controls, baselines, and biological context.

