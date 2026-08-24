# dictionary - {keys:values}
# is is ,key value pair ,ordered and changable no dublicated

#              {KEYS  :  VALUES}
countries = {"AMERICA":"WASHINGTON D.C",
               "INDIA":"DELHI",
              "RUSSIA":"MOSCOW",
               "CHINA":"BEIJING"}
"""
# TO FIND DIFFERNT ATTRIBUTES TO THE DICTIONARY
print(dir(countries))
# FOR HELP REGARDING THESE ATTRIBUTES
print(help(countries))
"""

# TO GET THE VALUE OF THE KEY-
print(countries.get("AMERICA")) # o/p-> key ka val (get function)
print(countries.get("japan"))  #--> output will be none


# IF ELSE STATEMENT IN DICTIONARY
if countries.get("japan") :
    print("COUNTRY is not available")

else:
    print("country is available")

# UPDATING DICTIONARY --> can add or update exisist key value pair

countries.update({"GERMANY":"BERLIN"})
print(countries) # print(countries,end = " ") does work to remove {} we have to iterate it 
                  # using for loop


countries.update({"INDIA":"KOLKATA"}) 
print(countries)                 

# TO REMOVE 
countries.pop("GERMANY")
print(countries)


# TO REMOVE THE LAST ITEM
countries.popitem() # --> it will remove the last key value pair
print(countries)

# TO CLEAR THE DICTIONARY
# countries.clear()

# TO GET ALL THE KEY OF THE DICTIONARY BUT NOT THE VALUE
countries.keys()
print(countries) # not like this
# store it in a variable
keys = countries.keys() 
print(keys) # --> OUTPUT -->(['AMERICA', 'INDIA', 'RUSSIA'])
# NOTE - KEY IS AN OBJECT WHICH RESEMBELS A LIST
# KEYS --> THEY ARE ITERABLE (USING FOR LOOP)
for key in keys:
    print(key)



# TO GET ALL THE VALUES OF THE DICTIONARY BUT NOT THE KEYS
values = countries.values()
print(values)
for value in values :
    print(value)

# TO GET ALL THE KEY OF THE DICTIONARY AND THE VALUE
# ITEMS -->
items = countries.items()
print(items)  # --> outputs - 
# (give an dictionary object which resembles a 2-d list of tuples )[() () ()]
for key,value in countries.items():
    print(f"{key}:{value}")

    # iteration over every key : value pair throung .items() functions