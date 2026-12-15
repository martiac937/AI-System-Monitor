import psutil
import pandas as pd
import time
from datetime import datetime
from pathlib import Path

file_path = Path("data/metrics.csv")

while True:
    timestamp = datetime.now()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    network = psutil.net_io_counters()

    bytes_sent = network.bytes_sent
    bytes_received = network.bytes_recv

    data = {
        "timestamp": [timestamp],
        "cpu": [cpu],
        "memory": [memory],
        "disk": [disk],
        "bytes_sent": [bytes_sent],
        "bytes_received": [bytes_received]
    }

    df = pd.DataFrame(data)

    if file_path.exists():
        df.to_csv(file_path, mode="a", header=False, index=False)
    else:
        df.to_csv(file_path, index=False)
    print(
        f"[{timestamp}] "
        f"CPU: {cpu}% | "
        f"Memory: {memory}% | "
        f"Disk: {disk}% | "
        f"Sent: {bytes_sent} | "
        f"Received: {bytes_received}"
    )

    time.sleep(60)