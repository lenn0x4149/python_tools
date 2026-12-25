import argparse
import requests

parser = argparse.ArgumentParser()
parser.add_argument("username")
args = parser.parse_args()

try:
    r = requests.get(f"https://api.github.com/users/{args.username}", timeout=5)
    status = r.status_code
    if status == 200:
        data = r.json()
        print(f"Name: {data['name']}")
        print(f"Followers: {data['followers']}")
        print(f"Public repos: {data['public_repos']}")
        d = requests.get(f"https://api.github.com/users/{args.username}/repos", timeout=5)
        d_data = d.json()
        for repo in d_data:
            print(f"{repo['name']}: {repo['stargazers_count']} stars")

    elif status == 404:
        print("Username not found.")
    else:
         print(f"Error, status-code: {status}")
    

except requests.exceptions.RequestException:
    print("Could not connect.")
