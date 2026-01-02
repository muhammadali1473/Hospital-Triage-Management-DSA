# Quick Test Guide - Prove C++ and Python Are Connected

## Simple Test (5 minutes)

### Step 1: Compile the Test C++ Program

```bash
g++ -o test_backend.exe test_backend.cpp
```

### Step 2: Run the Python Test

```bash
python test_frontend.py
```

**You should see:**
- Python calling C++
- C++ receiving arguments
- C++ sending JSON back
- Python parsing JSON
- ✅ SUCCESS message

---

## Test Your Actual Project

### Step 1: Make sure backend is compiled

```bash
cd backend
g++ -o backend.exe main.cpp patient.cpp priority_queue.cpp
cd ..
```

### Step 2: Run the project test

```bash
python test_your_project.py
```

**This will:**
1. Check if backend exists
2. Test "list" command
3. Test "add" command  
4. Test "stats" command
5. Show you PROOF that Python and C++ are connected!

---

## What You'll Learn

After running these tests, you'll see:

1. **Python can execute C++ programs** using `subprocess.run()`
2. **C++ receives arguments** via `argv[]` array
3. **C++ sends data back** by printing JSON to `stdout`
4. **Python receives data** by reading `stdout`
5. **JSON is the common language** both understand

---

## Manual Test (Optional)

You can also test manually in terminal:

```bash
# Test C++ directly
backend/backend.exe data/queue_data.json list

# Test adding a patient
backend/backend.exe data/queue_data.json add "John" 25 3

# Test getting stats
backend/backend.exe data/queue_data.json stats
```

This proves C++ works independently. Then Python just calls these same commands programmatically!

---

## Troubleshooting

**Error: "backend.exe not found"**
- Make sure you compiled the backend
- Check the path in the test script

**Error: "JSON decode error"**
- C++ might be printing extra text before JSON
- Check that C++ only prints JSON to stdout

**Error: "Permission denied"**
- On Windows: Make sure `.exe` extension is correct
- On Linux/Mac: Make sure file has execute permission

---

*Run these tests to see PROOF that your languages are connected!*

