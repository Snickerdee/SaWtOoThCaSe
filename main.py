import time
import pyperclip
import msvcrt

startLowerCase = 0
run = True

while run:
    #Welcome message and turning input into list
    usrInput = input("\nWhat would you like to have converted?")
    inputToList = list(usrInput)
    sawToothOutput = ""

    print("Start with a lowercase character? (y/n)")
    while True:
        pressedKey = str(msvcrt.getwch())
        if pressedKey == "y":
            startLowerCase = 1
            break
        else:
            startLowerCase = 0
            break

    #Conversion engine takes positions of
    def convert(sentence):
        for pos in range(len(sentence)):
            if pos % 2 == startLowerCase:
                sentence[pos] = sentence[pos].upper()
            else:
                sentence[pos] = sentence[pos].lower()
        sawToothOutput = "".join(inputToList)
        print("Conversion successful: " + sawToothOutput + "\n")

        print("Would you like to save this to your clipboard? (y/n)")
        while True:
            pressedKey = str(msvcrt.getwch())
            if pressedKey == "y":
                pyperclip.copy(sawToothOutput)
                break
            else:
                break

        return sentence


    if usrInput == "":
        print("Your input is empty. It cannot be empty!")
        continue
    elif usrInput.replace(" ", "").isalpha():
        convert(inputToList)
    else:
        print("Not alphabetic. Try to convert anyway? (y/n)")
        while True:
            pressedKey = str(msvcrt.getwch())
            if pressedKey == "y":
                convert(inputToList)
                break
            else:
                print("Bye")
                break
        
    print("Do another conversion? (y/n)")
    while True:
        pressedKey = str(msvcrt.getwch())

        if pressedKey == "n":
            time.sleep(1/100)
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
            break
        elif pressedKey == "y":
            time.sleep(1/100)
            break
        else:
            print("Not a valid key. Try again...")
