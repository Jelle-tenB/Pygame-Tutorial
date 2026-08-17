import sys

import pygame

from scripts.entities import PhysicsEntity


class Game:
    def __init__(self):
        pygame.init()

        #sets the title of the window
        pygame.display.set_caption("Ninja Game")

        #sets the size of the window
        self.screen = pygame.display.set_mode((640, 480))

        #clock hold the FPS
        self.clock = pygame.time.Clock()
        
        #loads the image of the cloud
        self.img = pygame.image.load('data/images/clouds/cloud_1.png')
        #set colorkey to make the background of the image transparent
        self.img.set_colorkey((0, 0, 0))
        
        self.img_pos = [160, 260]
        self.movement = [False, False]
        
        #collision detection area for the cloud, defined as a rectangle with x, y, width, and height
        self.collision_area = pygame.Rect(50, 50, 300, 50)


    def run(self):
        while True:
            #clears the screen by filling it with a color.
            self.screen.fill((14, 219, 248))
            
            #Creates a rectangle that represents the area of the cloud image on the screen. This rectangle is used for collision detection.
            img_r = pygame.Rect(self.img_pos[0], self.img_pos[1], self.img.get_width(), self.img.get_height())
            #shortcut:
            #pygame.Rect(*self.img_pos, *self.img.get_size())
            if img_r.colliderect(self.collision_area):
                pygame.draw.rect(self.screen, (0, 100, 255), self.collision_area)
            else:
                pygame.draw.rect(self.screen, (0, 50, 155), self.collision_area)
            
            #Image Z-axis is determined by the order of blitting. The last image blitted will be on top of the previous images.
            #updates the position of the cloud based on the movement flags
            self.img_pos[1] += (self.movement[1] - self.movement[0]) * 5
            #displays the image of the cloud on the screen at the position specified by img_pos
            self.screen.blit(self.img, self.img_pos)
            
            #need to check for inputs otherwise the game will not respond to any inputs
            for event in pygame.event.get():
                #Lets you quit the game when you click the X button on the window
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                #Checks if buttons are pressed
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.movement[0] = True
                    if event.key == pygame.K_DOWN:
                        self.movement[1] = True
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP:
                        self.movement[0] = False
                    if event.key == pygame.K_DOWN:
                        self.movement[1] = False
            
            #need to update to show the changes on the screen
            pygame.display.update()
            #clock sets the FPS to 60
            self.clock.tick(60)


Game().run()