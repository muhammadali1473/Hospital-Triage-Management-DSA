# How C++ and Python Connect - Simple Guide

## The Connection Method: Subprocess Execution

**In simple terms**: Python runs your C++ program like you would run it in the terminal, then reads what it prints.

---

## Visual Explanation

```
┌─────────────────────────────────────────────────┐
│  Python Code                                    │
│                                                 │
│  subprocess.run([                               │
│      "backend.exe",    ← C++ program name      │
│      "data.json",      ← File to use            │
│      "add",            ← Command                │
│      "John",           ← Argument 1             │
│      "25",             ← Argument 2             │
│      "3"               ← Argument 3             │
│  ])                                             │
│                                                 │
│  This is EXACTLY like typing in terminal:       │
│  backend.exe data.json add John 25 3           │
└─────────────────────────────────────────────────┘
                    │
                    │ Executes
                    ▼
┌─────────────────────────────────────────────────┐
│  C++ Program (backend.exe)                     │
│                                                 │
│  int main(int argc, char* argv[]) {            │
│      // argv[0] = "backend.exe"                │
│      // argv[1] = "data.json"                  │
│      // argv[2] = "add"                         │
│      // argv[3] = "John"                        │
│      // argv[4] = "25"                          │
│      // argv[5] = "3"                           │
│                                                 │
│      // Do work...                              │
│                                                 │
│      std::cout << "{...JSON...}";  ← Output    │
│  }                                              │
└─────────────────────────────────────────────────┘
                    │
                    │ Returns JSON
                    ▼
┌─────────────────────────────────────────────────┐
│  Python Code                                    │
│                                                 │
│  result = subprocess.run(...)                   │
│  json_data = json.loads(result.stdout)         │
│                                                 │
│  Now Python has the data!                      │
└─────────────────────────────────────────────────┘
```

---

## Minimal Working Example

Let's create a super simple example you can test right now!

### Step 1: Create a Simple C++ Program

**File: `test_backend.cpp`**
```cpp
#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    // Print what we received
    std::cout << "C++ received " << argc << " arguments:" << std::endl;
    
    for (int i = 0; i < argc; i++) {
        std::cout << "  argv[" << i << "] = " << argv[i] << std::endl;
    }
    
    // Return JSON response
    std::cout << "{"
              << "\"status\": \"success\", "
              << "\"message\": \"Hello from C++!\", "
              << "\"received_args\": " << (argc - 1)
              << "}" << std::endl;
    
    return 0;
}
```

**Compile it:**
```bash
g++ -o test_backend.exe test_backend.cpp
```

### Step 2: Create a Simple Python Program

**File: `test_frontend.py`**
```python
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
```

### Step 3: Run the Test

```bash
python test_frontend.py
```

**Expected Output:**
```
Testing C++ and Python Connection

==================================================
Python is calling C++ with:
  Command: test_backend.exe hello world
==================================================

C++ Output:
C++ received 3 arguments:
  argv[0] = test_backend.exe
  argv[1] = hello
  argv[2] = world
{"status": "success", "message": "Hello from C++!", "received_args": 2}

==================================================

Python received JSON:
  Status: success
  Message: Hello from C++!
  Args received: 2

✅ SUCCESS! Python and C++ are connected!
```

---

## How Your Project Actually Works

### Your Project's Connection Code

**File: `frontend/utils/backend_interface.py`**

```python
import subprocess
import json
import os

# Path to C++ executable
BACKEND_PATH = os.path.join("..", "backend", "backend.exe")
DATA_FILE = os.path.join("..", "data", "queue_data.json")

def run_backend_command(command, args=[]):
    """
    This is THE connection function between Python and C++.
    """
    # Step 1: Build command (like typing in terminal)
    cmd = [BACKEND_PATH, DATA_FILE, command] + [str(arg) for arg in args]
    # Example: ["backend.exe", "data.json", "add", "John", "25", "3"]
    
    # Step 2: Execute C++ program
    result = subprocess.run(
        cmd,
        capture_output=True,  # Capture what C++ prints
        text=True,            # Text mode
        check=True            # Error if fails
    )
    
    # Step 3: Parse JSON response from C++
    return json.loads(result.stdout)

def add_patient(name, age, severity):
    """Wrapper function - makes it easy to add patients"""
    return run_backend_command("add", [name, age, severity])
```

**What happens when you call `add_patient("John", 25, 3)`:**

1. Python builds command: `["backend.exe", "data.json", "add", "John", "25", "3"]`
2. Python executes: `subprocess.run(...)`
3. C++ program starts and receives:
   - `argv[0]` = "backend.exe"
   - `argv[1]` = "data.json"
   - `argv[2]` = "add"
   - `argv[3]` = "John"
   - `argv[4]` = "25"
   - `argv[5]` = "3"
4. C++ does its work (adds patient to queue)
5. C++ prints JSON: `{"status": "success", ...}`
6. Python captures the output
7. Python parses JSON and returns Python dictionary

---

## Step-by-Step: What Happens When You Add a Patient

### In Python (Frontend):

```python
# User clicks "Add Patient" button
name = "John Doe"
age = 25
severity = 3

# Python calls this:
response = add_patient(name, age, severity)
```

### Behind the Scenes:

**1. Python builds command:**
```python
cmd = [
    "backend/backend.exe",      # C++ program
    "data/queue_data.json",     # Data file
    "add",                      # Command
    "John Doe",                 # Name
    "25",                       # Age
    "3"                         # Severity
]
```

**2. Python executes C++:**
```python
result = subprocess.run(cmd, capture_output=True, text=True)
# This runs: backend.exe data/queue_data.json add "John Doe" 25 3
```

**3. C++ receives arguments:**
```cpp
int main(int argc, char* argv[]) {
    // argc = 6 (number of arguments)
    // argv[0] = "backend.exe"
    // argv[1] = "data/queue_data.json"
    // argv[2] = "add"
    // argv[3] = "John Doe"
    // argv[4] = "25"
    // argv[5] = "3"
    
    if (command == "add") {
        std::string name = argv[3];      // "John Doe"
        int age = std::stoi(argv[4]);    // 25
        int severity = std::stoi(argv[5]); // 3
        
        // Create patient and add to queue...
        
        // Send response back to Python
        std::cout << "{\"status\": \"success\", ...}" << std::endl;
    }
}
```

**4. Python receives response:**
```python
# result.stdout contains: '{"status": "success", ...}'
data = json.loads(result.stdout)
# Now data is a Python dictionary: {"status": "success", ...}
```

---

## Proof: Test It Yourself!

### Test 1: Manual Terminal Test

**Open terminal and type:**
```bash
cd backend
backend.exe ../data/queue_data.json add "Test Patient" 30 4
```

**You should see:**
```json
{"status": "success", "message": "Patient added", "patient": {...}}
```

**This proves**: C++ works independently!

### Test 2: Python Test

**Create `test_connection.py`:**
```python
import subprocess
import json

# Test calling C++ from Python
result = subprocess.run(
    ["backend/backend.exe", "data/queue_data.json", "list"],
    capture_output=True,
    text=True
)

print("C++ Output:")
print(result.stdout)

# Try to parse JSON
try:
    data = json.loads(result.stdout)
    print("\n✅ Python successfully parsed C++ JSON!")
    print(f"Received {len(data)} patients")
except:
    print("\n❌ Failed to parse JSON")
```

**Run it:**
```bash
python test_connection.py
```

**This proves**: Python can call C++ and read the response!

---

## Key Concepts

### 1. Subprocess = Running Programs from Code

```python
# Instead of typing in terminal:
# backend.exe data.json add John 25 3

# You do it in Python:
subprocess.run(["backend.exe", "data.json", "add", "John", "25", "3"])
```

### 2. Command-Line Arguments = How Data is Passed

**C++ receives arguments as:**
```cpp
int main(int argc, char* argv[])
// argc = number of arguments
// argv = array of strings (the arguments)
```

**Python passes arguments as:**
```python
subprocess.run(["program.exe", "arg1", "arg2", "arg3"])
```

### 3. stdout = How C++ Sends Data Back

**C++ sends data:**
```cpp
std::cout << "Hello from C++!" << std::endl;
// This goes to stdout (standard output)
```

**Python receives data:**
```python
result = subprocess.run(..., capture_output=True)
print(result.stdout)  # Prints what C++ sent
```

### 4. JSON = Common Language

**C++ sends JSON:**
```cpp
std::cout << "{\"status\": \"success\"}" << std::endl;
```

**Python reads JSON:**
```python
data = json.loads(result.stdout)
# Now data is a Python dictionary
```

---

## Common Questions

### Q: Why not use Python libraries for everything?

**A**: C++ is faster for data structures. Your priority queue operations are O(log n) and run at machine code speed. Python would be slower.

### Q: Can C++ call Python?

**A**: Yes, but it's more complex. For this project, Python calls C++ (one-way communication).

### Q: Why not use a database?

**A**: JSON file is simpler for this project. A database would work too, but adds complexity.

### Q: What if C++ crashes?

**A**: Python's `subprocess.run()` will raise an error. You can catch it:
```python
try:
    result = subprocess.run(...)
except subprocess.CalledProcessError as e:
    print(f"C++ failed: {e}")
```

### Q: Can multiple Python programs call C++ at the same time?

**A**: Yes, but they need to coordinate (use file locking or a queue). For this project, one user at a time is fine.

---

## Summary

**The Connection:**
1. Python uses `subprocess.run()` to execute C++ program
2. C++ receives arguments via `argv[]`
3. C++ does work and prints JSON to `stdout`
4. Python captures `stdout` and parses JSON
5. Python uses the data

**It's like:**
- Python = Boss giving instructions
- C++ = Worker doing the job
- Terminal/Command Line = Communication channel
- JSON = Common language they both understand

**Test it yourself** with the minimal example above to see it in action!

---

*This guide shows you the actual mechanism connecting C++ and Python in your project.*

