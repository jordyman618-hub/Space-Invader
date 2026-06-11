import pygame

class Enemybullet():
    def __init__(self,x,y,attack, bullet_speed):
        self.x = x
        self.y = y
        self.attack = attack
        self.bullet_speed = bullet_speed

    def shoot(self):
        self.y +=self.bullet_speed 

    def draw(self, screen):
        pygame.draw.rect(screen, (255,0,0), (self.x, self.y, 5, 5), width=0)
