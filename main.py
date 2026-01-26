import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import *
from asteroidfield import *
from shot import *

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

	updatable = pygame.sprite.Group()

	drawable = pygame.sprite.Group()

	asteroids = pygame.sprite.Group()

	shots = pygame.sprite.Group()

	Asteroid.containers = (asteroids, updatable, drawable)

	Player.containers = (updatable, drawable)

	AsteroidField.containers = (updatable)

	Shot.containers = (drawable, updatable, shots)
	asteroid_field = AsteroidField()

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

		for object in updatable:
			object.update(dt)

		for asteroid in asteroids:
			if player.collides_with(asteroid) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()

			for shot in shots:
				if shot.collides_with(asteroid) == True:
					log_event("asteroid_shot")
					pygame.sprite.Sprite.kill(shot)
					asteroid.split()


		for thing in drawable:
			thing.draw(screen)

		pygame.display.flip()


if __name__ == "__main__":
    main()

