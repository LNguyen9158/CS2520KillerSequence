"""
File: Main.py

Team: Killer Sequence
Team Names: Ernesto Gastelum, Leanne Guerrero, Lacey N., Breanna Ramos
Project Name: Bookmark Database
Project Description: 
    Database system that stores information of bookmarks. Login, authentication, GUI components.
Date Last Updated: 12/7/26
"""
# import tkinter
# import HelperMethods as hm #import methods and access as hm
import GUIComponent #import class for gui
# import Bookmark #import class

#NOTE: currently is placeholder
username = "user" #user's saved username
password = "password" #user's saved password
bookmarks = [] #will hold list of bookmark objs

'''NOTE: maybe?
    method to print whole list (+ contents)
    method to print specific bookmark contents
    method to print only list of titles 
    read/write to file to save between sessions
'''

''' 
    currentList = open("Bookmark.txt", "r+")
    for i in currentList:
         print(i, end="")
    if len(bookmarks) != 0:
        for i in range(len(bookmarks))
            currentList.write(bookmarks[i])
    currentList.close()
'''

def main():
    "Main method"
    #NOTE: in progress; open window and user interacts w/it 
    window = GUIComponent.GUIComponent() #make window obj of gui class 
    window.start() #call method to start it 



    #NOTE: add section for first time user later 

    '''
    user = input("New user? Press y if yes, press n if no. ")
        if user.lower() == "y":
        newPassword = "Create new password: "
        if newPassword != "":
            password = newPassword
            print("Password set.")
        elif user.lower() == "n":
            print("Fail to set Password. Please use the default password.")
    '''
        
    #for returning users
    # loggedIn = hm.verifyPassword(password) #will handle verifying user's password to saved one 

    # if loggedIn:
    #     print("Welcome")
    #     option = -1
    #     while option != 0:
    #         print("0: Quit, 1: Add bookmark, 2: Remove bookmark, 3: Create/edit note, 4: Edit chapter")
            
    #         try:
    #             option = int(input("Select an option: "))
    #         except ValueError:
    #             print("Not a number")
    #         except:
    #             print("No")
    #         match option:
    #             case 0: #quit
    #                 print("Thank you for using this system.")
    #                 return 0 #end program
    #             case 1: #add new bookmark 
    #                 hm.addBookmark() #call method to add
    #             case 2: #Removes an exisitng bookmark 
    #                 hm.removeBookmark(bookmarks) #call method to remove
    #             case 3: #Create/modify note
    #                 hm.modifyNote() #call method to create/modify note
    #             case 4: #Edit chapter 
    #                 hm.modifyChapter() #call method to edit chapter
    #             case _: #random number or something
    #                 print("Not available yet")
    
if __name__ == '__main__':
    main()
