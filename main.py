import pygame
import random
import sys

pygame.init()
pygame.mixer.init()
font = pygame.font.SysFont(None, 48) 

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PADDLE_PADDING = 20
PADDLE_WIDTH = 10
PADDLE_HEIGHT = 100
STRIPE_LENGTH = 15  
GAP_LENGTH = 10
BALL_RADIUS = 10
BALL_SPEED = 5
PADDLE_SPEED = 5
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
right_score = 0
left_score = 0
paddle_left_y = SCREEN_HEIGHT / 2
paddle_right_y = SCREEN_HEIGHT / 2
ball_x = SCREEN_WIDTH / 2
ball_y = SCREEN_HEIGHT / 2
ball_dx = 10  
ball_dy = 10 
current_right_paddle_color = "white"
current_left_paddle_color = "white"

left_wins = font.render("Player 1 Wins!", True, "white")
right_wins = font.render("Player 2 Wins!", True, "white")

clock = pygame.time.Clock()
FPS = 60

ching = pygame.mixer.Sound("sound/ching.mp3")
oof = pygame.mixer.Sound("sound/oof.mp3")

game_state = "START"

def check_paddle_collisions(ball_x, ball_y, ball_dx, ball_dy, paddle_left_y, paddle_right_y):
    global current_left_paddle_color, current_right_paddle_color
    ball_rect = pygame.Rect(ball_x - BALL_RADIUS, ball_y - BALL_RADIUS, BALL_RADIUS * 2, BALL_RADIUS * 2)
    left_paddle = pygame.Rect(PADDLE_PADDING, paddle_left_y - PADDLE_HEIGHT / 2, PADDLE_WIDTH, PADDLE_HEIGHT)
    right_paddle = pygame.Rect(SCREEN_WIDTH - PADDLE_PADDING - PADDLE_WIDTH, paddle_right_y - PADDLE_HEIGHT / 2, PADDLE_WIDTH, PADDLE_HEIGHT)

    if ball_rect.colliderect(left_paddle) and ball_dx < 0:
        ball_dx *= -1 
        
        relative_intersect_y = (paddle_left_y - ball_y) / (PADDLE_HEIGHT / 2)
        
        ball_dy = -relative_intersect_y * BALL_SPEED + random.uniform(-0.5, 0.5)

        current_left_paddle_color = "red"
        current_right_paddle_color = "white"
        ching.play()

    elif ball_rect.colliderect(right_paddle) and ball_dx > 0:
        ball_dx *= -1
        
        relative_intersect_y = (paddle_right_y - ball_y) / (PADDLE_HEIGHT / 2)
        
        ball_dy = -relative_intersect_y * BALL_SPEED + random.uniform(-0.5, 0.5)

        current_left_paddle_color = "white"
        current_right_paddle_color = "red"
        ching.play()

    return ball_dx, ball_dy

def helper_draw_text(surface, x, y):
    rect = surface.get_rect(center=(x, y))
    screen.blit(surface, rect)

def main():
    running = True
    global paddle_left_y, paddle_right_y, ball_x, ball_y, ball_dx, ball_dy, right_score, left_score, game_state, current_left_paddle_color, current_right_paddle_color
    
    while running:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if game_state == "START" and event.key == pygame.K_SPACE:
                    game_state = "GAME"
                elif game_state == "END" and event.key == pygame.K_r:
                    right_score = 0
                    left_score = 0
                    paddle_left_y = SCREEN_HEIGHT / 2
                    paddle_right_y = SCREEN_HEIGHT / 2
                    ball_x = SCREEN_WIDTH / 2
                    ball_y = SCREEN_HEIGHT / 2
                    ball_dx = 10
                    ball_dy = 10
                    game_state = "GAME"

        keys = pygame.key.get_pressed()

        if game_state == "GAME":
            if keys[pygame.K_UP]:
                paddle_right_y -= PADDLE_SPEED
                if paddle_right_y < PADDLE_HEIGHT / 2:
                    paddle_right_y = PADDLE_HEIGHT / 2
            if keys[pygame.K_DOWN]:
                paddle_right_y += PADDLE_SPEED
                if paddle_right_y > SCREEN_HEIGHT - (PADDLE_HEIGHT / 2):
                    paddle_right_y = SCREEN_HEIGHT - (PADDLE_HEIGHT / 2)

            if keys[pygame.K_w]:
                paddle_left_y -= PADDLE_SPEED
                if paddle_left_y < PADDLE_HEIGHT / 2:
                    paddle_left_y = PADDLE_HEIGHT / 2

            if keys[pygame.K_s]:
                paddle_left_y += PADDLE_SPEED
                if paddle_left_y > SCREEN_HEIGHT - (PADDLE_HEIGHT / 2):
                    paddle_left_y = SCREEN_HEIGHT - (PADDLE_HEIGHT / 2)

            ball_dx, ball_dy = check_paddle_collisions(ball_x, ball_y, ball_dx, ball_dy, paddle_left_y, paddle_right_y)

            ball_x += ball_dx
            ball_y += ball_dy

            if ball_x < BALL_RADIUS or ball_x > SCREEN_WIDTH - BALL_RADIUS:
                if (ball_x <= SCREEN_WIDTH / 2):
                    right_score += 1
                    current_right_paddle_color = "blue"
                    ball_dy = random.randint(0,5)
                    oof.play()
                else:
                    left_score += 1
                    current_left_paddle_color = "blue"
                    ball_dy = random.randint(-5,5)
                    oof.play()

                ball_x = SCREEN_WIDTH / 2
                ball_y = SCREEN_HEIGHT / 2

            if ball_y < BALL_RADIUS or ball_y > SCREEN_HEIGHT - BALL_RADIUS:
                ball_dy *= -1 

        
        screen.fill("black")

        if game_state == "START":
            start_txt = font.render("PONG", True, "white")
            prompt_txt = font.render("Press SPACEBAR to Play", True, "gray")
            prompt2_txt = font.render("Press ESCAPE to Exit", True, "gray")
            helper_draw_text(start_txt, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3)
            helper_draw_text(prompt_txt, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            helper_draw_text(prompt2_txt, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100)

        elif game_state == "GAME":
            for y in range(0, SCREEN_HEIGHT, STRIPE_LENGTH + GAP_LENGTH):
                pygame.draw.line(
                    screen, 
                    "white", 
                    (SCREEN_WIDTH / 2, y),                   
                    (SCREEN_WIDTH / 2, y + STRIPE_LENGTH),   
                    width=5                            
                )

            score_left = font.render(f"{left_score}", True, "white")
            score_right = font.render(f"{right_score}", True, "white")
            
            screen.blit(score_left, (SCREEN_WIDTH / 2 - 50, 30))
            screen.blit(score_right, (SCREEN_WIDTH / 2 + 30, 30))

            pygame.draw.rect(screen, current_left_paddle_color, (PADDLE_PADDING, paddle_left_y - (PADDLE_HEIGHT / 2), PADDLE_WIDTH, PADDLE_HEIGHT))
            pygame.draw.rect(screen, current_right_paddle_color, (SCREEN_WIDTH - PADDLE_PADDING - PADDLE_WIDTH, paddle_right_y - (PADDLE_HEIGHT / 2), PADDLE_WIDTH, PADDLE_HEIGHT))
            pygame.draw.circle(screen, "white", (ball_x, ball_y), BALL_RADIUS)

           
            if left_score >= 11 or right_score >= 11:
                game_state = "END"

        elif game_state == "END":
            restart_txt = font.render("Press 'R' to Restart", True, "gray")
            if left_score >= 11:
                helper_draw_text(left_wins, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3)
            elif right_score >= 11:
                helper_draw_text(right_wins, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3)
            helper_draw_text(restart_txt, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
