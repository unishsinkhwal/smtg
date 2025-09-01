import pygame
import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
ball = pygame.Rect(screen.get_width()/2-15, screen.get_height()/2-15,30,30)
ball_speed_x = 5*random.choice((1,-1))
ball_speed_y = 5*random.choice((1,-1))
player_score = 0
computer_score = 5
player1 = pygame.Rect(screen.get_width()/2-630, screen.get_height()/2-50,30,100)
computer = pygame.Rect(screen.get_width()/2+600, screen.get_height()/2-50,30,100)

player_speedx = 0
player_speedy = 0
computer_speed = 5
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                player_speedy -=5
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                player_speedy += 5
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                player_speedx -=5
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                player_speedx += 5

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                player_speedy +=5
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                player_speedy -= 5
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                player_speedx +=5
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                player_speedx -= 5


    player1.centery += player_speedy
    player1.centerx += player_speedx
    computer.centery += computer_speed
    ball.centerx += ball_speed_x
    ball.centery += ball_speed_y
    
    if computer.top<0 or computer.bottom>screen.get_height():
        computer.centery *= -1
    
    if ball.top<0:
        ball_speed_y *= -1
    if ball.bottom<screen.get_height():
        ball_speed_y *= -1
    if ball.left<0 or ball.right>screen.get_width():
        ball.centerx = screen.get_width()/2
        ball.centery = screen.get_height()/2

    if ball.colliderect(player1) or ball.colliderect(computer):
        ball_speed_x *= -1
        ball_speed_y *= -1

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("blue")

    # RENDER YOUR GAME HERE
    pygame.draw.aaline(screen, "black", (screen.get_width()/2,0), (screen.get_width()/2,screen.get_height()))
    pygame.draw.rect(screen, "yellow", ball, border_radius=15)
    pygame.draw.rect(screen, "black", player1, border_radius=15)
    pygame.draw.rect(screen, "black", computer, border_radius=15)
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()