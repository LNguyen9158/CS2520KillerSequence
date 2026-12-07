class Bookmark:
    """
    Will handle making bookmarks 
    """
    #class vars
    title = "ehe"
    chap = "S1 E3"
    note = "yeh"
    bookmarks = [] #will hold list of bookmark objs

    def __init__(self, title="", ch="1", note="No notes"):
        """
        Function: Constructor for Bookmark obj 
        Parameters: title, chapter, and note
        """
        self.title = title
        self.chap = ch
        self.note = note

    def __str__(self):
        return f"{self.title}\n\tChapter: {self.chap}\tNote: {self.note}"

    def to_dict(self):
        return {
            "title": self.title,
            "chapter": self.chap,
            "note": self.note
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["chapter"], data["note"])

    def editChap(self, ch):
        """
        Function: edited chapter section
        Parameter: chapter info to change to
        """
        self.chap = ch

    def editNote(self, n):
        """
        Function: edited note section
        Parameter: note info to change to
        """
        userChoice = None
        bad = True
        while bad:
            try:
                print("1: Edit Note (Replace Old Contents). 2: Add to Note")
                userChoice = int(input("Enter a number: "))
            except ValueError:
                print("Enter '1' or '2'.")
            except:
                print("Stop that.")

        match userChoice:
            case 1:
                self.note = n
            case 2: 
                self.note += f"\n{n}"

    def returnChapter(self):
        """
        Function: returns chapter of current bookmark
        """
        return self.chap

    def returnNote(self):
        """
        Function: returns note of current bookmark
        """
        return self.note

    def returnTitle(self):
        """
        Function: returns title of current bookmark
        """
        return self.title