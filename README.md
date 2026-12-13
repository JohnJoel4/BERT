---
title: BERT
emoji: 📝
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# BERT

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/BERT/blob/main/notebooks/experiment.ipynb)

## Overview

Predicts likely words for a masked token using surrounding text context, demonstrating bidirectional language understanding.

- **Task:** Masked language modeling
- **Pretrained checkpoint:** `bert-base-uncased`
- **Training:** No training or fine-tuning; inference with pretrained weights.
- **Notebook:** [Open the experiment in Google Colab](https://colab.research.google.com/github/JohnJoel4/BERT/blob/main/notebooks/experiment.ipynb)

## Repository structure

```text
BERT/
├── app.py
├── requirements.txt
└── notebooks/
    └── experiment.ipynb
```

## Run the notebook

1. Open the Colab badge above.
2. Select a GPU runtime when recommended.
3. Run cells from top to bottom.
4. Try different inputs and record output quality, limitations, and runtime.

## Run the interactive demo locally

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

The Gradio app entry point is prepared for a Hugging Face Gradio Space. A live Space URL will be added after the Space is created and deployment succeeds; no live URL is claimed yet.

## Experiments and evaluation

This is an inference-focused learning experiment with a reproducible smoke test. Run a larger representative test set and document the hardware and evaluation method before treating results as a benchmark.

## Limitations

The base BERT checkpoint predicts masked tokens; it is not a chat assistant and should not be treated as a general-purpose answer engine.

## Model source

The checkpoint is loaded from its upstream model repository at runtime. Review its model card, terms, and license before redistribution or commercial use.

## Scope

This educational project demonstrates loading and using a pretrained model. It does not claim universal accuracy or suitability for high-stakes decisions.
