import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():

	VERSION = pygame.version.ver

	pygame.init()

	clock = pygame.time.Clock()

	dt = 0

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

	scr_w = SCREEN_WIDTH
	scr_h = SCREEN_HEIGHT

	x = SCREEN_WIDTH/2
	y = SCREEN_HEIGHT/2

	player = Player(x, y)

	print(f"Starting Asteroids with pygame version:{VERSION}")
	print(f"Screen width: {scr_w}")
	print(f"Screen height: {scr_h}")

	while True:
		log_state()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		pygame.time.Clock.tick(clock, 60)

		dt = pygame.time.Clock.tick(clock, 60)/1000

		screen.fill("black")

		player.draw(screen)


		player.update(dt)


		pygame.display.flip()


if __name__ == "__main__":
    main()

