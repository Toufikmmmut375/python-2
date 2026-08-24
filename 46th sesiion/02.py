import requests

base_url = "https://pokeapi.co/api/v2/"

def pekemon_info(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)
    #print(response)

    if response.status_code == 200:  # if response == 200: ye karenge toh compare ho raha hai number 200 se
        print("data retrived")
        pokemon_data = response.json()
        print(pokemon_data)

    else:
        print(f"there has been a error {response}")




user = input("Enter the pokemon character")
pekemon_info(user)
