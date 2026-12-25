import requests
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("start_url")
parser.add_argument("wordlist")
args = parser.parse_args()

start_url = args.start_url.rstrip("/") 
wordlist = args.wordlist
filtered = []

try:
    with open(wordlist, "r", encoding="utf-8") as r:
        wordlist = r.readlines()
    for line in wordlist:
        word = line.strip()
        if word:
            filtered.append(word)
    for word in filtered:
        try:
            url = f"{start_url}/{word}"
            r = requests.get(url, timeout=5)
            status = r.status_code
            if status != 404:
                print(f"URL: {url} has status-code: {status}")
        except requests.exceptions.RequestException:
            print(f"URL: {url} not reachable.")

except FileNotFoundError:
    print("File not found.")
    