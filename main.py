import time
import pyperclip
import msvcrt

startLowerCase = 0
run = True

while run:
    #Welcome message and turning input into list
    usrInput = input("\nWhat would you like to have converted?\n")
    inputToList = list(usrInput)
    sawToothOutput = ""

    #Case selection will modify modulo remainder to invert order casing
    print("Start with a lowercase character? (y/n)")
    while True:
        pressedKey = str(msvcrt.getwch())
        if pressedKey == "y":
            startLowerCase = 1
            break
        elif pressedKey == "n":
            startLowerCase = 0
            break
        else:
            print("Not a valid key. Try again...")

    #Conversion engine takes positions of characters in list and uppers or lowers them in sequence
    def convert(sentence):
        for pos in range(len(sentence)):
            if pos % 2 == startLowerCase:
                sentence[pos] = sentence[pos].upper()
            else:
                sentence[pos] = sentence[pos].lower()
        sawToothOutput = "".join(inputToList) #
        print("Conversion successful: " + sawToothOutput + "\n")

        #Ceremonial question whether the user would like to conveniently put this into their clipboard for their Reddit post
        print("Would you like to save this to your clipboard? (y/n)")
        while True:
            pressedKey = str(msvcrt.getwch())
            if pressedKey == "y":
                pyperclip.copy(sawToothOutput)
                break
            elif pressedKey == "n":
                break

        return sentence


    if usrInput == "":                                            #Empty input handler
        print("Your input is empty. It cannot be empty!")
        continue
    elif usrInput.replace(" ", "").isalpha():           #If completely alphabetic, start conversion
        convert(inputToList)
    else:
        print("Not alphabetic. Try to convert anyway? (y/n)")     #If not alphabetic, post a warning. Chance to loop back in case of accidental number press
        while True:
            pressedKey = str(msvcrt.getwch())
            if pressedKey == "y":
                convert(inputToList)
                break
            elif pressedKey == "n":
                print("Bye")
                break
            else:
                print("Not a valid key. Try again...")

    #Self-explanatory. With some, but not too much fun before finishing the process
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
