""" users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]

def admin():
    for user in users:
        try:
            if user['role'] == "admin":
                print(user["name"])
        except KeyError:
            continue
admin() """

#before try and except, it wouldnt work because of a key error. If
# . you except it it runs the code without the error

import pygame
pygame.init
pygame.mixer.init()
pygame.display.init

def mp3():
    pygame.mixer.music.load('nine.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break


def mp3p2():
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.music.load('onedance.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
         pygame.time.Clock().tick(10)
         break

def mp3p3():
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.music.load('sunflower.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

while True:
    import tkinter as tk
    window = tk.Tk()
    window.title('Mp3 player')
    window.geometry('650x550')
    button = tk.Button(window, text= 'Click to play 9 by Drake', command= mp3)
    button.pack()
    button2 = tk.Button(window, text="Click to skip", command= mp3p2,)
    button2.pack(side="left", padx=275)
    button3 = tk.Button(window, text="Click to play sunflower,", command= mp3p3)
    button3.pack(side="left", padx=300 )
    window.mainloop()
    break



mp3()
mp3p2()







#https://www.w3schools.com/python/python_tkinter_label.asp