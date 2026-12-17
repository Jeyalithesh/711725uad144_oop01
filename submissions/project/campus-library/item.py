class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def borrow(self):
        return True

    def describe(self):
        return f"{self.title} by {self.author}"

    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if not isinstance(other, Item) or type(self) is not type(other):
            return NotImplemented

        return self.title == other.title and self.author == other.author
