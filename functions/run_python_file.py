import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_directory_abs, file_path))

        valid_target_dir = os.path.commonpath([working_directory_abs, target_dir]) == working_directory_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        if not os.path.isfile(file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        command = ["python", target_dir]

        if args:
            if isinstance(args, list):
                command.extend(args)
            else:
                command.append(args)

        # Run the command function
        result = subprocess.run(
            command,
            cwd=working_directory_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"

            
            
        
    except subprocess.TimeoutExpired:
        return f"Error: Process timed out after 30 seconds"
    except Exception as e:
        return (f"Error: executing Python file: {e}")
    
    return result


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file in a specified directory relative to the working directory and provide the output of any errors",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file from, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional positional arguments",
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
        },
    ),
)
    