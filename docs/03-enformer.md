# Enformer

## What Enformer Is

Enformer is a deep learning model for predicting gene expression and chromatin-related genomic signals directly from DNA sequence.

It was introduced by Avsec and colleagues in Nature Methods in 2021. The model combines convolutional layers with transformer attention so it can use long-range sequence context.

## What Goes In

Enformer takes a long DNA sequence as input.

The original model uses about 200 kb of DNA sequence context and makes predictions at 128 bp resolution.

## What Comes Out

Enformer predicts thousands of functional genomic tracks, including signals related to:

- CAGE expression
- chromatin accessibility
- transcription factor binding
- histone marks

These outputs are cell-type or tissue-contextualized because the training labels come from many functional genomics assays.

## Why It Was Important

Many enhancers act far from transcription start sites. Previous models had more limited effective context. Enformer used attention to integrate information from longer sequence windows, including distal regulatory elements.

This made it useful for:

- gene expression prediction
- enhancer prioritization
- noncoding variant effect prediction
- regulatory fine-mapping hypotheses

## How Variant Effect Prediction Works

A common workflow:

1. take the reference DNA sequence
2. make an alternate sequence with the variant
3. run both through Enformer
4. compare predicted output tracks
5. focus on relevant tissue or cell-type tracks

The result is a predicted regulatory effect, not a clinical answer.

## Fine-Tuning Enformer

Fine-tuning Enformer can mean:

- freezing most pretrained layers and training a small output head
- adapting the model to a new assay
- adapting to a new organism or cell type
- training on pseudobulk single-cell data or custom epigenomic data

Fine-tuning is expensive compared with small classifiers. It usually benefits from GPU resources, careful genomic splits, and enough labeled data.

## Caveats

- Enformer needs long sequence context.
- It is compute-heavy.
- Predictions are limited by training assays and tissues.
- A predicted expression change does not prove causal biology.
- Variant interpretation can be confounded by linkage disequilibrium in population data.
- Sequence-only models do not directly observe environment, genotype-specific chromatin, disease state, or treatment state.

## Good Use Case

Use Enformer when the biological question depends on long-range regulatory sequence and functional genomic outputs.

Example:

> Does a noncoding variant near an enhancer reduce predicted expression-linked signal in a relevant tissue?

