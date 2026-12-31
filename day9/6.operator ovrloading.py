class book:
    def __init__(self,title,pages):
        self.title=title
        self.pages=pages

    def __add__(self, other):
        return self.pages + other.pages

book1=book("python",200)
book2=book("java",250)

total=book1+book2
print("total pages:",total)