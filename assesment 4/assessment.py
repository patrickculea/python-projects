class book:
    def __init__(self,title,author,is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    def borrow(self):
        choice1 = input("This book is not borrowed, will you borrow it?")
        if choice1=="yes":
            print("You have now borrowed",self.title)
            self.is_borrowed =True
        else:
            print("Ok")
    def return_book(self):
        choice2 = input("Would you like to return this book?")
        if choice2 == "yes":
            print("Very well, the book has been returned.")
            self.is_borrowed =False
        else:
            print("Ok, You can keep ",self.title," a little longer")

    def library_system(self):
        print("The name of this book is:",self.title)
        if self.is_borrowed ==True:
            self.return_book()
        else:
            self.borrow()

book1=book("Skandar","John williams",False)
book2 =book("Animal Farm","George Orwell",True)
book3 = book("Gangster granny","David Walliams",False)

book1.library_system()
book2.library_system()
book3.library_system()
