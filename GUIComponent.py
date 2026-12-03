from tkinter import *
import tkinter as tk
# from tkinter import ttk
import HelperMethods as hm

class GUIComponent():
    "Handles the GUI part of the program"

    def login(root, initScreen):
        loginScreen = tk.Frame(root) #login screen 

        #login screen widgets 
        loginScreen.grid(row = 0, column=0, sticky="nsew") 
        # tk.Label(loginScreen, text='Log into Bookmark Database', font=("Font", 15)).pack(side='top',pady=10) #title of screen 
        
        centerLoginScr = tk.Frame(loginScreen)
        centerLoginScr.place(relx=.5,rely = .5, anchor="center") 
        tk.Label(centerLoginScr, text='Log into Bookmark Database', font=("Font", 15)).pack(side='top',pady=10) #title of screen 
        #NOTE: REPLACE IMAGE, optional welcome image 
        # welcomeImage = tk.PhotoImage(file="tempImg.png").subsample(5,5)
        # wL = tk.Label(centerLoginScr, image=welcomeImage,relief=tk.RAISED)
        # wL.image = welcomeImage
        # wL.pack()

        tk.Label(centerLoginScr, text='Enter username').pack(anchor='w')
        userIn = tk.Entry(centerLoginScr) # username entry box 
        userIn.pack(fill='x')
        
        tk.Label(centerLoginScr, text='Enter password').pack(anchor='w')
        userPW = tk.Entry(centerLoginScr, show='*') #pw entry box 
        userPW.pack(fill='x')

        tk.Button(centerLoginScr, text="Sign In", command=lambda:hm.verifyPassword(userPW))

        tk.Button(centerLoginScr, text="Back", command=initScreen.tkraise, width=5).pack(pady=5) #return to initial screen 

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
        #NOTE: LINE BELOW FOR TESTING
        # tk.Button(centerInitScr, text="Login", command=GUIComponent.login(root, initScreen)).pack() 

        tk.Button(centerInitScr, text="Login", command=lambda:GUIComponent.login(root, initScreen), width=10).pack()
        tk.Button(centerInitScr, text="Quit", command=root.destroy, width=5).pack()

        # initScreen.tkraise()
        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except Exception as e:
            print(f"Error in GUI start: {e}")