import pygame
import random
from logger import log_event
from constants import *
from circleshape import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity* dt

    def split(self):
        self.kill()
        log_event("asteroid_split")
        new_direction = random.uniform(20, 50)
        vector_1 = self.velocity.rotate(new_direction)
        vector_2 = self.velocity.rotate(-1*new_direction)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        child_asteroid1.velocity = vector_1*1.2
        child_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        child_asteroid2.velocity = vector_2*1.2

      