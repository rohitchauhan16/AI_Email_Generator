from huggingface_hub import InferenceClient
from prompts import email_prompt

HF_API_KEY = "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"
client = InferenceClient(api_key=HF_API_KEY) 

MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"   # Free & stable model 
# MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"   # Free & stable model  

def generate_email(user_query, tone): 
    prompt = email_prompt(user_query, tone)

    response = client.chat_completion(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.3
    )

    return response.choices[0].message["content"]

