from tkinter import *
import tkinter

class GUIComponent():
    "Handles the GUI part of the program"
    def createWindow():
        root = Tk() #make root window 
        root.title("Bookmark Database") #set title of window
        root.geometry('640x480') #set window size 
        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except:
            print("Error in GUI start")

# GUIComponent.start()