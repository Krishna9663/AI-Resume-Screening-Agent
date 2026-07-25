"""
Groq LLM Client
Handles communication with the Groq API.
"""

import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("GROQ_API_KEY")

# Check if API key exists
if not api_key:
    raise ValueError(
        "Groq API key not found. Please add GROQ_API_KEY in your .env file."
    )

# Create Groq client
client = Groq(api_key=api_key)


def get_llm_response(prompt):
    """
    Sends a prompt to Groq and returns the AI response.
    """

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=600
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error: {str(e)}"