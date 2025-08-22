import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory,directory))
        abs_wd = os.path.abspath(working_directory)
        if not abs_path.startswith(abs_wd):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(abs_path):
            return f'Error: "{directory}" is not a directory'
        files = os.listdir(abs_path)
        fstr= []
        for f in files:
            abs_f = os.path.join(abs_path,f)
            f_size = os.path.getsize(abs_f)
            f_isdir = os.path.isdir(abs_f)
            fstr.append(f"- {f}: file_size={f_size} bytes, is_dir={f_isdir}")
        fstr.sort()
        return "\n".join(fstr)
    except Exception as e:
        return f"Error: {e}"
