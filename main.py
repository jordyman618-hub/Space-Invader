import pygame
from pygame.locals import *
from player import *
from bullet import *
from enemy import *
from enemybullet import *

#variables
hp_player = 5
enemy_hp = 5
attack_bullet = 10

defense_player = 0
player_speed = 10
bullet_speed = 0.1
game_on = True
last_shoot = 0
fire_rate = 500

pygame.init()

screen = pygame.display.set_mode((400,600))

#permet gerer l appui prolonge du boutton
pygame.key.set_repeat(300, 100)

#definir player
p1 = Player(hp_player, defense_player, screen.get_width()/2, screen.get_height() -65, 15, 15 )
e1 = Enemy(enemy_hp, screen.get_width()/2, screen.get_height()/2, 100, 15, 15 )

enemy_list = []
#bullet = Bullet(p1.x, p1.y+p1.height/2 , attack_bullet ,bullet_speed)
player_bullets = []
enemy_bullets = []

running = True
while running:
    screen.fill((0,0,0))
    pygame.draw.rect(screen, (192,192,192), (0,screen.get_height() -50,screen.get_width(),50), width=0)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        p1.player_move(event, player_speed)

    p1.draw(screen)
    e1.draw(screen)
    p1.wall_collision(screen.get_width())
    
    current_time = pygame.time.get_ticks()
    if current_time - last_shoot >=fire_rate:
       # bullet.x = p1.x +p1.width/2
        #bullet.y = p1.y
        player_bullet = Bullet(p1.x+p1.width/2, p1.y+p1.height/2 , attack_bullet ,bullet_speed)
        player_bullets.append(player_bullet)
        enemy_bullet = Enemybullet(e1.x+e1.width/2, e1.y+e1.height/2 , attack_bullet ,bullet_speed)
        enemy_bullets.append(enemy_bullet)
        last_shoot = current_time

    for player_bullet in player_bullets[:]:
        player_bullet.shoot()
        player_bullet.draw(screen)
        if player_bullet.y < -10:
            player_bullets.remove(player_bullet)

    for enemy_bullet in enemy_bullets[:]:
       enemy_bullet.shoot()
       enemy_bullet.draw(screen)
       if enemy_bullet.y > 610:
           enemy_bullets.remove(enemy_bullet)
          

    pygame.display.update()


pygame.quit()