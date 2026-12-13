import torch, gradio as gr
from transformers import pipeline
device=0 if torch.cuda.is_available() else -1
fill_mask=pipeline("fill-mask",model="bert-base-uncased",device=device)
def predict(text):
    if "[MASK]" not in text: return "Include the exact token [MASK] in your sentence."
    return "\n".join(f"{x['token_str'].strip()}: {x['score']:.3%} — {x['sequence']}" for x in fill_mask(text,top_k=5))
gr.Interface(predict,gr.Textbox(value="Artificial intelligence is changing the [MASK] of computer science.",lines=2),gr.Textbox(label="Top predictions"),title="BERT Masked Word Prediction").launch()
