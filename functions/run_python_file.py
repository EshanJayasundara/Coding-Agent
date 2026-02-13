import os
import subprocess
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args: list=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not a in the working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    final_args = ["python", abs_file_path]
    final_args.extend(args)
    try:
        output = subprocess.run(
            final_args, 
            check=True, 
            timeout=30, 
            capture_output=True, 
            cwd=abs_working_dir
            )
        return f"""
stdout: {output.stdout.decode('utf-8')}
stderr: {output.stderr.decode('utf-8')}
exit_code: {output.returncode}
"""
    except subprocess.CalledProcessError as e:
        return f'Error executing "{file_path}": {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file and get the output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file to run, relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the python file",
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
        }
    )
)