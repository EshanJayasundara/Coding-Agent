import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from call_function import call_function
from config import MAX_ITERATIONS

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

def main():
    print("Hello from agent!")

    if len(sys.argv) < 2:
        print("Usage: python main.py <prompt>")
        print("Usage: python main.py <prompt> --verbose")
        sys.exit(1)

    verbose_flag = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True

    prompt = sys.argv[1]
    print("User Prompt:", prompt)

    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Get the contents of a file
- Write content to a file (create or update)
- Execute a python file with arguments

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    available_tools = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )

    config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        tools=[available_tools]
    )
    
    client = genai.Client(api_key=GOOGLE_API_KEY)
    
    for _ in range(MAX_ITERATIONS):
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=messages,
            config=config
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.function_calls:
            for function_call in response.function_calls:
                tool_response = call_function(function_call, verbose_flag)
                messages.append(tool_response)
                # if verbose_flag:
                #     print("Tool Response:", tool_response)
        else:
            print("Agent Response Text:", response.text)
            return


        # if verbose_flag:
        #     print("User Prompt Tokens:", response.usage_metadata.prompt_token_count)
        #     print("Agent Response Tokens:", response.usage_metadata.candidates_token_count)
        #     print("Total Tokens:", response.usage_metadata.total_token_count)



if __name__ == "__main__":
    main()
