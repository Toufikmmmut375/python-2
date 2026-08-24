import random
import string
chars = string.ascii_letters + string.digits + string.punctuation + " "
chars = list(chars)
key = chars.copy()  # to copy from "list"

random.shuffle(key)

print(f"chars : {chars}")
print(f"key :   {key}")

# ENCRIPT
message = input("ENTER YOUR MESSAGE : ")
cipher_text = ""
for letter in message :
    index = chars.index(letter)
    cipher_text = cipher_text + key[index] # chars ka [0] <--> key[0] se replace hoke add ho raha h ai to cipher_key


print(f"ciphered text : {cipher_text}")

#DECRIPT
cipher_text = input("ENTER YOUR MESSAGE : ")
message = ""
for letter in cipher_text :
    index = key.index(letter)
    message = message + chars[index] # chars ka [0] <--> key[0] se replace hoke add ho raha h ai to cipher_key


print(f"ciphered text : {message}")

    


