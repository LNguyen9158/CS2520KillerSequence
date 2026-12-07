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
import json

#NOTE: currently is placeholder
username = "user" #user's saved username
password = "password" #user's saved password
saveFile = 'BookmarkInfo.json'

def loadBookmarks():
    """
    Function: loads bookmark data from file
    """
    try: 
        with open(saveFile, 'r') as file:
            loadData = json.load(file)
            return [Bookmark.Bookmark.from_dict(b) for b in loadData]
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error in main's load file: {e}")


def saveBookmarks():
    """
    Function: saves bookmarks into file
    """
    try: 
        Bookmark.Bookmark.bookmarks.sort(key=lambda x: x.title.lower())
        l = [b.to_dict() for b in Bookmark.Bookmark.bookmarks]
        with open(saveFile, 'w') as file: 
            json.dump(l, file, indent=4)
    except Exception as e:
        print(f"Error in main's loading file: {e}")

def main():
    "Main method"
    Bookmark.Bookmark.bookmarks = loadBookmarks()
    window = GUIComponent.GUIComponent() #make window obj of gui class 
    window.start() #call method to start it 
    #save info into file 
    saveBookmarks()

    
if __name__ == '__main__':
    main()
