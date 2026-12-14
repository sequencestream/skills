"""Example text adapter for a locally cached Hugging Face chat model."""

import json
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

path = sys.argv[1]
max_tokens = int(sys.argv[2]) if len(sys.argv) > 2 else 8
tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
model = AutoModelForCausalLM.from_pretrained(path, local_files_only=True, dtype="auto").to(device).eval()
for line in sys.stdin:
    chat = [{"role": "user", "content": json.loads(line)}]
    message = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True,
                                            enable_thinking=False)
    inputs = tokenizer(message, return_tensors="pt", add_special_tokens=False).to(device)
    with torch.inference_mode():
        tokens = model.generate(**inputs, max_new_tokens=max_tokens, do_sample=False)
    answer = tokenizer.decode(tokens[0, inputs.input_ids.shape[1]:], skip_special_tokens=True)
    print(json.dumps(answer), flush=True)
