import os.path

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
            ),
        },
    ),
)



def get_files_info(working_directory, directory="."):
    current_directory = os.path.join(os.path.abspath(working_directory), directory)
    if os.path.abspath(current_directory).startswith(os.path.abspath(working_directory)):
        if os.path.isdir(current_directory):
            files = os.listdir(current_directory)
            if len(files) == 0:
                return "Error: directory is empty"
            output = ""
            for file in files:
                file_directory = os.path.join(current_directory, file)
                output += f"- {file}: file_size={os.path.getsize(file_directory)}, is_dir={os.path.isdir(file_directory)}\n"

            return output
        else:
            return f'Error: "{directory}" is not a directory'
    else:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

