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

#NOTE: currently is placeholder
username = "user" #user's saved username
password = "password" #user's saved password
bookmarks = [] #will hold list of bookmark objs

def main():
    "Main method"
    #NOTE: in progress; open window and user interacts w/it 
    window = GUIComponent.GUIComponent() #make window obj of gui class 
    window.start() #call method to start it 
    
if __name__ == '__main__':
    main()
