import string 

# create function to encode and decode the message
def crypto_machine():
# import string module to get the uppercase letters
    key = string.ascii_uppercase

# autogenerate the values string by offsetting original string
    value = key[3:] + key[:3]

# create two dictionaries
    dict_E = dict(zip(key,value))
    dict_D = {value:key for key,value in dict_E.items()}

#user input 'the message' and mode
    message = input("enter your secret message: ")
    mode = input("enter(E) for encode pr (D) for decode: ")

# run encode or decode
    if mode.upper() == "E":
        output_message =''.join([dict_E.get(letter,letter) for letter in message.upper()])
    else:
        output_message = ''.join([dict_D.get(letter,letter) for letter in message.upper()])

# return result
    return output_message.capitalize()

# clean and beautify the code 
print(crypto_machine())