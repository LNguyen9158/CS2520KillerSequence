"""
File: HelperMethods.py
Purpose: Holds helper methods for main file
"""

def verifyPassword(password): 
    """
    Function: verifies user password
    Parameters: 
    Returns: T/F (successful or not successful log in)
    """
    tries = 0 #track user attempts to log in 
    while tries < 3: #for returning user's 
        user_password = input("Please enter password: ") #store user's current pw attempt to log in 
        if user_password == password:
            return True
        else: #incorrect password entered 
            print("Try Again")
            tries += 1 #increment attempts used 
    else: #3 attempts used up
        print("Authentication Failed. Come back again later.")
        return False