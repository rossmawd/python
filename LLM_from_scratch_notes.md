# Large Language model (from scratch)

## What is an LLM

- We will build a Chat-gpt like LLM, based on the 'transformer' architecture.
- Transforms allow LLMs to pay selective attention to different parts of the input (existing language) when making predictions.

- most LLms today are implemented using the Pytorch deep learning library

| *Pre-training* is the first training you do on your model (before domain specific stuff), so that it has a broad understanding of language |
|---|
| You end up with a *foundation*, aka *base* model|

| *Fine-tuning*: further training to suit the domain |
|---|

**Self Supervised learning**: the model makes it's own labels from the input data

## The transformer architecture

A 'deep neural network' architecture introduced in 2017

- consists of two submodules:
  - A encoder and a decoder

**Encoder**: turns input text into a series of numerical representations or vectors.

**Decoder**: takes these and generates the text output

| both of these contain many layers which are connected by a so-called '*self-attention*' system |
| -- |
|Self-attention allows the LLM to weight the importance of different words in a sequence relative to each other|

See the [documentation][doc] for more.

[doc]: https://example.com/docs
