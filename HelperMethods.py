"""
File: HelperMethods.py
Purpose: Holds helper methods for main file
"""
import Bookmark

def verifyPassword(password): 
    """
    Function: verifies user password
    Parameters: 
    Returns: T/F (successful or not successful log in)
    """
    tries = 0 #track user attempts to log in 
    while tries < 3: #for returning user's 
        user_password = input("Please enter password: ") #store user's current pw attempt to log in 
        if user_password == password:
            return True
        else: #incorrect password entered 
            print("Try Again")
            tries += 1 #increment attempts used 
    else: #3 attempts used up
        print("Authentication Failed. Come back again later.")
        return False

def addBookmark():
    """
    Function: makes a new Bookmark obj using Bookmark class containing title, ch, and note (optional)
    Return: Bookmark obj of bookmark
    """
    title = input("Enter the title: ")
    ch = input("Enter the chapter info: ")
    try: 
        noteDecision = input("Would you like to add a note? (Y/N)\n")
    except ValueError:
        print("Try again")
    except:
        print("No")
    else: 
        noteDecision = noteDecision.lower()
        match noteDecision:
            case "y": #add node
                note = input("Please enter the note:\n")
                bookmark = Bookmark.Bookmark(title, ch, note)
            case "n": #no notes
                bookmark = Bookmark.Bookmark(title, ch)
    return bookmark

def removeBookmark():
    """
    Function: removes an exisitng bookmark from the list.
    Return: 1 if sucessful, otherwise 0
    """
    title = input("Enter the title: ")

    for i in range(len(bookmarks)):
        if bookmarks[i].lower == title:
            try:
                del bookmarks[i]
                return 1
            else:
                print("Failed to remove.")
                return 0

def modifyNote():
    """
    Function: adds or modify notes
    Return: the new/modfied note
    """
    #Work in progress
    return 1
    
def modifyChapter():
    """
    Function: Changes the chapter of an existing bookmark
    Return: the neww chapter
    """
    #Work in progress
    return 1
