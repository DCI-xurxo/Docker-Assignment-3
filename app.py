# app.py
import time
from datetime import datetime
import os

DATA_DIR = "/data"
FILE_PATH = os.path.join(DATA_DIR, "log.txt")

# Ensure /data exists
os.makedirs(DATA_DIR, exist_ok=True)

print("Writer started. Appending timestamps to:", FILE_PATH)

try:
    while True:
        ts = datetime.utcnow().isoformat() + "Z"
        with open(FILE_PATH, "a") as f:
            f.write(f"{ts}\n")
        print("Appended:", ts)
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopped by signal")