# BERT

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/BERT/blob/main/notebooks/BERT_Experiment.ipynb)

## Overview

Predicts likely words for a masked token using surrounding text context, demonstrating bidirectional language understanding.

- **Task:** Masked language modeling
- **Pretrained checkpoint:** `bert-base-uncased`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/BERT/blob/main/notebooks/BERT_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Recorded masked-token prediction (one sentence)

The recorded Colab run used the `bert-base-uncased` checkpoint with a fill-mask pipeline.

**Input sentence:**

> Artificial intelligence is changing the [MASK] of computer science.

| Rank | Predicted token | Score | Completed sentence |
|---:|---|---:|---|
| 1 | field | 22.059% | Artificial intelligence is changing the field of computer science. |
| 2 | world | 17.392% | Artificial intelligence is changing the world of computer science. |
| 3 | landscape | 10.178% | Artificial intelligence is changing the landscape of computer science. |
| 4 | face | 8.981% | Artificial intelligence is changing the face of computer science. |
| 5 | nature | 6.105% | Artificial intelligence is changing the nature of computer science. |

- **Top prediction:** `field` (22.059%).
- **Checkpoint loading:** The screenshot shows the 440 MB checkpoint downloaded and all 202/202 weight-loading steps completed.
- **Run reference:** [Saved BERT Colab run Gist](https://gist.github.com/JohnJoel4/42d04a485514eacd624325428ce287bf)

**Interpretation:** BERT uses the surrounding context on both sides of the mask to rank plausible replacements. The scores are model token-prediction scores for this one sentence, not classification accuracy or a measure of general language understanding. The top candidate is a plausible contextual completion, but other candidates are also linguistically possible.

**Evaluation status:** Single-sentence smoke test only. A broader evaluation would use a representative set of masked sentences and compare the model's predictions with known target tokens.

## Limitations

The base BERT checkpoint predicts masked tokens; it is not a chat assistant and should not be treated as a general-purpose answer engine.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible pretrained masked-language-modeling workflow. A single-sentence prediction result is documented below; broader evaluation remains future work.
