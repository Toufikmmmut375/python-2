import requests

base_url = "https://pokeapi.co/api/v2/"

def pekemon_info(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)
    #print(response)

    if response.status_code == 200:  # if response == 200: ye karenge toh compare ho raha hai number 200 se
        print("data retrived")
        pokemon_data = response.json()
        return pokemon_data        #*****************  PRINT KARENGE TOH DISPLAY HOGA , AND RETURN KARENGE TOH US FUNCTION KE PASS VALUE CHAL EJAEGI BUT DISPLAY NAHI HOGI

    else:
        print(f"there has been a error {response}")




user = input("Enter the pokemon character")
pokemon_info = pekemon_info(user)  # go back to retrun pokemon_data


if pokemon_info: # if pokemon_info is true
    print(f"NAME : {pokemon_info['name'].capitalized()}")  # to access the dictionary we can access it using key
    print(f"ID : {pokemon_info['id']}") 
    print(f"HEIGHT : {pokemon_info['height']}") 
      

