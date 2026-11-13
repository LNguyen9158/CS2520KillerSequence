"""
File: Main.py

Team: Killer Sequence
Team Names: Ernesto Gastelum, Leanne Guerrero, Lacey N., Breanna Ramos
Project Name: Bookmark Database
Project Description: 
    Database system that stores information of bookmarks. Login, authentication, GUI components.
Date Last Updated: 11/13/26
"""
# import tkinter
import HelperMethods as hm

password = "password" #user's saved password; currently has placeholder

Bookmarks = {} #dict; NOTE: will change to key = "story title", values: [ch, note] later (to associate notes w/specific story)
Notes = [] 

def makeNote():
    newNote = input("Make a note: ")
    Notes.append(newNote)
    return 1

def removeBookmark():
    key = input("Enter name of book:")
    del Bookmarks[key]
    return 1
    
def addBookmark():
    key = input("Enter name of book: ")
    value = input("Enter chapter or page number (e.g. ch. # or pg. #): ")
    Bookmarks.update({key:value})
    return 1

def main():
    "Main method"
    #NOTE: add section for first time user later 

    tries = 0 #track user attempts to log in 
    while tries <= 3: #for returning user's 
        user_password = input("Please enter password: ") #store user's current pw attempt to log in 
        if user_password == password:
            print("Welcome")
            option = -1
            while option != 4:
                option = int(input("Select an option (Press 1 to add, press 2 to remove, press 3 to create note, press 4 to end session): "))
                if option == 1:
                    addBookmark()
                elif option == 2:
                    removeBookmark()
                elif option == 3:
                    makeNote()
                elif option == 4:
                    print("Thank you for using this system.")
                    return 0
        else: #incorrect password entered 
            print("Try Again")
            tries += 1 #increment attempts used 
    else: #3 attempts used up
        print("Authentication Failed. Come back again later.")

print("exited while loop successfully")

if __name__ == '__main__':
    main()
