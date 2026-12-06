import time
from pathlib import Path


LOG_PATH = Path(" ") # Replace with the desired log file 


def get_lines():
    try:
        with LOG_PATH("r", encoding="utf-8") as file:
            lines = file.readlines()
            return lines
    except FileNotFoundError:
        print(f"Log file not found at {LOG_PATH}. Please check the path.")
        return []

def display_results(lines, limit=25):
    if not lines:
        print("No log entries found.")
        return

    print(f"Displaying the last {limit} log entries:\n")
    for line in lines[-limit:]:
        print(line.strip())

def tail_logs():
    print(f"Monitoring log file: {LOG_PATH}")