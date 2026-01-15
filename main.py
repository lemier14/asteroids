import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    
    VERSION = pygame.version.ver

    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    scr_w = SCREEN_WIDTH
    scr_h = SCREEN_HEIGHT

    print(f"Starting Asteroids with pygame version:{VERSION}")
    print(f"Screen width: {scr_w}")
    print(f"Screen height: {scr_h}")


    while True:
    	log_state()

    	for event in pygame.event.get():
           if event.type == pygame.QUIT:
              return

    	screen.fill("black")
    
    	pygame.display.flip()


if __name__ == "__main__":
    main()

