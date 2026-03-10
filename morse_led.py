from gpiozero import LED
from time import sleep

led = LED(17)

unit = 0.2

morse = {
'A': '.-',    'B': '-...',  'C': '-.-.',
'D': '-..',   'E': '.',     'F': '..-.',
'G': '--.',   'H': '....',  'I': '..',
'J': '.---',  'K': '-.-',   'L': '.-..',
'M': '--',    'N': '-.',    'O': '---',
'P': '.--.',  'Q': '--.-',  'R': '.-.',
'S': '...',   'T': '-',     'U': '..-',
'V': '...-',  'W': '.--',   'X': '-..-',
'Y': '-.--',  'Z': '--..'
}

def dot():
    led.on()
    sleep(unit)
    led.off()
    sleep(unit)

def dash():
    led.on()
    sleep(3 * unit)
    led.off()
    sleep(unit)

def flash_letter(letter):
    for symbol in morse[letter]:
        if symbol == '.':
            dot()
        elif symbol == '-':
            dash()
    sleep(2 * unit)

def flash_message(msg):
    for letter in msg.upper():
        if letter == " ":
            sleep(7 * unit)
        elif letter in morse:
            flash_letter(letter)

word = input("Enter word: ")
flash_message(word)