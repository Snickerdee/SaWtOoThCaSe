import time
from shlex import join
import pyperclip


run = True

while run == True:
    usrInput = input("What would you like to have converted?")
    inputToList = list(usrInput)
    sawToothOutput = ""

    
    def convert(inputToList):
        for pos in range(len(inputToList)):
            if pos % 2 == 0:
                inputToList[pos] = inputToList[pos].upper()
            else:
                inputToList[pos] = inputToList[pos].lower()
        return (inputToList)

    if usrInput == "":
        print("Your input is empty. It cannot be empty!")
        continue
        
    elif usrInput.replace(" ", "").isalpha():
        convert(inputToList)

    else:
        choiceNonAlpha = input("Not alphabetic. Try to convert anyway?")
        if choiceNonAlpha == "y":
            convert(inputToList)
        
    sawToothOutput = "".join(inputToList)
    print("Converson succesful: " + sawToothOutput)

    choiceClipboard = input("Would you like to save this to your clipboard?")
    if choiceClipboard == "y":
        pyperclip.copy(sawToothOutput)

    choice = input("Again?")
    if choice.lower() != "y":
        print("This message will self destruct in")
        print("3...")
        time.sleep(1)
        print("2...")
        time.sleep(1)
        print("1...")
        time.sleep(1)
        #print("BOOM!")
        #time.sleep(3)
        
        run = False









