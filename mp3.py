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
#delete here if necesarry 
# Python program to change 
# the Pygame icon

# Import the library Pygame
import pygame

# Construct the GUI game
pygame.init()

# Set dimensions of game GUI
screen = pygame.display.set_mode([600, 400])

# Take image as input
img = pygame.image.load('9 cover.jpg')

# Set image as icon
pygame.display.set_icon(img)


running = True


import pygame

pygame.init()

# create display surface
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Scaling and Positioning")

# load image
img = pygame.image.load("9 cover.jpg").convert_alpha()

# resize images
img_small = pygame.transform.scale(img, (100, 100))
img_large = pygame.transform.scale(img, (200, 200))

running = True
while running:
    # fill background
    screen.fill((255, 255, 255))

    # display images at different positions

    screen.blit(img_large, (300, 200))    

    # update display
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.mixer.music.load("nine.mp3")
    pygame.mixer.music.play('nine.mp3')

pygame.quit()
mp3()


#geeksforgeeks