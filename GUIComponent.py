from tkinter import *
from tkinter import ttk
import tkinter
import HelperMethods as hm

class GUIComponent():
    "Handles the GUI part of the program"
    def login(usernameBox, passwordBox, messageLabel):  # takes user and pw entries, and label message
        "Checks username and password and outputs label depending on success." 
        users = {"admin": "password"}   # placeholder dictionary user: pass 
        if users.get(usernameBox.get()) == passwordBox.get():   # users.get() to search for user in dict, usernameBox.get() to get typed user
            messageLabel.config(text="Welcome!")    # correct login 
        else:
            messageLabel.config(text="Wrong username or password, try again.")  # wrong login

    def createWindow():
        root = Tk() #make root window 
        root.title("Bookmark Database") #set title of window
        root.geometry('640x480') #set window size 
        frame = ttk.Frame(root, padding=10)
        frame.place(relx=.5,rely=.5, anchor="center")
        ttk.Label(frame, text = "Welcome to Bookmark Database!", background="lightblue").grid() #text to write
        
        ttk.Label(frame, text="Username:").grid()   # username label
        usernameBox = ttk.Entry(frame)  # box to type user, saved in usernameBox
        usernameBox.grid()  # displays in window
        ttk.Label(frame, text="Password:").grid()   # password label
        passwordBox = ttk.Entry(frame, show="*")    # censors password with *
        passwordBox.grid()
        messageLabel = ttk.Label(frame, text="")    # value changes on login fail/success
        ttk.Button(frame, text="Login", command=lambda: GUIComponent.login(usernameBox, passwordBox, messageLabel)).grid()  # lambda waits for click, then runs with given args
        ttk.Button(frame, text="Quit", command=root.destroy).grid()
        messageLabel.grid()

        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except:
            print("Error in GUI start")