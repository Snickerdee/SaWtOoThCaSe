import time
import pyperclip
import msvcrt

run = True

while run:
    usrInput = input("\nWhat would you like to have converted?")
    inputToList = list(usrInput)
    sawToothOutput = ""

    
    def convert(content):
        for pos in range(len(content)):
            if pos % 2 == 0:
                content[pos] = content[pos].upper()
            else:
                content[pos] = content[pos].lower()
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

        return content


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
        
    print("Do it again? (y/n)")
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










