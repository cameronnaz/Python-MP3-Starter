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
    pygame.init()

    pygame.display.set_mode((400, 500))


    running = True
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
    pygame.mixer.music.load()

import pygame

pygame.init()

screen = pygame.display.set_mode([600, 400])

img = pygame.image.load('9 cover.jpg')

pygame.display.set_icon(img)


running = True


import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Playing Now")

img = pygame.image.load("9 cover.jpg").convert_alpha()

img_small = pygame.transform.scale(img, (100, 100))
img_large = pygame.transform.scale(img, (200, 200))

running = True
while running:
    screen.fill((255, 255, 255))

    screen.blit(img_large, (300, 200))    
    pygame.display.flip()


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            from pygame import mixer
    
from pygame import mixer
mixer.init()
mixer.music.load("nine.mp3")
mixer.music.set_volume(0.7)
mixer.music.play()

import sys


pygame.init()

display = pygame.display.set_mode((300, 300))


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            print("A key has been pressed")
    break

pygame.quit()

mp3()


#geeksforgeeks