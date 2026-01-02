# Step-by-Step Guide to Running the Project

Since you were having trouble with the commands, I have created a simple **one-click script** for you.

## Method 1: The Easy Way (Recommended)

1.  Navigate to the project folder: `C:\Users\Roshan\OneDrive\Attachments\Documents\Desktop\3_semester\Antigravity_DSA_project`
2.  Double-click the file named **`run_project.bat`**.
3.  A black terminal window will open. It will automatically:
    *   Create a Python environment.
    *   Install the required libraries (`streamlit`, `plotly`).
    *   Launch the application in your browser.

## Method 2: Manual Setup

If you prefer to run commands manually, follow these exact steps in your terminal (PowerShell or Command Prompt):

### 1. Compile the Backend (If not already done)
```powershell
cd backend
g++ -o backend.exe main.cpp patient.cpp priority_queue.cpp
cd ..
```

### 2. Setup Python Frontend
We will use the full path to your Python executable to avoid errors.

**Step A: Create Environment**
```powershell
cd frontend
& "C:\Users\Roshan\AppData\Local\Programs\Python\Python312\python.exe" -m venv venv
```

**Step B: Install Libraries**
```powershell
.\venv\Scripts\pip install streamlit plotly
```

**Step C: Run the App**
```powershell
.\venv\Scripts\streamlit run app.py
```

**Alternative Method (If streamlit command not found):**
```powershell
.\venv\Scripts\python -m streamlit run app.py
```

## Troubleshooting
- **"Backend not found"**: Make sure `backend.exe` exists in the `backend` folder.
- **"Port already in use"**: If the app fails to start, try closing other terminal windows running Streamlit.
