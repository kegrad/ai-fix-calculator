from google.genai import types

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python import run_python_file
from functions.write_file import write_file


def call_function(function_call_part, verbose = False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    argslist = function_call_part.args
    argslist["working_directory"]="./calculator"

    if verbose:
        print(f"Argslist dict now: {argslist}")

    if function_call_part.name == "get_file_content":
        r=get_file_content(**argslist)
    elif function_call_part.name == "get_files_info":
        r=get_files_info(**argslist)
    elif function_call_part.name == "run_python_file":
        r=run_python_file(**argslist)
    elif function_call_part.name == "write_file":
        r=write_file(**argslist)
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": r},
            )
        ],
    )