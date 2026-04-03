import time
from shlex import join
import pyperclip
import keyboard

run = True

while run:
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
        choiceNonAlpha = input("Not alphabetic. Try to convert anyway? (y/n)")
        if choiceNonAlpha == "y":
            convert(inputToList)
        
    sawToothOutput = "".join(inputToList)
    print("Converson succesful: " + sawToothOutput)

    choiceClipboard = input("Would you like to save this to your clipboard? (y/n)")
    if choiceClipboard == "y":
        pyperclip.copy(sawToothOutput)

    print("Do it again? (y/n)")
    while True:
        try:
            if keyboard.is_pressed("n"):
                print("\nThis message will self destruct in")
                print("3...")
                time.sleep(1)
                print("2...")
                time.sleep(1)
                print("1...")
                time.sleep(1)
                #print("BOOM!")
                #time.sleep(3)

                run = False
        except:
            continue









