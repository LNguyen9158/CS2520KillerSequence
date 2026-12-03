from tkinter import *
# from tkinter import ttk
import tkinter as tk
# import HelperMethods as hm

class GUIComponent():
    "Handles the GUI part of the program"

    def login(root):
        loginScreen = tk.Frame(root) #login screen 

        #login screen widgets 
        loginScreen.grid(row = 0, column=0, sticky="nsew") 
        centerLoginScr = tk.Frame(loginScreen)
        centerLoginScr.place(relx=.5,rely=.5, anchor="center")  
        tk.Label(centerLoginScr, text='Log into Bookmark Database').pack(pady=10)
        tk.Button(centerLoginScr, text="Quit", command=root.destroy).pack()

        loginScreen.tkraise()

        
        
    def createWindow():   
        root = tk.Tk() #make root window 
        root.title("Bookmark Database") #set title of window
        root.geometry('640x480') #set window size 
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)
    
        initScreen = tk.Frame(root) #initial screen when running program 
        initScreen.grid(row=0,column=0,sticky='nsew')
    
        #init screen widgets
        centerInitScr = tk.Frame(initScreen)
        centerInitScr.place(relx=.5,rely=.5, anchor="center")
        tk.Label(centerInitScr, text="Welcome to Bookmark Database!", font=("Font", 15), background="lightblue").pack(pady=10)
        tk.Button(centerInitScr, text="Login", command=lambda:GUIComponent.login(root)).pack()
        tk.Button(centerInitScr, text="Quit", command=root.destroy).pack()

        initScreen.tkraise()
        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except Exception as e:
            print(f"Error in GUI start: {e}")