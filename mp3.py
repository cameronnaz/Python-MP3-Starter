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



mixer.init()

mixer.music.load("song.mp3")


mixer.music.set_volume(0.7)


mixer.music.play()


import sys

pygame.init()

res = (720,720)


screen = pygame.display.set_mode(res)


color = (255,255,255)


color_light = (170,170,170)


color_dark = (100,100,100)


width = screen.get_width()


height = screen.get_height()

smallfont = pygame.font.SysFont('Corbel',35)

text = smallfont.render('quit' , True , color)

while True:
    
    for ev in pygame.event.get():
        
        if ev.type == pygame.QUIT:
            pygame.quit()
            
        if ev.type == pygame.MOUSEBUTTONDOWN:
            

                pygame.quit()
                
    screen.fill((60,25,60))
    

    mouse = pygame.mouse.get_pos()

    if width/2 <= mouse[0] <= width/2+140 and height/2 <= mouse[1] <= height/2+40:
        pygame.draw.rect(screen,color_light,[width/2,height/2,140,40])
        
    else:
        pygame.draw.rect(screen,color_dark,[width/2,height/2,140,40])
    

    screen.blit(text , (width/2+50,height/2))

    pygame.display.update()

    break


pygame.quit()

mp3()


#geeksforgeeks