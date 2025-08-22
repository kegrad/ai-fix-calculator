import os,sys
from dotenv import load_dotenv
from google import genai

from google.genai import types

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function


system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Get file content
- Run a python file
- Write a file

The result of the call will be given to you in a new message.
All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def generate_content(messages,config):
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client.models.generate_content(model="gemini-2.0-flash-001",contents=messages,config=config)

def main():
    print("Hello from ai-agent!")
    load_dotenv()
    if len(sys.argv) < 2:
        print("No query provided")
        sys.exit(1)
    user_prompt = sys.argv[1]

    messages = [types.Content(role="user",parts = [types.Part(text=user_prompt)])]

    verbose_out = False
    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        verbose_out = True


    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)

    for i in range(20):
        o = generate_content(messages,config)
        for can in o.candidates:
            messages.append(can.content)

        print(o.text)

        #if o.text != None and len(o.text) > 0 :
        if o.function_calls == None:
            print(f"Complete after {i} iterations.")
            print(f"{o.text}")
            break
            #raise Exception("No function calls")
        
        for function_call_part in o.function_calls:
            print (f"Calling function: {function_call_part.name}({function_call_part.args})")
            function_call_result = call_function(function_call_part,verbose=verbose_out)
            if verbose_out:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            
            messages.append(types.Content(role="user",parts = [types.Part(text=f"{function_call_result.parts[0].function_response.response}")]))

        if verbose_out:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {o.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {o.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
