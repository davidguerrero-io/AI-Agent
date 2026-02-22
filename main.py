import os
from dotenv import load_dotenv
from google import genai



def main():
    print("Hello from ai-agent!")

    # loading enviroment variables from the .env file using the dotenv library
    load_dotenv()
    # fetch the environment variable (GEMINI_API_KEY)
    api_key = os.environ.get("GEMINI_API_KEY")

    # raise a runtime error if the environment variable (api_key is None) wasn't found
    if not api_key:
        raise RuntimeError("API key not found.")

    # create a new instance of a Gemini client
    client = genai.Client(api_key=api_key)

    # generate a response from the client using a user defined prompt
    user_prompt = "Why is Boot.dev such a great place to learn backend development? use one paragraph maximum."
    client_response = client.models.generate_content(model="gemini-2.5-flash", contents=user_prompt)

    if not client_response.usage_metadata:
        raise RuntimeError("Failed to request usage metadata.")
    

    # Display user promp/client reponse along with usage meta data

    print(f"User promp: {user_prompt}")
    print(f"Prompt tokens: {client_response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {client_response.usage_metadata.candidates_token_count}")
    print(f"Response: \n{client_response.text}")


if __name__ == "__main__":
    main()
