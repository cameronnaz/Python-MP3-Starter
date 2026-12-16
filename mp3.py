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


def mp3():

    import pygame
    pygame.init
    pygame.mixer.init()
    pygame.display.init

    pygame.mixer.music.load('nine.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

while True:
    import tkinter as tk
    window = tk.Tk()
    window.title('Mp3 player')
    window.geometry('400x300')
    button = tk.Button(window, text= 'Click to change to the next song', command= mp3)
    button.pack()
    window.mainloop()

mp3()





#geeksforgeeks
#https://www.w3schools.com/python/python_tkinter_label.asp