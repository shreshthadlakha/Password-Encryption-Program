import base64
import os
from cryptography.fernet import Fernet, MultiFernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def writeKey():
    key = Fernet.generateKey()
    with open("key.key", "wb") as keyFile:
        keyFile.write(key)

def loadKey():
    if not os.path.exists("key.key"):
        writeKey()
    with open("key.key", "rb") as keyFile:
        return keyFile.read()
        
masterPassword = input("Write a master password! ")
key = loadKey() + masterPassword.encode()
fer = Fernet(key)
# key + password + text to encrypt = random text
# random text + key + password = text to encrypt
# now we define 2 functions for key and to laod the key

def view():
    if not os.path.exists("passwords.txt"):
        open("passwords.txt", "w").close()
        print("No passwords stored yet.")
        return
        
    with open("passwords.txt", 'r') as f:
        for line in f.readlines():
            #print(line.rstrip())
            # when we run the code we find that when the file is read, spaces are also displayed in the output whihc we don't want. So, we use strip function to skip all the lines
            # now if we want to divide the data into what is user name and which one is the password we will use a new function
            data = line.strip()
            userName, passCode = data.split("|") # the function will divide along | and return a list []
            print("User: ", userName, ", Password: ", fer.decrypt(passCode.encode()).decode())

# till now we can add and save passwords but they are visible. We want them encrypted
def add():
    name = input("Account Name: ")
    password = input("Password: ")

    if not os.path.exists("passwords.txt"):
        open("passwords.txt", "w").close()
        
    with open("passwords.txt", 'a') as f:
        f.write(name + "|" + fer.encrypt(password.encode()).decode() + "\n")
# here all the new account names and passwords are stored in the same line. Ideally it should go to the next one. Therefore, we will make changes
while True:
    visual = input("Do you want to see the password or you want to add a new one (view, add), press q to quit?").lower()
    if visual == "q":
        break
    if visual == "view":
        view()
    elif visual == "add":
        add()
    else:
        print("invalid mode")
        continue
