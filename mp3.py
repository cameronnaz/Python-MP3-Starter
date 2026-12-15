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

    while True:
        pygame.mixer.music.load('nine.mp3')
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        break

from PIL import Image
with Image.open("9 cover.jpg") as im:
    im.show()


import tkinter as tk

window = tk.Tk()
window.title("Mp3 Player")
window.geometry("650x550")

window.mainloop()


mp3()


#geeksforgeeks