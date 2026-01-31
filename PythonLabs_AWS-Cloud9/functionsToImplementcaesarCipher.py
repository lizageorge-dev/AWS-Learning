"""
Using Functions to Implement a Caesar Cipher
"""

#Creating a user-defined function
def getDoubleAlphabet(alphabet):
    doubleAlphabet= alphabet+alphabet
    return doubleAlphabet
#Request a message to encrypt from the user
def getMessage():
    stringToEncrypt = input("Please enter the string to encrypt: ")
    return stringToEncrypt
#Getting a cipher key
def getCipherKey():
    cipherKey = input("Enter the key for encryption, give a number between 1 to 25: ")
    return cipherKey
#Encrypting a message
"""
Take three arguments: the message, the cipherKey, and the alphabet.
Initialize variables.
Use a for loop to traverse each letter in the message.
For a specific letter, find the position.
For a specific letter, determine the new position given the cipher key.
If current letter is in the alphabet, append the new letter to the encrypted message.
If current letter is not in the alphabet, append the current letter.
Return the encrypted message after exhausting all the letters in the message.
"""
def encryptMessage(messsage,cipherKey,alphabet):
    encryptedMessage = ""
    upperCaseMessage = ""
    upperCaseMessage = messsage.upper()
    for currentChar in upperCaseMessage:
        position = alphabet.find(currentChar)
        newPosition = position + int(cipherKey)
        if currentChar in alphabet:
            encryptedMessage = encryptedMessage  + alphabet[newPosition]
        else: 
           encryptedMessage =  encryptedMessage + currentChar
    return encryptedMessage  
#Decrypting a message
def decryptedMessage (message,cipherKey,alphabet):
    decryptKey = -1 * int(cipherKey)
    return encryptMessage(message, decryptKey, alphabet)
#Creating a main function
"""
Define a string variable to contain the English alphabet.
To be able to shift letters, double your alphabet string.
Get a message to encrypt from the user.
Get a cipher key from the user.
Encrypt the message.
Decrypt the message.
"""
def runCipherProgram():
    myAlphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(f'Alphabets: {myAlphabet}')
    myAlphabet2 = getDoubleAlphabet(myAlphabet)
    print(f'myAlphabet2 : {myAlphabet2}')
    myMessage = getMessage()
    print(f'myMessage is : {myMessage}')
    myCipherKey = getCipherKey()
    print(f'myCipherKey is : {myCipherKey}')
    myencryptMessage = encryptMessage(myMessage,myCipherKey,myAlphabet2)
    print(f'Encrypted Message is: {myencryptMessage}')
    myDecryptedMessage = decryptedMessage(myMessage,myCipherKey,myAlphabet2)
    print(f'Decrypted Message is: {myDecryptedMessage}')
    
runCipherProgram()