"""
File: HelperMethods.py
Purpose: Holds helper methods for main file
"""
import Bookmark
import json

def saveBookmarks(saveFile):
    """
    Function: saves bookmarks into file
    Parameter: saveFile (str), holds name of file; will hold bookmark data info
    """
    try: 
        Bookmark.Bookmark.bookmarks.sort(key=lambda x: x.title.lower())
        l = [b.to_dict() for b in Bookmark.Bookmark.bookmarks]
        with open(saveFile, 'w') as file: 
            json.dump(l, file, indent=4)
    except Exception as e:
        print(f"Error in main's loading file: {e}")

def loadBookmarks(saveFile):
    """
    Function: loads bookmark data from file
    Parameter: saveFile (str), holds name of file; has data on bookmarks to pull from 
    """
    try: 
        with open(saveFile, 'r') as file:
            loadData = json.load(file)
            return [Bookmark.Bookmark.from_dict(b) for b in loadData]
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error in main's load file: {e}")