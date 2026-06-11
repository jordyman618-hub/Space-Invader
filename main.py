import pygame
import random 

from pygame.locals import *
from player import *
from bullet import *
from enemy import *
from enemybullet import *

#game loop
pygame.init()

#draw screen
screen = pygame.display.set_mode((400,600))

#player_variables
hp_player = 5
is_player_alive = True
defense_player = 0
player_speed = 10

#enemy_variables
enemy_hp = 50
is_enemy_alive = True
enemy_x = random.randint(0, int(screen.get_width() - 15))
enemy_y = random.randint(0, int(screen.get_height()/2))
enemy_speed = 0.01
enemy_number = 10
enemy_shoot_rate = 5000
enemy_last_shoot = 0

#other_variables
attack_bullet = 10
score = 0
bullet_speed = 0.1
game_on = True
last_shoot = 0
fire_rate = 500

#Key/button pressed
pygame.key.set_repeat(300, 100)

#define player
p1 = Player(hp_player, is_player_alive, defense_player, screen.get_width()/2, screen.get_height() -65, 15, 15 )
#e1 = Enemy(enemy_hp, is_enemy_alive, enemy_x, enemy_y, 100, enemy_speed, 15, 15 )

#define lists of enemies and player(s)
enemy_list = []
#bullet = Bullet(p1.x, p1.y+p1.height/2 , attack_bullet ,bullet_speed)
player_bullets = []
enemy_bullets = []

#generate enemies
for i in range(enemy_number):
    enemy_x = random.randint(0, int(screen.get_width() - 15))
    enemy_y = random.randint(0, int(screen.get_height()/2))
    enemy = Enemy(enemy_hp, is_enemy_alive, enemy_x, enemy_y, 100, enemy_speed, 15, 15 )
    enemy_list.append(enemy)

#enemy_list management
#enemy_list.append(e1)
 #Score text
font = pygame.font.Font('freesansbold.ttf', 20)

running = True
while running:
    screen.fill((0,0,0))
    bottom_bar = pygame.draw.rect(screen, (192,192,192), (0,screen.get_height() -50,screen.get_width(),50), width=0)
    score_display = font.render('Score: ' + str(score), True, (0,0,128))

    screen.blit(score_display, (20, screen.get_height() - 35))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        p1.player_move(event, player_speed)

    p1.draw(screen)
    #e1.draw(screen)
    p1.wall_collision(screen.get_width())

    #enemy moves
    for enemy in enemy_list[:]:
        if enemy.is_alive == True:
            enemy.enemy_move(screen.get_width())
    
    current_time = pygame.time.get_ticks()
    enemy_current_time = pygame.time.get_ticks()
    if (current_time - last_shoot >=fire_rate) :
       # bullet.x = p1.x +p1.width/2
        #bullet.y = p1.y
        player_bullet = Bullet(p1.x+p1.width/2, p1.y+p1.height/2 , attack_bullet ,bullet_speed)
        player_bullets.append(player_bullet)
        last_shoot = current_time
        #enemy_last_shoot = enemy_current_time

    if (enemy_current_time - enemy_last_shoot >= enemy_shoot_rate):
        for enemy in enemy_list[:]:
            if enemy.is_alive == True:
              enemy_bullet = Enemybullet(enemy.x+enemy.width/2, enemy.y+enemy.height/2 , attack_bullet ,bullet_speed)
              enemy_bullets.append(enemy_bullet)
        #last_shoot = current_time
        enemy_last_shoot = enemy_current_time
        
    for player_bullet in player_bullets[:]:
        player_bullet.shoot()
        player_bullet.draw(screen)
        if player_bullet.y < -10:
            player_bullets.remove(player_bullet)    

        for enemy in enemy_list[:]:
            if enemy.is_alive == True:
                if (player_bullet.x > enemy.x and player_bullet.x < enemy.x + enemy.width) and (player_bullet.y > enemy.y and player_bullet.y < enemy.y + enemy.height):
                    player_bullets.remove(player_bullet)
                    enemy.enemy_hp -= attack_bullet 
                    print("Enemy HP:", enemy.enemy_hp)
                    if enemy.enemy_hp <= 0:  
                        enemy.is_alive = False
                        score += 1

    for enemy_bullet in enemy_bullets[:]:
       enemy_bullet.shoot()
       enemy_bullet.draw(screen)
       if enemy_bullet.y > bottom_bar.y:
           enemy_bullets.remove(enemy_bullet)
       elif (enemy_bullet.x > p1.x and enemy_bullet.x < p1.x + p1.width) and (enemy_bullet.y > p1.y and enemy_bullet.y < p1.y + p1.height):
            enemy_bullets.remove(enemy_bullet)
            p1.hp -= attack_bullet 
            print("Player HP:", p1.hp)

    for enemy in enemy_list[:]:
      if enemy.is_alive == True:
         enemy.draw(screen)
      elif enemy.is_alive == False:
           enemy_list.remove(enemy)

    pygame.display.update()


pygame.quit()