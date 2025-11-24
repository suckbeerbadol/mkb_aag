import pygame
import random
import sys

# ------------------------------------------------------
# Jet Dodge - Pygame (Image + Collision Sound)
# ------------------------------------------------------

pygame.init()

WIDTH, HEIGHT = 500, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jet Dodge - Image Version")

FPS = 60
CLOCK = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

FONT = pygame.font.SysFont("arial", 28)

# ------------------------------------------------------
# LOAD IMAGES
# ------------------------------------------------------

jet_img = pygame.image.load("/Users/VyomeshJoshi/Desktop/jet.jpg").convert_alpha()
jet_img = pygame.transform.scale(jet_img, (80, 90))

obstacle_img = pygame.image.load("/Users/VyomeshJoshi/Desktop/obstacle.jpeg").convert_alpha()
obstacle_img = pygame.transform.scale(obstacle_img, (50, 60))

JET_W, JET_H = jet_img.get_width(), jet_img.get_height()
OB_W, OB_H = obstacle_img.get_width(), obstacle_img.get_height()

# ------------------------------------------------------
# LOAD SOUND
# ------------------------------------------------------

collision_sound = pygame.mixer.Sound("/Users/VyomeshJoshi/Downloads/mkb_amitabh_bachchan.mp3")
collision_sound.set_volume(1.0)  # adjust volume if needed


def draw_window(jet_rect, obstacles, score):
    WIN.fill(BLACK)
    WIN.blit(jet_img, (jet_rect.x, jet_rect.y))

    for ob in obstacles:
        WIN.blit(obstacle_img, (ob.x, ob.y))

    score_text = FONT.render(f"Score: {score}", True, WHITE)
    WIN.blit(score_text, (10, 10))

    pygame.display.update()


def game_over_screen(score):
    WIN.fill(BLACK)

    msg1 = FONT.render("GAME OVER", True, WHITE)
    msg2 = FONT.render(f"Final Score: {score}", True, WHITE)
    msg3 = FONT.render("Press R to Restart or Q to Quit", True, WHITE)

    WIN.blit(msg1, (WIDTH//2 - msg1.get_width()//2, HEIGHT//2 - 60))
    WIN.blit(msg2, (WIDTH//2 - msg2.get_width()//2, HEIGHT//2 - 10))
    WIN.blit(msg3, (WIDTH//2 - msg3.get_width()//2, HEIGHT//2 + 40))
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def main():
    jet_rect = pygame.Rect(WIDTH // 2, HEIGHT - 120, JET_W, JET_H)

    obstacles = []
    speed = 4
    spawn_timer = 0
    score = 0

    running = True
    while running:
        CLOCK.tick(FPS)
        score += 1

        if score % 300 == 0:
            speed += 1

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and jet_rect.x > 0:
            jet_rect.x -= 6
        if keys[pygame.K_RIGHT] and jet_rect.x < WIDTH - JET_W:
            jet_rect.x += 6

        spawn_timer += 1
        if spawn_timer > 35:
            spawn_x = random.randint(0, WIDTH - OB_W)
            obstacles.append(pygame.Rect(spawn_x, -OB_H, OB_W, OB_H))
            spawn_timer = 0

        # Move obstacles + detect collision
        for ob in obstacles[:]:
            ob.y += speed

            if ob.colliderect(jet_rect):
                collision_sound.play()       # <<< PLAY SOUND HERE
                pygame.time.delay(200)       # small delay so sound isn't cut
                game_over_screen(score)

            if ob.y > HEIGHT:
                obstacles.remove(ob)

        draw_window(jet_rect, obstacles, score)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()