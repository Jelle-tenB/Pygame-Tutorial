import sys

import pygame

class Game:
    def __init__(self):
        pygame.init()

        #sets the title of the window
        pygame.display.set_caption("Ninja Game")

        #sets the size of the window
        self.screen = pygame.display.set_mode((640, 480))

        #clock hold the FPS
        self.clock = pygame.time.Clock()


    def run(self):
        while True:
            #need to check for inputs otherwise the game will not respond to any inputs
            for event in pygame.event.get():
                #Lets you quit the game when you click the X button on the window
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            #need to update to show the changes on the screen
            pygame.display.update()
            #clock sets the FPS to 60
            self.clock.tick(60)


Game().run()