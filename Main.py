"""
File: Main.py

Team: Killer Sequence
Team Names: Ernesto Gastelum, Leanne Guerrero, Lacey N., Breanna Ramos
Project Name: Bookmark Database
Project Description: 
    Database system that stores information of bookmarks. Login, authentication, GUI components.
Date Last Updated: 12/7/26
"""
import GUIComponent #import class for gui
import Bookmark
import HelperMethods as hm

#NOTE: currently is placeholder
username = "user" #user's saved username
password = "password" #user's saved password
saveFile = 'BookmarkInfo.json'

def main():
    "Main method"
    Bookmark.Bookmark.bookmarks = hm.loadBookmarks(saveFile)
    window = GUIComponent.GUIComponent() #make window obj of gui class 
    window.start() #call method to start it 
    #save info into file 
    hm.saveBookmarks(saveFile)

    
if __name__ == '__main__':
    main()
