import os
from groq import Groq
from dotenv import load_dotenv

#  Load .env file
load_dotenv()

#  Get API key
api_key = os.getenv("GROQ_API_KEY")

#  Debug print (temporary)
print("DEBUG API KEY:", api_key)

if not api_key:
    raise ValueError(" GROQ_API_KEY not found")

#  Create client
client = Groq(api_key=api_key)


def generate_text(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an AI research assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"