# Caveats

## Sequence Is Not The Whole System

DNA sequence is important, but gene regulation also depends on:

- cell type
- developmental state
- chromatin accessibility
- transcription factor abundance
- DNA methylation
- 3D genome organization
- genotype background
- environment
- disease state
- treatment

A sequence-only prediction is a hypothesis about regulatory potential.

## Fine-Tuning Can Mislead

A fine-tuned model can look strong for the wrong reason.

Common problems:

- negatives are too easy
- train and test regions overlap
- chromosome leakage
- batch effects
- labels are noisy
- model learns GC content instead of regulatory grammar
- held-out test set is not biologically independent

## Attention Is Not A Complete Explanation

Attention can be useful for inspection, but high attention does not automatically prove causal importance. Interpretation should be checked with perturbation methods, motif analysis, orthogonal data, or experiment.

## Model Choice Should Match The Question

Use Enformer when:

- long-range sequence context matters
- tissue or assay-specific functional tracks matter
- variant effects on expression-linked signal are the goal

Use DNABERT-2 when:

- the task can be framed with shorter windows
- embeddings or fine-tuned classifiers are useful
- many related sequence classification tasks are expected

## Good Reporting Checklist

Report:

- reference genome version
- genomic coordinates
- sequence window size
- model version
- tokenizer
- training or fine-tuning data
- negative set construction
- split strategy
- evaluation metrics
- baselines
- caveats

