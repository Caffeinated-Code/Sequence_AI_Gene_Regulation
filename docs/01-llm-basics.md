# LLM Basics

## What Is An LLM?

An LLM is a large language model. It learns patterns in sequences.

For human text, the sequence is words or word pieces:

```text
The promoter activates gene expression.
```

For DNA, the sequence is bases:

```text
ACGTGATAAGCGT...
```

The model does not begin with biological understanding. It learns statistical patterns from many examples. After training, the model can turn a sequence into useful numerical representations or predictions.

## Tokens

A token is a piece of a sequence.

In text, tokens may be words or parts of words. In DNA, tokens may be:

- single bases: `A`, `C`, `G`, `T`
- fixed k-mers: `ACG`, `CGT`, `GTA`
- learned sequence chunks, such as byte-pair encoding tokens

The tokenizer decides how the raw sequence is converted into model input.

## Embeddings

An embedding is a vector of numbers that represents a token or sequence.

Think of it as a coordinate system. Similar sequences should end up near each other if the model has learned useful features.

Example:

| Sequence | Possible learned meaning |
|---|---|
| promoter-like sequence | transcription start context |
| enhancer-like sequence | regulatory activity context |
| splice donor region | RNA processing context |
| random sequence | weak regulatory signal |

## Attention

Attention lets a model compare one part of a sequence with other parts.

In biology, this matters because regulatory elements are not always next to the gene they regulate. A promoter may be affected by nearby motifs, distal enhancers, silencers, or insulator-like elements.

## Pretraining

Pretraining teaches a model general sequence patterns before it is asked to solve a specific task.

Common sequence pretraining tasks include:

- predicting masked tokens
- learning whether sequences are similar
- learning compressed representations of long sequences

After pretraining, the model can be fine-tuned for a practical task.

## Fine-Tuning

Fine-tuning means taking a pretrained model and training it further on labeled data.

Examples:

- promoter vs non-promoter classification
- enhancer activity prediction
- splice site classification
- variant effect prediction
- tissue-specific regulatory classification

## Why This Matters For Biology

Biological sequence is full of grammar-like patterns:

- transcription factor motifs
- motif combinations
- motif spacing
- promoter architecture
- splice signals
- enhancer logic
- repetitive elements
- conservation-like constraints

LLMs and transformer models are useful because they can learn patterns that are hard to write as manual rules.

