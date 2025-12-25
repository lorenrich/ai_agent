import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_directory_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_directory_abs, file_path))

        valid_target_dir = os.path.commonpath([working_directory_abs, target_dir]) == working_directory_abs

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):  # If target points to an existing directory
            return f'Error: Cannot write to"{file_path}" as it is a directory'
        
        # If the directories of the file path do not exist, create them
        parent_dir = os.path.dirname(target_dir)
        if parent_dir:
            os.makedirs(file_path, exist_ok=True)

        # Open the file and overwrite its contents
        with open(target_dir, 'w') as f:
            f.write(content)

    
    except Exception as e:
        return (f"Error: {e}")
    
    # If the overwrite was successful, let us know
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file"
            )
        },
    ),
)