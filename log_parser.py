import json
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()

def log_parser():
    logs = []
    try:
        with open (args.filename, "r", encoding="utf-8") as f:
            logs = f.readlines()
    except FileNotFoundError:
        print("File not found.")

    logs_filtered = []
    for line in logs:
        if "FAILED" in line:
            logs_filtered.append(line)
    
    logs_ips = []
    for log in logs_filtered:
        logs_parts = log.split()
        logs_ips.append(logs_parts[4])

    counts = {}
    for ip in logs_ips:
        if ip in counts:
            counts[ip] +=1
        else:
            counts[ip] = 1
    
    return counts

result = log_parser()

if result:
    for ip, count in result.items():
        print(f"{ip}: {count} failed logins")
    with open("Failed_IPs.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)