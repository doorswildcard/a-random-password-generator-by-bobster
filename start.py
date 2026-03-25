from passwordgenerator import PasswordGenerator

while True:

    first = input("Generate a new password ? (Y / N) \n")
    if first.lower() == "n":
        break
    if first.lower() != 'y':
        print("Not a valid input, ending the program.") # You better answer with an Y if you want to use the code below
        break
    
    second = input("Enter password parameters ? (Y to enter parameters / N to use default parameters) \n")
    if second.lower() == "n":
        NewPassword = PasswordGenerator().createPassword()
        print(f"Your new password : {NewPassword}")
        break

    if second.lower() == "y":
        plength = 8
        repeating = False
        repeatInput = input("Do you want characters to potentially repeat ? (Y / N)\n")
        while True:
            if repeatInput.lower() == "y":
                repeatInput = True
                break
            if repeatInput.lower() == 'n':
                break

            print("Not a valid input. Please enter either Y or N")
            repeatInput = input()    
        
        lengthInput = input("How long do you want the password to be ? (Min length = 8 | Max length = 32)\n")
        while True:
            if lengthInput.isnumeric() and int(lengthInput) >= 8 and int(lengthInput) <= 32:
                plength = int(lengthInput)
                break
            else:
                print("Invalid input, please enter a number between 8 and 32.")
                lengthInput = input()

        NewPassword = PasswordGenerator(length = plength, repeats = repeating).createPassword()
        print(f"Your new password : {NewPassword}")
        break
    pass