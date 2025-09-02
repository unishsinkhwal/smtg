import pygame
import random

# setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

# ball
ball = pygame.Rect(screen.get_width()/2-15, screen.get_height()/2-15, 30, 30)
ball_speed_x = 6 * random.choice((1, -1))
ball_speed_y = 6 * random.choice((1, -1))

# players
player_score = 0
computer_score = 0
player1 = pygame.Rect(50, screen.get_height()/2-60, 20, 120)   # Left paddle
player2 = pygame.Rect(screen.get_width()-70, screen.get_height()/2-60, 20, 120)  # Right paddle

# speeds
player1_speed = 0
player2_speed = 0

font = pygame.font.Font(None, 60)  # Score font

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # PLAYER 1 (Arrow keys)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w: 
                player1_speed = -6 
            if event.key == pygame.K_s: 
                player1_speed = 6 
        if event.type == pygame.KEYUP: 
            if event.key in (pygame.K_w, pygame.K_s): 
                player1_speed = 0
        # PLAYER 2 (W/S keys) 
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_UP: 
                player2_speed = -6 
            if event.key == pygame.K_DOWN: 
                player2_speed = 6 
        if event.type == pygame.KEYUP: 
            if event.key in (pygame.K_UP, pygame.K_DOWN): 
                player2_speed = 0
            
    # move paddles
    player1.y += player1_speed
    player2.y += player2_speed

    # keep paddles on screen
    player1.clamp_ip(screen.get_rect())
    player2.clamp_ip(screen.get_rect())

    # move ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # ball collisions with top/bottom
    if ball.top <= 0 or ball.bottom >= screen.get_height():
        ball_speed_y *= -1

    # scoring
    if ball.left <= 0:
        computer_score += 1
        ball.center = (screen.get_width()/2, screen.get_height()/2)
        ball_speed_x *= random.choice((1, -1))
        ball_speed_y *= random.choice((1, -1))

    if ball.right >= screen.get_width():
        player_score += 1
        ball.center = (screen.get_width()/2, screen.get_height()/2)
        ball_speed_x *= random.choice((1, -1))
        ball_speed_y *= random.choice((1, -1))

    # paddle collision
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x *= -1

    # draw
    screen.fill("blue")
    pygame.draw.aaline(screen, "white", (screen.get_width()/2, 0), (screen.get_width()/2, screen.get_height()))
    pygame.draw.ellipse(screen, "yellow", ball)
    pygame.draw.rect(screen, "white", player1)
    pygame.draw.rect(screen, "white", player2)

    # scores
    player_text = font.render(str(player_score), True, "white")
    computer_text = font.render(str(computer_score), True, "white")
    screen.blit(player_text, (screen.get_width()/2 - 80, 20))
    screen.blit(computer_text, (screen.get_width()/2 + 40, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()