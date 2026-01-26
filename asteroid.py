import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import *


class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		pygame.sprite.Sprite.kill(self)
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else: log_event ("asteroid_split")
		self.radius -= ASTEROID_MIN_RADIUS
		new_asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
		new_asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)
		random_degree = random.uniform(20, 50)
		new_asteroid1.velocity = pygame.math.Vector2.rotate(self.velocity, random_degree) * 1.2
		new_asteroid2.velocity = pygame.math.Vector2.rotate(self.velocity, -random_degree) * 1.2

