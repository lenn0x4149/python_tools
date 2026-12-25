import argparse

parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("minlength", type=int)
args = parser.parse_args()



def wordlist_cleaner():
    wordlist = []
    try:
        with open (args.filename, "r", encoding="utf-8") as f:
            wordlist = f.readlines()
    except FileNotFoundError:
        print("File not found.")

    filtered = []

    for line in wordlist:
        word = line.strip()
        if len(word) >= args.minlength and word not in filtered:
            filtered.append(word)

    if filtered:
        with open ("wordlist_filtered.txt", "w", encoding="utf-8") as h:
            for word in filtered:
                h.write(word + "\n")
        read = len(wordlist)
        kept = len(filtered)
        removed = read - kept
        print(f"{read} Words read, {kept} words kept, {removed} words removed.")
wordlist_cleaner()