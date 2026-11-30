import pyautogui as aut
from time import sleep as wait
import subprocess
screenx, screeny = aut.size()

usage = ""
deadword = ""

search_words = ["search","look up", "google",]
open_words = ["open","start","execute"]
app_codes = {"ff":"firefox", "dc":"discord", "":""} #shortening the words so you can enter it faster
kill_words = ["kill","shoot","put down"]
yes_words = ["yes","yeah","ye","y"]

def fin(lis):
    global usage
    global deadword
    for word in range(len(lis)):
        if not usage.find(lis[word]) == -1:
            deadword = lis[word]
            return True

def firefox_and_lookup(search=''):
    aut.press('win')
    aut.write('firefox') # replace with your search engine of choice
    aut.press('enter')
    wait(2) # waits for app to load, change if yours takes longer or shorter
    aut.write(search)
    aut.press('enter')
    
def open_app(app_to_open=''):
    aut.press('win')
    aut.write(app_to_open)
    if not app_to_open == '':
        aut.press('enter')

def main():
    global usage
    global deadword
    usage = input("What do U want to do?\n>>> ")

    #looking things up
    if fin(search_words):
        search = usage.split(deadword, 1)[1]
        firefox_and_lookup(search)

    #opening apps
    elif fin(open_words):
        app_to_open = str(usage.split(deadword, 1)[1])
        app_to_open = app_to_open.strip()
        if app_to_open in [app_to_open for app in app_codes.keys()]:
            open_app(app_codes[app_to_open]) 
        open_app(app_to_open)
    elif usage.lower() == "help":
        print(f"""
@@@@.  .@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@.  .@@@@
@@@@  .  *@@@@@@@@@@@@@@@@@@@@@@@@@@@*  . .@@@@
@@@- - :. .@@@@@@@@@@@@@@@@@@@@@@@@@. .. - =@@@
@@@...   -. .@@@@@@@@@@@@@@@@@@@@@. ..   ...@@@
@@@.. :+*...  -@@@@@@@@@@@@@@@@@-  + :++: =.@@@
@@%..:++++..@.                   .@..++++...@@@
@@-.. -+*. =   +++++++++++++++++  .+ .**. = -@@
@@. .@-..=. .@@@@@@@@@@@@@@@@@@@@@. .=.:%@. .@@
@@  +@@.  .@@@@@@@@@@@@@@@@@@@@@@@@@.  .@@= .@@
@#  %.  .@@@@@@@@@@@@@@@@@@@@@@@@@@@@@.  .%  @@
@:    =@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=    :@
@.   .@@@+*@@@@@@@**@@@@@@@@@@@@@@@@@@@@@.   .@
@. =.   .@++@@@@@+%@@@@@@@@@@@@+++++++++* .= .@
#  @@@@.  .=+%@*+@@@@@@@@@@@@+++++++++++@@@@  #
. .@@@@@@*  .++*@@@@@@@@@@@@++++++++++@@@@@@. .
. .@@@@@@@@.:+-+@@@@@@@@@@@%++++++++*@@@@@@@. .
. +@@@@@@@@*+. .+@@@@@@@@@@*+++++++@@@@@@@@@* .
. :@@@@@@@++@@. .+*@@@@@@@@@+++++@@@@@@@@@@@: .
=  .@@@@@+*@@@@  =*+@@@@@@@@#+++@@@@@@@@@@@.  +
@@.  .@%%@@@@@@: .@@#@@@@@@@@.:.@@@@@@@@@.  .@@
@@@@.  .#@@@@@@@. =@@@@@@@@@- .@@@@@@@#.  .@@@@
@@@@@@-   =@@@@@. .@@@@@@@@@. .@@@@@=   =@@@@@@
@@@@@@@@#.  .@@@. .@@@@@@@@@. .@@@.  .%@@@@@@@@
@@@@@@@@@@@.  .@. .@@@@@@@@@. .@.  .@@@@@@@@@@@
@%@@@@@@@@@@@.    .@@@@@@@@@.    .@@@@@@@@@@@%@
@@@%@@@@@@@@@@@.  .*@@@@@@@*.  :@@@@@@@@@@@%@@@
@@@@@@@@@@@@@@@@@=   .@@@.   +@@@@@@@@@@%@@@@@@
@@@@@@@@@%@@@@@@@@@@.     .@@@@@@@@@@%@@@@@@@@@

Hello and thank you for Using R-Dere's AutoGUI! :D

The command words are as follows:

Opening apps: {open_words} [app_name]
Searching: {search_words} [app_name]

you can add words by editing the "open_words" and "search_words" lists in "autogui.py".
Shortened app names: {app_codes}
You can add them too by editing the "app_codes" dictionary in the same file
""")
    if input("anything else? \n>>>").lower in yes_words:
        main()
main()  
