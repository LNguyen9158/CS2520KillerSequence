from tkinter import *
from tkinter import messagebox
import tkinter as tk
import Bookmark

class GUIComponent():
    "Handles the GUI part of the program"

    def verifyLogin(root, initScreen, userIn, passIn):
        """
        Function: verifies the user's login attempt
            calls function that shows bookmarks screen when successful
        Parameters:
            root: window object; to be passed into showBookmarks function
            initScreen: initial screen; to be passed into showBookmarks function
            userIn: user's inputted username from respective entry box 
            passIn: user's inputted password from respective entry box 
        """
        import Main #to access vars
        savedUser = Main.username #saved to separate variables for readability
        savedPW = Main.password
        user =  userIn.get()
        password = passIn.get()
        if user == savedUser and password == savedPW: #compare input to saved username and pw 
            # messagebox.showinfo('Yay!', "Successful Login")
            GUIComponent.showBookmarks(root, initScreen) #call bookmarks screen
        else: #pop-up error message box when incorrect 
            messagebox.showerror('Hmm...', "Invalid user or password")


    def login(root, initScreen):
        """
        Function: handles login screen and logging in 
        Parameters: 
            root: window object 
            initScreen: initial screen Frame object 
        """
        loginScreen = tk.Frame(root) #login screen 

        #login screen widgets 
        loginScreen.grid(row = 0, column=0, sticky="nsew") 
        
        centerLoginScr = tk.Frame(loginScreen) #center login screen appearance
        centerLoginScr.place(relx=.5,rely = .5, anchor="center") 
        tk.Label(centerLoginScr, text='Log into Bookmark Database', font=("Font", 15)).pack(side='top',pady=10) #title of screen 
        #NOTE: REPLACE IMAGE, optional welcome image 
        # welcomeImage = tk.PhotoImage(file="tempImg.png").subsample(5,5)
        # wL = tk.Label(centerLoginScr, image=welcomeImage,relief=tk.RAISED)
        # wL.image = welcomeImage
        # wL.pack()

        tk.Label(centerLoginScr, text='Enter username').pack(anchor='w') 
        usernameBox = tk.Entry(centerLoginScr) # username entry box 
        usernameBox.pack(fill='x')
        
        tk.Label(centerLoginScr, text='Enter password').pack(anchor='w')
        userPWBox = tk.Entry(centerLoginScr, show='*') #pw entry box 
        userPWBox.pack(fill='x')

        #sign in button (will check inputs when clicked)
        tk.Button(centerLoginScr, text="Sign In", command=lambda:GUIComponent.verifyLogin(root, initScreen, usernameBox, userPWBox), width=10).pack()
        tk.Button(centerLoginScr, text="Back", command=initScreen.tkraise, width=5).pack(pady=2) #return to initial screen 

        loginScreen.tkraise()

    def addToList(titleIn, chapterIn, notesIn, bookmarkList, bookmarkStatus):
        "Adds a bookmark to list."
        title = titleIn.get().strip()
        chapter = chapterIn.get().strip()
        notes = notesIn.get().strip()

        if not GUIComponent.validateInput(title, chapter, notes, bookmarkStatus):
            return

        if title == "":
            bookmarkStatus.config(text="Please enter a title.")   # handles missing title
            return
        if chapter == "":
            chapter = "1"
        if notes == "":
            notes = "No notes"
        newBookmark = Bookmark.Bookmark(title, chapter, notes)

        Bookmark.Bookmark.bookmarks.append(newBookmark)  #adds bookmark to bookmark list
        bookmarkList.insert(tk.END, f"{title} | Chapter: {chapter} | Note: {notes}") # adds row

        #resets data for next bookmark
        titleIn.delete(0, tk.END)
        chapterIn.delete(0, tk.END)
        notesIn.delete(0, tk.END)
        bookmarkStatus.config(text="Bookmark added.")


    def deleteFromList(bookmarkList, bookmarkStatus):
        "Removes selected bookmarks."
        selected = bookmarkList.curselection()
        if len(selected) == 0:
            bookmarkStatus.config(text="No bookmarks selected for removal.")
        else:
            index = selected[0] # row number of chosen bookmarks
            del Bookmark.Bookmark.bookmarks[index]   # removes from list
            bookmarkList.delete(index)  # removes from listbox
            bookmarkStatus.config(text="Bookmark(s) removed.")

    def validateInput(title, chapter, notes, bookmarkStatus):
        "Checks if bookmark information is valid."

        if title.strip() == "":
            bookmarkStatus.config(text="Please enter a title.")
            return False

        if len(title) > 100:
            bookmarkStatus.config(text="Title is too long.")
            return False

        if len(chapter) > 30:
            bookmarkStatus.config(text="Chapter is too long.")
            return False

        if len(notes) > 250:
            bookmarkStatus.config(text="Note is too long.")
            return False

        return True

    def editSelected(titleIn, chapterIn, notesIn, bookmarkList, bookmarkStatus):
        "Loads selected bookmark into entry boxes."
        selected = bookmarkList.curselection()

        if len(selected) == 0:
            bookmarkStatus.config(text="No bookmark selected.")
            return

        index = selected[0]
        bm = Bookmark.Bookmark.bookmarks[index]

        titleIn.delete(0, tk.END)
        chapterIn.delete(0, tk.END)
        notesIn.delete(0, tk.END)

        titleIn.insert(0, bm.returnTitle())
        chapterIn.insert(0, bm.returnChapter())
        notesIn.insert(0, bm.returnNote())

        bookmarkStatus.config(text="Editing bookmark.")

    def saveChanges(titleIn, chapterIn, notesIn, bookmarkList, bookmarkStatus):
        "Saves changes to selected bookmark."
        selected = bookmarkList.curselection()

        if len(selected) == 0:
            bookmarkStatus.config(text="No bookmark selected.")
            return

        index = selected[0]

        title = titleIn.get().strip()
        chapter = chapterIn.get().strip()
        notes = notesIn.get().strip()

        if not GUIComponent.validateInput(title, chapter, notes, bookmarkStatus):
            return

        if chapter == "":
            chapter = "1"

        if notes == "":
            notes = "No notes"

        bm = Bookmark.Bookmark.bookmarks[index]

        bm.title = title
        bm.editChap(chapter)
        bm.note = notes

        bookmarkList.delete(index)
        bookmarkList.insert(index, f"{title} | Chapter: {chapter} | Note: {notes}")
        bookmarkList.selection_set(index)

        bookmarkStatus.config(text="Bookmark updated.")

    def showBookmarks(root, initScreen):
        "Displays bookmark screen"
        bookmarkScreen = tk.Frame(root) #bookmark screen
        bookmarkScreen.grid(row=0, column=0, sticky="nsew")

        centerBookmark = tk.Frame(bookmarkScreen)
        centerBookmark.place(relx=.5, rely=.5, anchor="center")
        tk.Label(centerBookmark, text="Bookmarks").pack(pady=10)

        bookmarkList = tk.Listbox(centerBookmark, width=55, height=8, exportselection=False)
        bookmarkList.pack(pady=5)
        for bm in Bookmark.Bookmark.bookmarks:
            bookmarkList.insert(tk.END, f"{bm.returnTitle()} | Chapter: {bm.returnChapter()} | Note: {bm.returnNote()}")

        tk.Label(centerBookmark, text="Title").pack(anchor="w")
        titleIn = tk.Entry(centerBookmark)
        titleIn.pack(fill="x")
        tk.Label(centerBookmark, text="Chapter").pack(anchor="w")
        chapIn=tk.Entry(centerBookmark)
        chapIn.pack(fill="x")
        tk.Label(centerBookmark, text="Note").pack(anchor="w")
        noteIn=tk.Entry(centerBookmark)
        noteIn.pack(fill="x")

        bookmarkStatus = tk.Label(centerBookmark, text="")

        tk.Button(centerBookmark, text="Add", width=15, command=lambda:GUIComponent.addToList(titleIn, chapIn, noteIn, bookmarkList, bookmarkStatus)).pack(pady=2)
        tk.Button(centerBookmark, text="Edit Selected", width=15, command=lambda:GUIComponent.editSelected(titleIn, chapIn, noteIn, bookmarkList, bookmarkStatus)).pack(pady=2)
        tk.Button(centerBookmark, text="Save Changes", width=15, command=lambda:GUIComponent.saveChanges(titleIn, chapIn, noteIn, bookmarkList, bookmarkStatus)).pack(pady=2)
        tk.Button(centerBookmark, text="Delete Selected", width=15, command=lambda:GUIComponent.deleteFromList(bookmarkList, bookmarkStatus)).pack(pady=2)
        tk.Button(centerBookmark, text="Logout", width=10, command=initScreen.tkraise).pack(pady=10)
        bookmarkStatus.pack()

        bookmarkScreen.tkraise()


        
    def createWindow():   
        """
        Function: creates the window 
        """
        root = tk.Tk() #make root window 
        root.title("Bookmark Database") #set title of window
        root.geometry('640x560') #set window size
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

        #NOTE: for testing / seeing the bookmarks
        # tk.Button(centerInitScr, text="Bookmarks", command=lambda:GUIComponent.showBookmarks(root, initScreen), width=15).pack()

        root.mainloop() #execute 

    def start(self):
        try:
            GUIComponent.createWindow()
        except Exception as e:
            print(f"Error in GUI start: {e}")