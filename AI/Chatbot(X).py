# import the OpenAI from OpenAI
from openai import OpenAI
client = OpenAI()

# Ask the user the question they wanna get from the AI 
question = input("Ask a question: ")
# Make a response of the AI using a certain model of AI
response = client.chat.completions.create(
    model="gpt-4o-mini",
    input=question
)

print("AI:", response.choices[0].message)
