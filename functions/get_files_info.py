
import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, directory))
    if not abs_directory.startswith(abs_working_dir):
        return f'Error: "{directory}" is not a in the working directory'

    try:
        contents = os.listdir(abs_directory)
    except FileNotFoundError:
        return f'Error: "{directory}" is not a in the working directory'

    final_response = ""
    for file in contents:
        file_path = os.path.join(abs_directory, file)
        isdir = os.path.isdir(file_path)
        size = os.path.getsize(file_path)
        final_response += f"- {file}: file_size={size} bytes, isdir={isdir}\n"
    return final_response

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)