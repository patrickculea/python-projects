class account():
    def __init__(self,owner,pin):
        self.owner = owner
        self.__pin = pin
    def show_pin_status(self):
        print("Account Owner:",self.owner)
        print("Pin is safely stored inside the class")
    def check_pin(self):
        self.__pin
        usr_auth = int(input("What is the pin?\nI will check if it is right or wrong"))
        if usr_auth == self.__pin:
            print("The pin is right")
        else:
            print("The pin is wrong")
    def set_pin(self,new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.pin = new_pin
            print("You have changed the pin correctly.")
        else:
            print("Error")

    def __str__(self):
        return "Account holder:" + self.owner

my_account =account("John",1245)
print(my_account)
my_account.__pin = "9999"
print("Tried changing PIN directly from outside.")

n_pin = input("Please give me a 4 digit new pin.")
my_account.set_pin(n_pin)




    
        


