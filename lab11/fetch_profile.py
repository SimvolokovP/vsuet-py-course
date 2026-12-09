import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    if not login.strip():
        raise ValueError("Login cannot be empty")

    url = "https://api.github.com/users/" + quote(login.strip(), safe="")

    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-course-lab11"
    })

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Invalid user profile")

    return data


def print_profile(data):
    print(f"Login: {data.get('login')}")
    print(f"ID: {data.get('id')}")
    print(f"Name: {data.get('name')}")


def main():
    print("1. GitHub profile")
    print("2. Local profile")

    choice = input("Select source: ")

    try:
        if choice == "1":
            login = input("Enter GitHub login: ")
            data = fetch_profile(login)

        elif choice == "2":
            path = Path(__file__).with_name("profile_sample.json")

            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)

        else:
            print("Invalid choice")
            return

        print_profile(data)

        output = Path(__file__).with_name("profile.json")

        with open(output, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print("Profile saved successfully")

    except HTTPError as error:
        print(f"Server returned HTTP {error.code}")

    except (URLError, TimeoutError, socket.timeout):
        print("Network error")

    except (ValueError, UnicodeError) as error:
        print(f"Data error: {error}")

    except OSError as error:
        print(f"File access error: {error}")


if __name__ == "__main__":
    main()
