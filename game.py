import sys

import pygame

from scripts.utils import load_image, load_images
from scripts.entities import PhysicsEntity
from scripts.tilemap import Tilemap


class Game:
    def __init__(self):
        pygame.init()

        #sets the title of the window
        pygame.display.set_caption("Ninja Game")

        #sets the size of the window
        self.screen = pygame.display.set_mode((640, 480))
        #Display surface is a surface that is used to draw on the screen. It is the surface that is displayed on the screen.
        #Render everything to a smaller surface and then scale it up to the screen. This is done to make the game look pixelated and retro.
        self.display = pygame.Surface((320, 240))

        #clock hold the FPS
        self.clock = pygame.time.Clock()
        
        self.movement = [False, False]
        
        self.assets = {
                    'decor': load_images('tiles/decor'),
                    'grass': load_images('tiles/grass'),
                    'large_decor': load_images('tiles/large_decor'),
                    'stone': load_images('tiles/stone'),
                    'player': load_image('entities/player.png')
                }
        
        self.player = PhysicsEntity(self, 'player', (50, 50), (8, 15))
        
        self.tilemap = Tilemap(self, tile_size=16)


    def run(self):
        while True:
            #clears the screen by filling it with a color.
            self.display.fill((14, 219, 248))
            
            self.tilemap.render(self.display)
            
            self.player.update(self.tilemap, (self.movement[1] - self.movement[0], 0))
            self.player.render(self.display)
            
            #need to check for inputs otherwise the game will not respond to any inputs
            for event in pygame.event.get():
                #Lets you quit the game when you click the X button on the window
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                #Checks if buttons are pressed
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = True
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = True
                    if event.key == pygame.K_UP:
                        self.player.velocity[1] = -3
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.movement[0] = False
                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = False
            
            #Scale the display surface to the size of the screen and blit it to the screen
            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0, 0))
            #need to update to show the changes on the screen
            pygame.display.update()
            #clock sets the FPS to 60
            self.clock.tick(60)


Game().run()