import os
import subprocess
import sys

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes python file with arguments if specified, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to execute, relative to the working directory/"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to execute with the file if provided."
                ),
                description="List of arguments to execute with the file if provided.",
            )
        },
        required=["file_path"]
    )

)


def run_python_file(working_directory, file_path, args=[]):
    file_directory = os.path.join(os.path.abspath(working_directory), file_path)
    if os.path.abspath(file_directory).startswith(os.path.abspath(working_directory)):
        if os.path.exists(file_directory):
            if file_directory.endswith(".py"):
                try:
                    arguments = [sys.executable, file_directory]
                    arguments.extend(args)
                    completed_process = subprocess.run(timeout=30, args=arguments,
                                                       capture_output=True, text=True)
                    stdout = completed_process.stdout
                    stderr = completed_process.stderr
                    output = f"STDOUT: {stdout}\nSTDERR: {stderr}"
                    if completed_process.returncode != 0:
                        output += f"\nProcess exited with code {completed_process.returncode}"
                    if stdout is None and stderr is None:
                        return "No output produced"
                    return output
                except Exception as e:
                    return f"Error: executing Python file: {e}"
            else:
                return f'Error: "{file_path}" is not a Python file.'
        else:
            return f'Error: File "{file_path}" not found.'
    else:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'