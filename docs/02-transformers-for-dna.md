# Transformers For DNA

## Why Use Transformers?

Older sequence models often used local filters. Local filters are useful because motifs are local. A transcription factor binding motif may be only 6-20 bases long.

Gene regulation is not only local. Regulatory logic can also depend on:

- motif combinations
- motif spacing
- strand orientation
- promoter context
- enhancer distance
- chromatin state
- cell type
- long-range enhancer-promoter relationships

Transformers are useful because attention allows sequence positions to exchange information.

## DNA Is Not Exactly Human Language

DNA models borrow ideas from language models, but DNA has its own rules.

| Human text | DNA sequence |
|---|---|
| large vocabulary | four primary bases |
| words have explicit boundaries | regulatory grammar has fuzzy boundaries |
| grammar is usually linear | regulation can depend on 3D genome context |
| meaning is often sentence-level | effect can be tissue-specific and assay-specific |

This is why a DNA language model should not be interpreted exactly like a chatbot model.

## What A DNA Transformer Learns

A DNA transformer can learn signals such as:

- GC-rich promoter regions
- CpG patterns
- transcription factor motifs
- splice donor and acceptor signals
- polyadenylation signals
- repeat patterns
- sequence conservation proxies
- combinations of motifs that distinguish regulatory classes

Learning a motif does not mean the model has proven mechanism. Model interpretation still needs biological validation.

## Model Output Types

Sequence AI models can produce different output types.

| Output | Meaning |
|---|---|
| embedding | numerical representation of a sequence |
| class probability | probability that sequence belongs to a label |
| functional track prediction | predicted assay signal across genomic bins |
| variant effect score | difference between reference and alternate sequence prediction |

Enformer mainly predicts functional genomic tracks. DNABERT-2 is often used to produce embeddings or as a base model for fine-tuned classification.

