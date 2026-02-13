import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path): 
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not a in the working directory'

    file_content_string = ""
    try:
        if os.path.isfile(abs_file_path):
            with open(abs_file_path, 'r') as file:
                file_content_string = file.read(MAX_CHARS)
        else:
            return f'Error: "{file_path}" is not in the working directory'

        if len(file_content_string) >= MAX_CHARS:
            file_content_string += f"... [truncated at {MAX_CHARS} characters]"

        return file_content_string
    except Exception as e:
        return f'Error reading file: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read a file and get the contents in it.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory"
            )
        }
    )
)