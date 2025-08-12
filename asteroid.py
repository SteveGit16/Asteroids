import pygame
import random
pygame.init()

from circleshape import * 
from constants import *


class Asteroid(CircleShape): 
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 0), self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self, dt):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = random.uniform(20, 50)
            vector1 = self.velocity.rotate(random_angle)
            vector2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

        

            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)      #Fucking identical
            asteroid1.velocity = vector1 * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)      #Fucking identical
            asteroid2.velocity = vector2 * 1.2
