import os, subprocess


from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                min_items=0,
                description="Arguments to pass for executing the Python",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:

        abs_path = os.path.abspath(os.path.join(working_directory,file_path))
        abs_wd = os.path.abspath(working_directory)
        if not abs_path.startswith(abs_wd):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(abs_path):
            return f'Error: File "{file_path}" not found.'
        if not abs_path.endswith(".py"):
             return f'Error: "{file_path}" is not a Python file.'
        
        subprocess_args = []
        subprocess_args.append("uv")
        subprocess_args.append("run")
        subprocess_args.append(abs_path)
        subprocess_args.extend(args)

        try:
            completedprocess = subprocess.run(subprocess_args,timeout=30, capture_output=True)
            retcode = ""
            if completedprocess.returncode != 0:
                retcode = f"\nProcess exited with code {completedprocess.returncode}"
            if completedprocess.stdout == None and completedprocess.stderr == None:
                return f"No output produced.{retcode}"
            return f"STDOUT: {completedprocess.stdout}\nSTDERR: {completedprocess.stderr}{retcode}"
        except Exception as e:
            return f"Error: executing Python file: {e}"

    except Exception as e:
        return f"Error: {e}"