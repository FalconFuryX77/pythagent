import os
import subprocess
def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        comp_obj = subprocess.run(command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30)
        output_string = ""
        if comp_obj.returncode != 0:
            output_string += f'Process exited with code {comp_obj.returncode}'
        if comp_obj.stderr == "" and comp_obj.stdout == "":
            output_string += f'\nNo output produced'
        else:
            if comp_obj.stdout:
                output_string += f'\nSTDOUT: {comp_obj.stdout}'
            if comp_obj.stderr:
                output_string += f'\nSTDERR: {comp_obj.stderr}'
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file within the working directory and returns its output.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional arguments to be added to base command",
                },
            },
            "required": [
                "file_path"
            ],
        },
    },
}