#UserInformation.py
"""This program gathers data and display it using custom classes and methods."""

class UserInformation:
    """UserInformation class will be used to store and display the name, address, and email of the user."""
    
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
    def DisplayName(self):
        """This method will display the users first and last name in all caps"""
        self.UserFirstName = self.UserFirstName.upper()
        self.UserLastName = self.UserLastName.upper()
        print(f"{self.UserLastName}, {self.UserFirstName}")
    
    def DisplayAddress(self):
        self.UserStreetAddress = self.UserStreetAddress.upper()
        self.UserTown = self.UserTown.upper()
        self.UserState = self.UserState.upper()
        print(self.UserStreetAddress)
        print(f"{self.UserTown}, {self.UserState}")
        print(self.UserEmail)
   
counter = 1
stop_or_go = "go"
while stop_or_go != "STOP":
    stop_or_go = input("Enter STOP to end. Press any key + ENTER to continue.")
    stop_or_go = stop_or_go.upper()
    if stop_or_go == "STOP":
        break
    
    first = input("Enter your first name:")
    last = input("Enter your last name:")
    street = input("Enter your street address:")
    town = input("Enter your town:")
    state = input("Enter your state:")
    email = input("Enter your email:")
    
    user = UserInformation(first, last, street, town, state, email)
    
    print()
    print(f"User {counter}:")
    user.DisplayName()
    user.DisplayAddress()
    print()
    
    counter += 1

        