"""
Test script to prove Python and C++ are connected in your project.
Run this to see the connection in action!
"""
import subprocess
import json
import os

# Paths to your actual project files
BACKEND_PATH = os.path.join("backend", "backend.exe")
DATA_FILE = os.path.join("data", "queue_data.json")

def test_connection():
    """Test if Python can call your C++ backend"""
    
    print("=" * 60)
    print("TESTING YOUR PROJECT'S C++ AND PYTHON CONNECTION")
    print("=" * 60)
    
    # Test 1: Check if backend exists
    if not os.path.exists(BACKEND_PATH):
        print(f"\n❌ ERROR: Backend not found at {BACKEND_PATH}")
        print("   Please compile the backend first:")
        print("   cd backend")
        print("   g++ -o backend.exe main.cpp patient.cpp priority_queue.cpp")
        return False
    
    print(f"\n✅ Backend found: {BACKEND_PATH}")
    
    # Test 2: Try to list queue (should work even if empty)
    print("\n" + "-" * 60)
    print("TEST 1: Calling C++ 'list' command")
    print("-" * 60)
    
    try:
        cmd = [BACKEND_PATH, DATA_FILE, "list"]
        print(f"Python executing: {' '.join(cmd)}")
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        print("\nC++ Response:")
        print(result.stdout)
        
        # Try to parse JSON
        data = json.loads(result.stdout)
        print(f"\n✅ SUCCESS! Python received and parsed JSON from C++!")
        print(f"   Queue contains {len(data)} patients")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ C++ program failed: {e.stderr}")
        return False
    except json.JSONDecodeError as e:
        print(f"\n❌ Failed to parse JSON: {e}")
        print(f"   Raw output: {result.stdout}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False
    
    # Test 3: Try to add a patient
    print("\n" + "-" * 60)
    print("TEST 2: Calling C++ 'add' command")
    print("-" * 60)
    
    try:
        cmd = [BACKEND_PATH, DATA_FILE, "add", "Test Patient", "25", "3"]
        print(f"Python executing: {' '.join(cmd)}")
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        print("\nC++ Response:")
        print(result.stdout)
        
        # Parse JSON
        data = json.loads(result.stdout)
        print(f"\n✅ SUCCESS! Patient added via Python->C++ connection!")
        print(f"   Patient ID: {data.get('patient', {}).get('id', 'N/A')}")
        
    except Exception as e:
        print(f"\n❌ Error adding patient: {e}")
        return False
    
    # Test 4: Get stats
    print("\n" + "-" * 60)
    print("TEST 3: Calling C++ 'stats' command")
    print("-" * 60)
    
    try:
        cmd = [BACKEND_PATH, DATA_FILE, "stats"]
        print(f"Python executing: {' '.join(cmd)}")
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        print("\nC++ Response:")
        print(result.stdout)
        
        data = json.loads(result.stdout)
        print(f"\n✅ SUCCESS! Got statistics from C++!")
        print(f"   Total patients: {data.get('total_patients', 0)}")
        print(f"   Critical patients: {data.get('critical_patients', 0)}")
        
    except Exception as e:
        print(f"\n❌ Error getting stats: {e}")
        return False
    
    # Final summary
    print("\n" + "=" * 60)
    print("✅ ALL TESTS PASSED!")
    print("=" * 60)
    print("\nPROOF: Python and C++ are successfully connected!")
    print("The connection method is: subprocess execution")
    print("\nHow it works:")
    print("  1. Python calls: subprocess.run(['backend.exe', ...])")
    print("  2. C++ receives arguments via argv[]")
    print("  3. C++ prints JSON to stdout")
    print("  4. Python captures stdout and parses JSON")
    print("  5. Python uses the data!")
    print("\n" + "=" * 60)
    
    return True

if __name__ == "__main__":
    success = test_connection()
    if not success:
        print("\n❌ Some tests failed. Check the errors above.")
        exit(1)

