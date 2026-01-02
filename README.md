# Hospital Emergency Queue System

A complete hospital emergency queue management system with a C++ backend (implementing a Max-Heap Priority Queue) and a Python Streamlit frontend.

## Features
- **Priority Queue**: Patients are prioritized by severity (1-5) and arrival time.
- **Real-time Dashboard**: Modern UI built with Streamlit.
- **Persistence**: Data is saved to `data/queue_data.json`.
- **Statistics**: View real-time queue stats.

## Project Structure
```
project/
├── backend/          # C++ Backend
│   ├── main.cpp
│   ├── patient.h/cpp
│   ├── priority_queue.h/cpp
│   ├── json_utils.h
│   └── backend.exe   # Compiled binary
├── frontend/         # Python Frontend
│   ├── app.py
│   ├── components/
│   └── utils/
├── data/             # Data storage
│   └── queue_data.json
└── README.md
```

## Setup & Running

### Prerequisites
- C++ Compiler (g++)
- Python 3.8+
- Streamlit (`pip install streamlit plotly`)

### 1. Compile Backend
The backend executable must be compiled first.
```bash
cd backend
g++ -o backend.exe main.cpp patient.cpp priority_queue.cpp
```

### 2. Run Frontend
Run the Streamlit app from the `frontend` directory.
```bash
cd frontend
streamlit run app.py
```

## Usage
1. Open the Streamlit URL (usually `http://localhost:8501`).
2. Add patients using the form on the left.
3. View the priority queue in the center.
4. Click "Serve Next Patient" to remove the highest priority patient.
