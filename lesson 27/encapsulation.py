class myclass():
    __privatevar=27
    def __privmeth(self):
        print("Hi")
    def hello(self):
        print(f"{myclass.__privatevar}")

foo =  myclass()
foo.hello()
foo.__privmeth()
