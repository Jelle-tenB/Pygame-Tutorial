import sys

import pygame

from scripts.utils import load_image, load_images, Animation
from scripts.entities import PhysicsEntity, Player
from scripts.tilemap import Tilemap
from scripts.clouds import Clouds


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
                    'player': load_image('entities/player.png'),
                    'background': load_image('background.png'),
                    'clouds': load_images('clouds'),
                    'player/idle': Animation(load_images('entities/player/idle'), img_dur=6),
                    'player/run': Animation(load_images('entities/player/run'), img_dur=4),
                    'player/jump': Animation(load_images('entities/player/jump')),
                    'player/slide': Animation(load_images('entities/player/slide')),
                    'player/wall_slide': Animation(load_images('entities/player/wall_slide')),
                }
        
        self.clouds = Clouds(self.assets['clouds'], count=16)
        
        self.player = Player(self, (50, 50), (8, 15))
        
        self.tilemap = Tilemap(self, tile_size=16)
        
        # Starts "camera" at this location
        self.scroll = [0, 0]


    def run(self):
        while True:
            #clears the screen by filling it with an image.
            self.display.blit(self.assets['background'], (0, 0))
            
            # Finds the distance from where the camera should be, and divide it so the camera moves slower when getting close for smooth movement.
            self.scroll[0] += (self.player.rect().centerx - self.display.get_width() / 2- self.scroll[0]) / 30
            self.scroll[1] += (self.player.rect().centery - self.display.get_height() / 2- self.scroll[1]) / 30
            # Camera needs to be placed on a whole number to prevent jittering.
            render_scroll = (int(self.scroll[0]), int(self.scroll[1]))
            
            self.clouds.update()
            self.clouds.render(self.display, offset=render_scroll)
            
            self.tilemap.render(self.display, offset=render_scroll)
            
            self.player.update(self.tilemap, (self.movement[1] - self.movement[0], 0))
            self.player.render(self.display, offset=render_scroll)
            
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