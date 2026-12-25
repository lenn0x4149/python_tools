import requests
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()

filtered = []

try:
    with open(args.filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for url in lines:
        split = url.strip()
        if split.startswith("http"):
            filtered.append(split)
    
    for url in filtered:
        try:
            r = requests.get(url, timeout=5)
            status = r.status_code
            print(f"The URL: {url} has status-code: {status}.")
    
        except requests.exceptions.RequestException:
            print(f"{url} not reachable.")

except FileNotFoundError:
    print("File not found.")