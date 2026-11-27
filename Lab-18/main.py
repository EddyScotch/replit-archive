from colorama import init
init()
from colorama import Fore, Back, Style
"""Question 1: Write a function that prints given text into a given color"""


def change_text_color(text, color):
    print(Fore.color + text)
    print(Fore.RESET)


"""Question 2: Write a function that prints given text onto a given background color"""


def change_background_color(text, color):
    print(Back.color + text)
    print(Back.RESET)


def change_brightness(text, level):
    """Question 3: Write a function that prints given text in a given brightness level"""
    print(Style.level + text)
    print(Style.RESET)


####### Text Processing with Colorama ########


def read_file(filename):
    """Returns the text contained in file with given filename."""
    f = open(filename, "r")
    text = f.read()
    return text


def parse_text(text):
    """Prints the given text with changed formatting according to different conditions"""
    split_text = text.split() # Split the text into a list of words
    for i in range(len(split_text)): # For the length of the list of words:
      word = split_text[i] # For each word:
      if len(word) >= 6: # If the length of the word is greater than or equal to 6
        print(Fore.BLUE + word) # change the color of the text to blue
        print(Fore.RESET)

      elif 't' in word: # If the word contains the letter 't'
        print(Back.YELLOW + word) # change the background color to yellow
        print(Back.RESET) 

      elif word.endswith("e"): # If the word ends with the letter 'e'
        print(Back.GREEN + word) # change the background color to green
        print(Back.RESET)

      elif word == word[::-1]: # If the word is a palindrome
        print(Style.BRIGHT + word) #change the brightness of the word to bright
        print(Style.NORMAL)

      else: print(word) # Otherwise, print the word normally


text = read_file('tetris.txt')
print(parse_text(text))
