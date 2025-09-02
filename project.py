import pygame
import random

# setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

# ball
ball = pygame.Rect(screen.get_width()/2-15, screen.get_height()/2-15, 30, 30)
ball_speed_x = 5 * random.choice((1, -1))
ball_speed_y = 5 * random.choice((1, -1))

# players
player_score = 0
computer_score = 0
player1 = pygame.Rect(50, screen.get_height()/2-50, 30, 100)
computer = pygame.Rect(screen.get_width()-80, screen.get_height()/2-50, 30, 100)

player_speedx = 0
player_speedy = 0
computer_speed = 5

font = pygame.font.Font(None, 60)  # Score font

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP):
                player_speedy -= 5
            if event.key in (pygame.K_DOWN):
                player_speedy += 5
            if event.key in (pygame.K_LEFT):
                player_speedx -= 5
            if event.key in (pygame.K_RIGHT):
                player_speedx += 5

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_UP):
                player_speedy += 5
            if event.key in (pygame.K_DOWN):
                player_speedy -= 5
            if event.key in (pygame.K_LEFT):
                player_speedx += 5
            if event.key in (pygame.K_RIGHT):
                player_speedx -= 5

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_w):
                computer_speedy -= 5
            if event.key in (pygame.K_s):
                computer_speedy += 5
            if event.key in (pygame.K_a):
                computer_speedx -= 5
            if event.key in (pygame.K_d):
                computer_speedx += 5

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_w):
                computer_speedy += 5
            if event.key in (pygame.K_s):
                computer_speedy -= 5
            if event.key in (pygame.K_a):
                computer_speedx += 5
            if event.key in (pygame.K_d):
                computer_speedx -= 5

    # move paddles
    player1.centery += player_speedy
    player1.centerx += player_speedx

    # move ball
    ball.centerx += ball_speed_x
    ball.centery += ball_speed_y

    # ball collisions with walls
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
    if ball.colliderect(player1) or ball.colliderect(computer):
        ball_speed_x *= -1

    # draw
    screen.fill("blue")
    pygame.draw.aaline(screen, "black", (screen.get_width()/2, 0), (screen.get_width()/2, screen.get_height()))
    pygame.draw.ellipse(screen, "yellow", ball)
    pygame.draw.rect(screen, "black", player1)
    pygame.draw.rect(screen, "black", computer)

    # draw scores
    player_text = font.render(str(player_score), True, "white")
    computer_text = font.render(str(computer_score), True, "white")
    screen.blit(player_text, (screen.get_width()/2 - 50, 20))
    screen.blit(computer_text, (screen.get_width()/2 + 20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
