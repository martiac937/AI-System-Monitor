import psutil
import pandas as pd
from datetime import datetime
from pathlib import Path

timestamp = datetime.now()

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent

data = {
    "timestamp": [timestamp],
    "cpu": [cpu],
    "memory": [memory],
    "disk": [disk]
}

df = pd.DataFrame(data)

file_path = Path("data/metrics.csv")

if file_path.exists():
    df.to_csv(file_path, mode="a", header=False, index=False)
else:
    df.to_csv(file_path, index=False)

print("Metrics saved successfully!")