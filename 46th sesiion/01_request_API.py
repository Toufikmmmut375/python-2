# HOW TO CONNECT API THROUGH PYTHON

import requests  # have to download the request module

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name): # name is paramenter
    url = f"{base_url}/pokemon/{name}"    # in the pokemon API --. we have the base url followed by the word /'pokemon' then the name of a /'pokemon'
#now we have the full url -
    response = requests.get(url) # this method is going to return a response object which can we will asign to response now response is an response object
#   print(response)  # O/P---> <Response [200]> --. RESPONSE HAS A STATUS CODR IT IS A HTTP STATUS CODE OF 200 MEANS THE RESPONSE WAS OK LIKE 404 MEANS ERROR
    
    if response.status_code == 200:
        print("data retrivred")
        pokemon_data = response.json()  # response is in json format(key value pair) using.json will convert to python dictionaries
        print(pokemon_data)
    else:
        print(f"failed to retrive data {response.status_code}")






pokemon_name = "pikachu"
get_pokemon_info(pokemon_name)  # pokemon_name-->pikachu is an argument
