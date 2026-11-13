class Bookmark:
    """
    Will handle making bookmarks 
    """
    #class vars
    title = "ehe"
    chap = "S1 E3"
    note = "yeh"

    def __init__(self, title="", ch="1", note="No notes"):
        """
        Function: Constructor for Bookmark obj 
        Parameters: title, chapter, and note
        Returns: None
        """
        self.title = title
        self.chap = ch
        self.note = note

    def __str__(self):
        return f"{self.title}\n\tChapter: {self.chap}\tNote: {self.note}"