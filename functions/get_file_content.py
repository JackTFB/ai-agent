from config import MAX_CHARACTERS
import os

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Displays content of file specified by the file_path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to display the content from, relative to the working directory."
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    file_directory = os.path.join(os.path.abspath(working_directory), file_path)
    if os.path.abspath(file_directory).startswith(os.path.abspath(working_directory)):
        if os.path.isfile(file_directory):
            with open(file_directory, "r") as f:
                file_content_string = f.read(MAX_CHARACTERS)

            if os.path.getsize(file_directory) > 10000:
                file_content_string += f'\n"{file_path}" truncated at 10000 characters.'
            return file_content_string
        else:
            return f'Error: File not found or is not a regular file: "{file_path}"'
    else:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
