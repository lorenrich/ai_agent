import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)

        file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

        # Determine if the file path falls within the absolute working directory path
        valid_file_path = file_path_abs.startswith(working_directory_abs)

        if not valid_file_path:
            return f'Error: Cannot read "{file_path_abs}" as it is outside the permitted working directory'
        
        if not os.path.isfile(file_path_abs):
                return f'Error: File not found or is not a regular file: "{file_path_abs}"'


        with open(file_path_abs, "r") as f:
            file_content_string = f.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path_abs}" truncated at {MAX_CHARS} characters]'
    
    except Exception as e:
         print(f"Error: {e}")

    return file_content_string