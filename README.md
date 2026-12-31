# Python Tools

Small command line tools I built while learning Python for security.

- `status_checker.py` / Checks the HTTP status of a list of URLs
- `directory_checker.py` / Finds existing paths on a web server using a wordlist
- `wordlist_cleaner.py` / Removes duplicates and words below a minimum length
- `log_parser.py` / Counts failed logins per IP address and saves them as JSON
- `github_profile.py` / Shows the profile and repositories of a GitHub user

# Setup

Requires Python 3 and the `requests` library:

```
pip install -r requirements.txt
```

# Usage

```
python status_checker.py urls.txt
python directory_checker.py http://127.0.0.1:8000 wordlist.txt
python wordlist_cleaner.py words.txt 4
python log_parser.py example.log
python github_profile.py torvalds
```

You need to provide your own URL lists and wordlists, one entry per line.
`example.log` shows the log format the parser expects.

# Disclaimer

Only scan systems you own or have permission to test.