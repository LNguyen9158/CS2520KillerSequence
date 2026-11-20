from tkinter import *
from tkinter import ttk
import tkinter
import HelperMethods as hm

class GUIComponent():
    "Handles the GUI part of the program"
    def login():
        print()
        
    def createWindow():
        root = Tk() #make root window 
        root.title("Bookmark Database") #set title of window
        root.geometry('640x480') #set window size 
        frame = ttk.Frame(root, padding=10)
        frame.place(relx=.5,rely=.5, anchor="center")
        ttk.Label(frame, text = "Welcome to Bookmark Database!", background="lightblue").grid() #text to write
        ttk.Button(frame, text="Login", command=GUIComponent.login()).grid()
        ttk.Button(frame, text="Quit", command=root.destroy).grid()

        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except:
            print("Error in GUI start")