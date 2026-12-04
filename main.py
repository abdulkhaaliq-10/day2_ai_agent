import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_model = os.getenv("GEMINI_MODEL")

client = genai.Client(api_key=gemini_api_key)

if not gemini_api_key or not gemini_model:
    raise ValueError("GEMINI_API_KEY or GEMINI_MODEL is not set")


prompt = """  you are a professional programming teacher. what ever question i ask you, you should answer in a way that is easy to understand and follow. you should also provide a code example for the question."""

def ask_ai(user_prompt):

    try:
        response = client.models.generate_content(
            model=gemini_model,
            contents= f"{prompt} \n\n {user_prompt}"
        )
        return response.text
    except errors.GoogleAPIError as e:
        return api_error(f"Error: {e}")


user = "" 

while True:

    try:
        user = input("Enter your prompt: ")
        if user == "exit":
            break
        response = ask_ai(user)
        print(response)
    except KeyboardInterrupt:
        print("Exiting...")
        break
    except Exception as e:
        print(f"Error: {e}")
        continue


