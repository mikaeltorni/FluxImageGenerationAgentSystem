from typing_extensions import Annotated
import subprocess

def exec_sh(script: Annotated[str, "Valid shell script to execute."]) -> str:
    """Execute a shell script and return the result."""
    try:
        result = subprocess.run(script, shell=True, check=True, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error executing script: {e.stderr}"