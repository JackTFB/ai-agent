import os.path

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to specified file, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to, relative to the working directory/"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file."
            )
        }
    )
)


def write_file(working_directory, file_path, content):
    file_directory = os.path.join(os.path.abspath(working_directory), file_path)
    if os.path.abspath(file_directory).startswith(os.path.abspath(working_directory)):
        if not os.path.exists(file_directory):
            if not os.path.exists(os.path.dirname(file_directory)):
                try:
                    os.makedirs(os.path.dirname(file_directory))
                except Exception as e:
                    return f"Error: {e}"

        with open(file_directory, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    else:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'