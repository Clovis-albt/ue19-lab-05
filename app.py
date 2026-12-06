import requests

def get_joke():
    url = "https://v2.jokeapi.dev/joke/Any?lang=fr"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("type") == "single":
            print(data.get("joke"))
        elif data.get("type") == "twopart":
            print(data.get("setup"))
            print(data.get("delivery"))
        else:
            print("Aucune blague trouvée.")
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de l'appel à l'API : {e}")

if __name__ == "__main__":
    get_joke()