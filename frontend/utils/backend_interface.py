import subprocess
import json
import os
import sys

# Path to the C++ executable
# Assuming we run the streamlit app from the 'frontend' directory
# and the backend executable is in '../backend/backend.exe'
BACKEND_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend", "backend.exe"))
DATA_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "queue_data.json"))

def run_backend_command(command, args=[]):
    """Runs the C++ backend executable with the given command and arguments."""
    if not os.path.exists(BACKEND_PATH):
        return {"error": f"Backend executable not found at {BACKEND_PATH}"}
    
    # Ensure data directory exists
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    cmd = [BACKEND_PATH, DATA_FILE, command] + [str(arg) for arg in args]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        try:
            return json.loads(result.stdout)
        except json.JSONDecodeError:
            return {"error": "Invalid JSON response from backend", "raw_output": result.stdout}
    except subprocess.CalledProcessError as e:
        return {"error": f"Backend process failed: {e.stderr}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

def add_patient(name, age, severity):
    return run_backend_command("add", [name, age, severity])

def serve_patient():
    return run_backend_command("serve")

def get_queue():
    return run_backend_command("list")

def get_stats():
    return run_backend_command("stats")
