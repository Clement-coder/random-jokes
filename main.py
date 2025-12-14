import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"

while True:
    user = input("Press Enter for a joke or 'q' to quit: ").strip()

    if user.lower() == 'q':
        print("Goodbye 😂")
        break

    try:
        response = requests.get(API_URL, timeout=5)
        data = response.json()

        print("\n" + data["setup"])
        input("...")
        print(data["punchline"] + "\n")

    except Exception as e:
        print("Failed to fetch joke.\n")
