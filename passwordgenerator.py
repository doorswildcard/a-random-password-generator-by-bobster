
import random

#as of 1:52 pm 3-25-26, this program is considered 'done' as it does what its expected

# Improvements that can be done
# Add an exclusion for specific characters so that the generator doesn't use them.
# Potentially add more special characters 

class PasswordGenerator:
    def __init__(self, **parameters):
        self.characters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r','s', 't', 'u', 'v', 'w', 'x', 'y', 'z', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0' ]
        self.special_characters = ['!', '@', '#', '$', '%']
        self.custom_length = 8
        self.repeats = False
        ## Take in parameters and slap them to their variables
        for i in parameters:
            if i == 'length':
                self.custom_length = parameters[i]
            if i == 'repeats':
                self.repeats = parameters[i]

    #reset function incase you want to mass generate passwords
    def resetGenerator(self):
        self.characters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r','s', 't', 'u', 'v', 'w', 'x', 'y', 'z', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0' ]
        self.special_characters = ['!', '@', '#', '$', '%']
        self.custom_length = 8
        self.repeats = False

    #this is to add a letter, only reason I made this is so I dont have to look at the following code all in one block
    def addLetter(self):
        characterToAdd = random.randint(1,10)
        letter = ''
        if self.repeats == False: #If false, don't allow repeats
            if characterToAdd <= 7:
                if random.randint(1,2) == 1: #Add some variety in upper and lowercase letters
                    letter += self.characters.pop(random.randint(0, len(self.characters) - 1))
                else:
                    letter += self.characters.pop(random.randint(0, len(self.characters) - 1)).upper()
                
            else:
                if len(self.special_characters) == 0: #incase special characters run out use regular characters, will cause valueerror if this check is gone
                    letter += self.characters.pop(random.randint(0, len(self.characters) - 1))
                else:    
                    letter += self.special_characters.pop(random.randint(0, len(self.special_characters) - 1))
        else: # If true, allow repeats
            if characterToAdd <= 7:
                if random.randint(1,2) == 1: #Add some variety in upper and lowercase letters
                    letter += self.characters[(random.randint(0, len(self.characters) - 1))]
                else:
                    letter += self.characters[(random.randint(0, len(self.characters) - 1))].upper()
            else:
                if len(self.special_characters) == 0: #incase special characters run out use regular characters, will cause valueerror if this check is gone
                    letter += self.characters[(random.randint(0, len(self.characters) - 1))]
                else:    
                    letter += self.special_characters[(random.randint(0, len(self.special_characters) - 1))]
        return letter #Send back string to whoever called this function
    
    def createPassword(self):
        Password = '' #Base password length
   
        for i in range(self.custom_length): #should be self explanatory from here and below btw all the logic for this is in addletter
            Password += self.addLetter()
       
        return Password