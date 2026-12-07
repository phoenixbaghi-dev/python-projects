# import requests

# response = requests.get("https://api.github.com")

# print(response.status_code)
# print(response.json())
# data = response.json()
# print(data["current_user_url"])
# print(data["repository_url"])


# import requests
# response = requests.get("https://api.github.com/users/octocat")
# data = response.json()
# print(data["login"])
# print(data["name"])
# print(data["public_repos"])
# print(data["followers"])


# import requests

# url = "https://api.github.com/search/users"

# params = {
#     "q": "torvalds",
#     "per_page": 5
# }
# try:
#     response = requests.get(url, params=params, timeout=5)
#     response.raise_for_status()
#     data = response.json()

#     print(data["total_count"])
#     print("Request successful!")
#     print(data["items"][0])
#     print(data["items"][0]["login"])
#     for user in data["items"]:
#         print(user["login"])
# except requests.exceptions.RequestException as e:
#     print("API Error", e)


import requests
username = input("Enter GitHub username: ")
url = f"https://api.github.com/users/{username}"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    print("\n--- GitHub User Info ---")
    print(f"Username: {data['login']}")
    print(f"Name: {data['name']}")
    print(f"Public Repositories: {data['public_repos']}")
    print(f"Followers: {data['followers']}")
    print(f"Profile: {data['html_url']}\n")
except requests.exceptions.RequestException as e:
    if response.status_code == 404:
        print("user not found")
    else:
        print("API Error", e)
except requests.exceptions.RequestException as e:
    print("Connection Error:", e)
