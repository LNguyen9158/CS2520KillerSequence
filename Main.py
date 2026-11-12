"""
File: Main.py

Team: Killer Sequence
Team Names: Ernesto Gastelum, Leanne Guerrero, Lacey N., Breanna Ramos
Project Name: Bookmark Database
Project Description: 
    Database system that stores information of bookmarks. Login, authentication, GUI components.
Date Last Updated: 11/12/26
"""
# import tkinter

class Main:
    print() #placeholder indentation




password = "password"

Bookmarks = {}

def makeNote():
    return 1

def removeBookmark():
    return 1
    
def addBookmark():
    return 1

def main():
    "Main method"
    tries = 0
    user_password = input("Please enter password: ")
    while tries != 3:
        if user_password == password:
            print("Welcome")
            option = input("Select an option (Press 1 to add, press 2 to remove, press 3 to create note, press 4 to end session): ")
            if option == 1:
                addBookmark()
            elif option == 2:
                removeBookmark()
            elif option == 3:
                makeNote()
            elif option == 4:
                print("Thank you for using this system.")
                break
        else:
            print("Try Again")
            tries += 1
    else:
        print("Authentication Failed. Come back again later.")

if __name__ == '__main__':
    main()
