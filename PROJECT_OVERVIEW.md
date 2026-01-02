# Hospital Emergency Queue System - Project Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture Overview](#architecture-overview)
3. [Why C++ and Python?](#why-c-and-python)
4. [How C++ and Python Communicate](#how-c-and-python-communicate)
5. [Data Flow Examples](#data-flow-examples)
6. [Project File Structure](#project-file-structure)
7. [Step-by-Step Workflow](#step-by-step-workflow)
8. [Key Design Decisions](#key-design-decisions)

---

## Project Overview

This project is a **Hospital Emergency Queue Management System** that prioritizes patients based on their medical severity and arrival time. It demonstrates a hybrid architecture combining:

- **C++ Backend**: Implements a high-performance Max-Heap Priority Queue data structure
- **Python Frontend**: Provides a user-friendly web interface using Streamlit

The system allows hospital staff to:
- Add patients with severity levels (1-5, where 5 is critical)
- View patients in priority order
- Serve the highest priority patient
- Monitor real-time statistics

---

## Architecture Overview

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Python Frontend (Streamlit)              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  app.py      │  │  Components  │  │   Utils      │     │
│  │  (Main UI)   │→ │  (UI Parts)  │→ │  (Backend    │     │
│  │              │  │              │  │   Interface) │     │
│  └──────────────┘  └──────────────┘  └──────┬───────┘     │
└──────────────────────────────────────────────┼─────────────┘
                                               │
                                               │ Subprocess Call
                                               │ (Command Line)
                                               ▼
┌─────────────────────────────────────────────────────────────┐
│                    C++ Backend (Executable)                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  main.cpp    │→ │ PriorityQueue │→ │  Patient    │     │
│  │  (CLI Entry) │  │  (Max-Heap)   │  │  (Data)     │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                               │
                               │ JSON File I/O
                               ▼
                    ┌──────────────────────┐
                    │  queue_data.json     │
                    │  (Persistent Storage)│
                    └──────────────────────┘
```

### Communication Flow

1. **User interacts** with Streamlit web interface
2. **Python frontend** calls backend interface functions
3. **Backend interface** executes C++ executable via subprocess
4. **C++ backend** processes command, updates priority queue
5. **C++ backend** saves/loads data from JSON file
6. **C++ backend** returns JSON response via stdout
7. **Python frontend** parses JSON and updates UI

---

## Why C++ and Python?

### Why C++ for the Backend?

**Performance**: Priority queues are fundamental data structures that need to be fast. C++ provides:
- **Direct memory management**: No garbage collection overhead
- **Compiled code**: Runs at machine code speed
- **Efficient algorithms**: Heap operations (O(log n)) are optimized
- **Low-level control**: Perfect for implementing data structures from scratch

**Educational Value**: This project demonstrates:
- Data structure implementation (Max-Heap)
- Object-oriented programming in C++
- File I/O and JSON parsing
- Command-line interface design

### Why Python for the Frontend?

**Rapid Development**: Python excels at:
- **Streamlit**: Build web UIs in minutes, not hours
- **Rich ecosystem**: Libraries for visualization (Plotly), data handling
- **Easy integration**: Simple subprocess calls to execute C++ binary
- **Prototyping speed**: Quick iterations for UI/UX

**Separation of Concerns**: 
- C++ handles the **core logic** (data structure, algorithms)
- Python handles the **presentation layer** (UI, user interaction)

**Best of Both Worlds**: 
- C++ = Performance where it matters (data structure operations)
- Python = Productivity where it matters (UI development)

---

## How C++ and Python Communicate

### Communication Method: **Subprocess Execution (Command-Line Interface)**

The project uses a **subprocess-based architecture** where Python executes the C++ executable as a separate process, passing commands via command-line arguments and receiving responses via JSON through stdout.

**Why This Approach?**
- ✅ **Simple**: No complex bindings or shared libraries needed
- ✅ **Language-agnostic**: C++ executable can be called from any language
- ✅ **Isolated**: Each call is independent, reducing state management issues
- ✅ **Debuggable**: Easy to test C++ backend independently
- ✅ **Portable**: Works across different operating systems

**Trade-offs:**
- ⚠️ **Process overhead**: Each call spawns a new process (acceptable for this use case)
- ⚠️ **No persistent connection**: State is maintained via JSON file
- ⚠️ **Serialization overhead**: Data converted to/from JSON

### Communication Protocol

**Request Format:**
```bash
backend.exe <data_file> <command> [arguments...]
```

**Response Format:**
```json
{
  "status": "success",
  "message": "...",
  "patient": {...}  // or other data
}
```

---

## Data Flow Examples

### Example 1: Adding a Patient

#### Step-by-Step Flow

**1. User fills form in Python UI:**
```python
# frontend/components/patient_form.py
name = "John Doe"
age = 45
severity = 4  # High urgency
```

**2. Python calls backend interface:**
```python
# frontend/utils/backend_interface.py
def add_patient(name, age, severity):
    return run_backend_command("add", [name, age, severity])

def run_backend_command(command, args=[]):
    # Build command: backend.exe data/queue_data.json add "John Doe" 45 4
    cmd = [BACKEND_PATH, DATA_FILE, command] + [str(arg) for arg in args]
    
    # Execute C++ process and capture output
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    
    # Parse JSON response
    return json.loads(result.stdout)
```

**3. C++ backend receives command:**
```cpp
// backend/main.cpp
int main(int argc, char* argv[]) {
    // argv[0] = "backend.exe"
    // argv[1] = "data/queue_data.json"
    // argv[2] = "add"
    // argv[3] = "John Doe"
    // argv[4] = "45"
    // argv[5] = "4"
    
    std::string dataFile = argv[1];  // "data/queue_data.json"
    std::string command = argv[2];   // "add"
    
    // Load existing queue from file
    PriorityQueue pq;
    pq.loadFromFile(dataFile);
    
    if (command == "add") {
        std::string name = argv[3];
        int age = std::stoi(argv[4]);
        int severity = std::stoi(argv[5]);
        
        // Create patient (auto-generates unique ID)
        Patient p(name, age, severity);
        
        // Add to priority queue
        pq.push(p);
        
        // Save to file
        pq.saveToFile(dataFile);
        
        // Return JSON response via stdout
        std::cout << "{\"status\": \"success\", \"message\": \"Patient added\", "
                  << "\"patient\": " << JsonUtils::patientToJson(p) << "}" 
                  << std::endl;
    }
}
```

**4. C++ creates patient with unique ID:**
```cpp
// backend/patient.cpp
Patient::Patient(std::string n, int a, int s)
    : name(n), age(a), severity(s)
{
    id = generateId();  // Generates unique 8-digit numeric ID
    arrivalTime = time(nullptr);  // Current timestamp
}

// ID generation uses high-resolution clock + random device
std::string generateId() {
    auto now = std::chrono::high_resolution_clock::now();
    auto seed = std::chrono::duration_cast<std::chrono::nanoseconds>(
        now.time_since_epoch()).count();
    std::random_device rd;
    seed ^= rd();
    std::mt19937 gen(static_cast<unsigned int>(seed));
    std::uniform_int_distribution<> dis(0, 9);
    
    std::string s;
    for (int i = 0; i < 8; ++i) {
        s += std::to_string(dis(gen));
    }
    return s;  // Returns something like "84739261"
}
```

**5. C++ adds to priority queue (Max-Heap):**
```cpp
// backend/priority_queue.cpp
void PriorityQueue::push(const Patient& patient) {
    heap.push_back(patient);           // Add to end of vector
    heapifyUp(heap.size() - 1);        // Bubble up to maintain heap property
}

void PriorityQueue::heapifyUp(int index) {
    if (index == 0) return;
    int parentIndex = (index - 1) / 2;
    
    // If parent has lower priority, swap
    if (heap[parentIndex] < heap[index]) {
        std::swap(heap[parentIndex], heap[index]);
        heapifyUp(parentIndex);  // Recursively check parent
    }
}
```

**6. Python receives JSON response:**
```json
{
  "status": "success",
  "message": "Patient added",
  "patient": {
    "name": "John Doe",
    "age": 45,
    "id": "84739261",
    "severity": 4,
    "arrivalTime": 1704123456
  }
}
```

**7. Python updates UI:**
```python
# frontend/components/patient_form.py
response = add_patient(name, age, severity)
if "error" in response:
    st.error(f"Error: {response['error']}")
else:
    st.success(f"Patient {name} added to queue!")
    st.rerun()  # Refresh UI to show new patient
```

### Example 2: Viewing the Queue

**1. Python requests queue list:**
```python
# frontend/utils/backend_interface.py
def get_queue():
    return run_backend_command("list")  # No arguments needed
```

**2. C++ processes list command:**
```cpp
// backend/main.cpp
else if (command == "list") {
    // Create temporary copy to avoid modifying original
    PriorityQueue tempPq = pq;
    std::vector<Patient> sorted;
    
    // Pop all patients to get them in priority order
    while (!tempPq.isEmpty()) {
        sorted.push_back(tempPq.pop());
    }
    
    // Output as JSON array
    std::cout << "[";
    for (size_t i = 0; i < sorted.size(); ++i) {
        std::cout << JsonUtils::patientToJson(sorted[i]);
        if (i < sorted.size() - 1) std::cout << ", ";
    }
    std::cout << "]" << std::endl;
}
```

**3. Python displays queue:**
```python
# frontend/components/queue_display.py
queue_data = get_queue()  # Returns list of patient dictionaries

for patient in queue_data:
    severity = patient.get("severity", 1)
    # Display patient card with color-coded border
    st.markdown(f"""
    <div style="border-left: 5px solid {get_color(severity)};">
        <h4>{patient.get('name')} (ID: {patient.get('id')})</h4>
        <p>Age: {patient.get('age')} | Severity: {severity}</p>
    </div>
    """, unsafe_allow_html=True)
```

### Example 3: Serving Next Patient

**1. User clicks "Serve Next" button:**
```python
# frontend/components/queue_display.py
if st.button("Serve Next Patient"):
    response = serve_patient()
```

**2. C++ pops highest priority patient:**
```cpp
// backend/main.cpp
else if (command == "serve") {
    if (pq.isEmpty()) {
        std::cout << "{\"error\": \"Queue is empty\"}" << std::endl;
        return 0;
    }
    
    Patient p = pq.pop();  // Remove highest priority patient
    pq.saveToFile(dataFile);
    
    std::cout << "{\"status\": \"success\", \"message\": \"Patient served\", "
              << "\"patient\": " << JsonUtils::patientToJson(p) << "}" 
              << std::endl;
}
```

**3. Priority queue maintains heap property:**
```cpp
// backend/priority_queue.cpp
Patient PriorityQueue::pop() {
    Patient root = heap[0];        // Get highest priority (root)
    heap[0] = heap.back();         // Move last element to root
    heap.pop_back();               // Remove last element
    
    if (!isEmpty()) {
        heapifyDown(0);            // Bubble down to maintain heap
    }
    
    return root;
}

void PriorityQueue::heapifyDown(int index) {
    int leftChild = 2 * index + 1;
    int rightChild = 2 * index + 2;
    int largest = index;
    
    // Find child with higher priority
    if (leftChild < heap.size() && heap[largest] < heap[leftChild]) {
        largest = leftChild;
    }
    if (rightChild < heap.size() && heap[largest] < heap[rightChild]) {
        largest = rightChild;
    }
    
    // If child has higher priority, swap and recurse
    if (largest != index) {
        std::swap(heap[index], heap[largest]);
        heapifyDown(largest);
    }
}
```

---

## Project File Structure

### Directory Layout

```
Antigravity_DSA_project/
│
├── backend/                    # C++ Backend Implementation
│   ├── main.cpp               # Entry point, CLI interface
│   ├── patient.h              # Patient class declaration
│   ├── patient.cpp             # Patient class implementation
│   ├── priority_queue.h        # PriorityQueue class declaration
│   ├── priority_queue.cpp      # PriorityQueue (Max-Heap) implementation
│   ├── json_utils.h            # JSON serialization/deserialization
│   └── backend.exe             # Compiled executable (generated)
│
├── frontend/                   # Python Frontend Implementation
│   ├── app.py                 # Main Streamlit application
│   ├── components/            # UI component modules
│   │   ├── patient_form.py    # Patient input form
│   │   ├── queue_display.py   # Queue visualization
│   │   └── statistics.py      # Statistics dashboard
│   └── utils/                 # Utility modules
│       └── backend_interface.py # C++ backend communication layer
│
├── data/                       # Data persistence
│   └── queue_data.json        # Patient queue storage (JSON)
│
├── README.md                   # Quick start guide
├── GUIDE.md                    # User guide
└── PROJECT_OVERVIEW.md         # This file (detailed documentation)
```

### File Responsibilities

#### Backend Files

**`backend/main.cpp`**
- **Purpose**: Command-line interface entry point
- **Responsibilities**:
  - Parse command-line arguments
  - Route commands (add, serve, list, stats)
  - Load/save queue from/to JSON file
  - Output JSON responses to stdout
- **Why separate**: Separates CLI logic from data structure implementation

**`backend/patient.h` & `backend/patient.cpp`**
- **Purpose**: Patient data model
- **Responsibilities**:
  - Store patient information (name, age, id, severity, arrivalTime)
  - Generate unique numeric IDs
  - Implement comparison operator for priority queue
  - JSON serialization methods
- **Why separate**: Encapsulates patient data and behavior, reusable

**`backend/priority_queue.h` & `backend/priority_queue.cpp`**
- **Purpose**: Max-Heap Priority Queue implementation
- **Responsibilities**:
  - Maintain heap property (parent > children)
  - Push/pop operations (O(log n))
  - Heapify up/down operations
  - File persistence (load/save)
- **Why separate**: Core data structure, independent and testable

**`backend/json_utils.h`**
- **Purpose**: JSON serialization utilities
- **Responsibilities**:
  - Convert Patient objects to JSON strings
  - Parse JSON strings to Patient objects
  - Escape special characters
- **Why separate**: Reusable JSON handling, keeps other files clean

#### Frontend Files

**`frontend/app.py`**
- **Purpose**: Main Streamlit application
- **Responsibilities**:
  - Configure page layout
  - Import and render UI components
  - Define overall page structure
- **Why separate**: Entry point, orchestrates UI components

**`frontend/components/patient_form.py`**
- **Purpose**: Patient input form component
- **Responsibilities**:
  - Render form fields (name, age, severity)
  - Validate input
  - Call backend to add patients
  - Show success/error messages
- **Why separate**: Modular UI component, can be reused or modified independently

**`frontend/components/queue_display.py`**
- **Purpose**: Queue visualization component
- **Responsibilities**:
  - Fetch queue from backend
  - Display patients in priority order
  - Color-code by severity
  - Handle "Serve Next" button
- **Why separate**: Focused UI component, single responsibility

**`frontend/components/statistics.py`**
- **Purpose**: Statistics dashboard component
- **Responsibilities**:
  - Fetch statistics from backend
  - Display metrics (total, critical count)
  - Render charts (Plotly)
- **Why separate**: Independent visualization component

**`frontend/utils/backend_interface.py`**
- **Purpose**: Communication layer between Python and C++
- **Responsibilities**:
  - Execute C++ executable via subprocess
  - Build command-line arguments
  - Parse JSON responses
  - Provide Python-friendly functions (add_patient, get_queue, etc.)
- **Why separate**: **Critical file** - isolates C++ communication logic, makes it easy to change communication method later

#### Data Files

**`data/queue_data.json`**
- **Purpose**: Persistent storage for patient queue
- **Format**: JSON array of patient objects
- **Why JSON**: Human-readable, language-agnostic, easy to debug

---

## Step-by-Step Workflow

### Complete User Journey: Adding and Serving a Patient

#### Scenario: Emergency room receives a critical patient

**Step 1: Application Startup**
```
1. User runs: streamlit run frontend/app.py
2. Streamlit starts web server on http://localhost:8501
3. app.py loads and renders UI components
4. Components call backend_interface.py functions
5. Backend interface checks if backend.exe exists
```

**Step 2: User Adds Critical Patient**
```
1. User opens browser to http://localhost:8501
2. Sees patient form in sidebar (patient_form.py)
3. Enters:
   - Name: "Alice Smith"
   - Age: 35
   - Severity: 5 (Critical)
4. Clicks "Add Patient" button
```

**Step 3: Python Frontend Processing**
```
1. patient_form.py validates input (name not empty)
2. Calls: add_patient("Alice Smith", 35, 5)
3. backend_interface.py builds command:
   ["backend.exe", "data/queue_data.json", "add", "Alice Smith", "35", "5"]
4. Executes subprocess.run() with command
5. Waits for C++ process to complete
```

**Step 4: C++ Backend Processing**
```
1. main.cpp receives arguments:
   - argv[1] = "data/queue_data.json"
   - argv[2] = "add"
   - argv[3] = "Alice Smith"
   - argv[4] = "35"
   - argv[5] = "5"

2. Loads existing queue:
   - Opens queue_data.json
   - Parses JSON using json_utils.h
   - Creates Patient objects
   - Rebuilds heap structure

3. Creates new patient:
   - Patient p("Alice Smith", 35, 5)
   - generateId() creates unique 8-digit ID (e.g., "28473916")
   - Sets arrivalTime to current timestamp

4. Adds to priority queue:
   - pq.push(p)
   - Adds to end of heap vector
   - heapifyUp() ensures highest severity is at root

5. Saves to file:
   - Converts all patients to JSON
   - Writes to queue_data.json

6. Returns response:
   - Outputs JSON to stdout
   - {"status": "success", "patient": {...}}
```

**Step 5: Python Receives Response**
```
1. subprocess.run() captures stdout
2. backend_interface.py parses JSON
3. Returns Python dictionary to patient_form.py
4. patient_form.py shows success message
5. Calls st.rerun() to refresh UI
```

**Step 6: UI Updates**
```
1. queue_display.py calls get_queue()
2. Backend returns sorted list (highest priority first)
3. Displays patients with color-coded borders:
   - Severity 5 = Red border
   - Severity 4 = Orange border
   - etc.
4. statistics.py updates metrics
```

**Step 7: User Serves Patient**
```
1. User clicks "Serve Next Patient" button
2. queue_display.py calls serve_patient()
3. Backend executes: backend.exe data/queue_data.json serve
4. C++ pops highest priority patient (Alice Smith)
5. Maintains heap property after removal
6. Saves updated queue to file
7. Returns served patient info
8. UI shows success message and refreshes
```

---

## Key Design Decisions

### 1. Why Subprocess Instead of Direct Integration?

**Decision**: Use subprocess to execute C++ executable rather than Python bindings (like pybind11) or shared libraries.

**Reasoning**:
- ✅ **Simplicity**: No complex build configuration
- ✅ **Independence**: C++ can be tested independently via command line
- ✅ **Language-agnostic**: Backend can be called from any language
- ✅ **Isolation**: Each call is stateless, reducing bugs

**Trade-off**: Process creation overhead (acceptable for this use case where operations are infrequent)

### 2. Why JSON for Communication?

**Decision**: Use JSON for data serialization between C++ and Python.

**Reasoning**:
- ✅ **Human-readable**: Easy to debug by inspecting stdout
- ✅ **Standard format**: Both languages have JSON support
- ✅ **Flexible**: Easy to add new fields without breaking compatibility
- ✅ **File storage**: Same format for persistence

**Trade-off**: Parsing overhead (minimal for small datasets)

### 3. Why Max-Heap for Priority Queue?

**Decision**: Implement Max-Heap where root has highest priority.

**Reasoning**:
- ✅ **Efficient**: O(log n) insert/remove, O(1) peek
- ✅ **Educational**: Demonstrates heap data structure
- ✅ **Standard**: Classic priority queue implementation

**How Priority Works**:
- Primary: Severity (higher = more urgent)
- Secondary: Arrival time (earlier = higher priority if same severity)

### 4. Why Separate Components in Frontend?

**Decision**: Split UI into separate component files.

**Reasoning**:
- ✅ **Modularity**: Each component has single responsibility
- ✅ **Maintainability**: Easy to modify one part without affecting others
- ✅ **Reusability**: Components can be reused in other pages
- ✅ **Testability**: Can test components independently

### 5. Why File-Based Persistence?

**Decision**: Store queue in JSON file rather than database.

**Reasoning**:
- ✅ **Simplicity**: No database setup required
- ✅ **Portability**: File can be moved/copied easily
- ✅ **Human-readable**: Can inspect/edit manually if needed
- ✅ **Sufficient**: For single-user or small-scale use

**Trade-off**: Not suitable for concurrent access (acceptable for this project)

### 6. Why Generate IDs in C++?

**Decision**: Generate unique patient IDs in C++ backend.

**Reasoning**:
- ✅ **Centralized**: Single source of truth for ID generation
- ✅ **Consistent**: Same algorithm regardless of frontend
- ✅ **Secure**: Uses high-resolution clock + random device
- ✅ **Backend responsibility**: Data integrity handled by backend

---

## Summary

This project demonstrates a **hybrid architecture** where:

- **C++** handles the **core data structure** (priority queue) with high performance
- **Python** handles the **user interface** with rapid development
- **Subprocess execution** provides simple, language-agnostic communication
- **JSON** enables easy data exchange and persistence
- **Modular design** makes the codebase maintainable and extensible

The architecture is designed to be:
- **Educational**: Shows real-world data structure implementation
- **Practical**: Solves a real problem (hospital queue management)
- **Scalable**: Can be extended with features like authentication, multi-user support, etc.
- **Maintainable**: Clear separation of concerns makes it easy to understand and modify

---

## Further Reading

- **Max-Heap Data Structure**: [Heap (data structure) - Wikipedia](https://en.wikipedia.org/wiki/Heap_(data_structure))
- **Streamlit Documentation**: [streamlit.io](https://streamlit.io)
- **C++ Subprocess**: Python's `subprocess` module documentation
- **JSON Format**: [json.org](https://www.json.org)

---

*This documentation was generated to help understand the internal workings of the Hospital Emergency Queue System project.*

