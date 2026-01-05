import openai
import os

def generate_code(description):
    """
    Generate Python code based on the description using OpenAI API.
    """
    openai.api_key = os.getenv('OPENAI_API_KEY')
    if not openai.api_key:
        return "Error: OPENAI_API_KEY environment variable not set."

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful Python code generator. Generate clean, well-documented Python code based on the user's description. Include comments and follow best practices."},
                {"role": "user", "content": f"Generate Python code for: {description}"}
            ],
            max_tokens=500,
            temperature=0.7
        )
        code = response.choices[0].message.content.strip()
        return code
    except Exception as e:
        return f"Error generating code: {str(e)}"
