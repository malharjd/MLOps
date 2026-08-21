from transformers import pipeline
 
# Load a small AI model
ai = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)
 
question = input("You: ")
 
response = ai(
    question,
    max_new_tokens=100,
    do_sample=True,
    temperature=0.7
)
 
print("\nAI:", response[0]["generated_text"])
