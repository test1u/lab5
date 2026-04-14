import requests, time, subprocess, sys

proc = subprocess.Popen(["./server"])
time.sleep(2) 

try:
    r = requests.get("http://localhost:3030/time")
    data = r.json()
    assert "time" in data
    assert data["time"] != 0
    print("Test /time passed successfully!")
except Exception as e:
    print(f"Test failed: {e}")
    proc.terminate()
    sys.exit(1)

proc.terminate()
