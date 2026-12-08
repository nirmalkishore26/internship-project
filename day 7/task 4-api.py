
import requests


url = "https://api.github.com/users/octocat"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    data = response.json()

    print("Username:", data["login"])
    print("Name:", data["name"])
    print("Public repositories:", data["public_repos"])
    print("Followers:", data["followers"])

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
