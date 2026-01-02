import subprocess
import json
import os

# Path to your C++ executable
BACKEND_PATH = "test_backend.exe"

def call_cpp(arg1, arg2):
    """
    This function calls the C++ program and gets the result.
    """
    # Build the command - exactly like typing in terminal
    cmd = [BACKEND_PATH, arg1, arg2]
    
    print("=" * 50)
    print("Python is calling C++ with:")
    print(f"  Command: {' '.join(cmd)}")
    print("=" * 50)
    
    # Execute the C++ program
    result = subprocess.run(
        cmd,                    # The command to run
        capture_output=True,    # Capture what C++ prints
        text=True,              # Treat output as text (not bytes)
        check=True              # Raise error if C++ fails
    )
    
    print("\nC++ Output:")
    print(result.stdout)
    print("\n" + "=" * 50)
    
    # Parse the JSON response
    try:
        data = json.loads(result.stdout)
        print("\nPython received JSON:")
        print(f"  Status: {data['status']}")
        print(f"  Message: {data['message']}")
        print(f"  Args received: {data['received_args']}")
        return data
    except json.JSONDecodeError:
        print("Error: C++ didn't return valid JSON")
        return None

# Test it!
if __name__ == "__main__":
    print("Testing C++ and Python Connection\n")
    
    # Call C++ with two arguments
    result = call_cpp("hello", "world")
    
    if result:
        print("\n✅ SUCCESS! Python and C++ are connected!")
    else:
        print("\n❌ FAILED! Check the output above.")

