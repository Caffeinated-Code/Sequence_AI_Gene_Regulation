# Fine-Tuning Sequence Models

Fine-tuning turns a general pretrained model into a task-specific model.

## Step 1: Define The Biological Question

Bad question:

> Can AI find regulatory biology?

Better question:

> Can a sequence model classify active enhancers in K562 cells from matched inactive candidate regions?

Good fine-tuning starts with a precise label.

## Step 2: Build The Dataset

A regulatory dataset should include:

- genomic coordinates
- reference genome version
- sequence windows
- labels
- tissue or cell type
- assay type
- replicate or confidence metadata
- train, validation, and test split information

## Step 3: Avoid Leakage

Leakage means the model sees information during training that makes the test set easier than it should be.

Common genomics leakage problems:

- overlapping windows across train and test
- same locus represented multiple ways
- reverse complements split across train and test
- nearby variants from the same LD block split across train and test
- random splits that ignore chromosome structure
- technical batch labels correlated with the class

Safer options:

- chromosome-based splits
- locus-level splits
- family-level or species-level splits when relevant
- removing near-duplicate sequences

## Step 4: Choose Model Strategy

| Strategy | When useful |
|---|---|
| frozen embeddings + simple classifier | small dataset, fast baseline |
| fine-tune final layers | moderate data, lower compute |
| full fine-tuning | larger dataset, stronger adaptation |
| train from scratch | rare; needs very large data and compute |

## DNABERT-2 Fine-Tuning Pattern

DNABERT-2 is often fine-tuned like a text classifier.

Typical setup:

1. prepare labeled DNA sequences
2. tokenize each sequence with the DNABERT-2 tokenizer
3. attach a classification or regression head
4. train on labeled examples
5. evaluate on a leakage-controlled test set

Example tasks:

- enhancer vs matched inactive region
- promoter vs non-promoter
- splice donor vs non-splice sequence
- pathogenic regulatory variant window vs benign-like matched window

For small projects, a strong baseline is:

1. freeze DNABERT-2
2. extract embeddings
3. train logistic regression, random forest, or a small neural network
4. compare against GC content and k-mer baselines

This is easier to debug than full fine-tuning.

## Enformer Fine-Tuning Pattern

Enformer fine-tuning is usually heavier because the model uses long DNA windows and predicts many output tracks.

Typical setup:

1. extract long sequence windows around loci
2. align labels to genomic bins or gene-level summaries
3. load pretrained Enformer weights
4. freeze most of the model or use a small learning rate
5. replace or add an output head for the new assay
6. evaluate by chromosome-held-out splits

Example tasks:

- adapt to a new cell-type CAGE-like expression assay
- predict pseudobulk accessibility from sequence
- score variant effects for a disease-relevant tissue context
- train a small head on top of Enformer embeddings

Enformer fine-tuning should be treated as a serious compute project, not a quick notebook exercise.

## Step 5: Evaluate Properly

Use metrics that match the biology.

| Situation | Useful metrics |
|---|---|
| balanced classification | accuracy, F1, ROC-AUC |
| imbalanced enhancer discovery | PR-AUC, recall at fixed FDR |
| variant prioritization | rank metrics, calibration, enrichment |
| regression | Pearson, Spearman, RMSE |

Always compare against simple baselines:

- GC content
- sequence length
- motif counts
- logistic regression on k-mers
- CNN baseline
- shuffled labels

If a transformer only barely beats GC content, the biological story is weak.

## Step 6: Interpret Carefully

Useful interpretation methods:

- in silico mutagenesis
- saliency or gradient scores
- motif enrichment in high-scoring regions
- attention inspection with caution
- comparison with known annotations
- independent experimental validation

Interpretation should produce hypotheses, not overconfident conclusions.
