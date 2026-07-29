# DNABERT-2

## What DNABERT-2 Is

DNABERT-2 is a genome foundation model. It uses transformer architecture ideas to learn representations of DNA sequences across many species.

The model was introduced as an efficient successor to the original DNABERT. It uses learned tokenization rather than fixed k-mer tokenization.

## Why Tokenization Matters

The original DNABERT used fixed k-mers. Fixed k-mers are easy to understand, but they can be inefficient because overlapping k-mers repeat much of the same information.

DNABERT-2 uses byte-pair encoding-style tokenization. This lets the tokenizer learn useful DNA chunks from data.

## What Goes In

DNABERT-2 usually takes shorter DNA sequences than Enformer.

Examples:

- promoter windows
- enhancer candidates
- splice regions
- motif-containing regulatory sequences
- bacterial or viral genome fragments
- short variant-centered windows

## What Comes Out

DNABERT-2 can produce:

- sequence embeddings
- token embeddings
- fine-tuned classification predictions
- fine-tuned regression predictions

The pretrained model alone is not a specialized expression predictor. It becomes task-specific after fine-tuning.

## Example Fine-Tuning Tasks

- promoter classification
- enhancer classification
- splice site classification
- methylation-associated sequence classification
- species or taxonomy-related tasks
- regulatory element annotation

## Why It Is Useful

DNABERT-2 is useful when the project needs a general DNA representation model that can be adapted to a labeled dataset.

It can be easier to fine-tune than a very large long-context functional genomics model.

## Caveats

- A strong embedding does not automatically mean a correct biological mechanism.
- Short input windows may miss distal regulation.
- Fine-tuning quality depends heavily on labels, negatives, splits, and leakage control.
- Random genomic splits can inflate performance if similar nearby sequences appear in both train and test sets.
- Model confidence is not the same as biological certainty.

## Good Use Case

Use DNABERT-2 when the biological question can be framed as a sequence classification or embedding task.

Example:

> Does this 1 kb DNA window look more like an active enhancer than a matched negative sequence?

