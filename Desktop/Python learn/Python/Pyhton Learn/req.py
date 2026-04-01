import requests

url = "https://official-joke-api.appspot.com/random_joke"

while True:
    user_input = input("Press Enter to get a joke (or type 'q' to quit): ")

    if user_input.lower() == 'q':
        print("Goodbye!")
        break

    # Make sure this line is INSIDE the loop
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("\nJoke:", data["setup"])
        print("Punchline:", data["punchline"], "\n")
    else:
        print("Failed to fetch joke. Try again.\n")

