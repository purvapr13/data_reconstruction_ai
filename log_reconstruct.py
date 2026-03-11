from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

log = "2026-03-04 10:24:01 payment failed user=123 amount 45 USD"

prompt = f"""
Convert log lines into JSON.

Example:
Log: 2026-03-04 login success user=55
JSON: {{"timestamp":"2026-03-04","user_id":"55","action":"login","status":"success"}}

Log: {log}
JSON:
"""

inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=100)
print("Here's reconstructed JSON Logs:\n", tokenizer.decode(outputs[0], skip_special_tokens=True))