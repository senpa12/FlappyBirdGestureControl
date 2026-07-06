import pygame
from settings import *
from pipe import Pipe
from bird import Bird
from gesture import GestureControl

pygame.init()
pygame.mixer.init()

# =========================
# WINDOW
# =========================
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Gesture Control")

# =========================
# BACKGROUND
# =========================
background = pygame.image.load(
    "assets/images/background.png"
).convert()

background = pygame.transform.scale(
    background,
    (WIDTH, HEIGHT)
)

# =========================
# GROUND
# =========================
GROUND_HEIGHT = 120

ground = pygame.image.load(
    "assets/images/ground.png"
).convert_alpha()

ground = pygame.transform.scale(
    ground,
    (WIDTH, GROUND_HEIGHT)
)

ground_x = 0
ground_speed = PIPE_SPEED

# =========================
# GAME OBJECT
# =========================
bird = Bird()
pipe = Pipe()
gesture = GestureControl()

# =========================
# FONT
# =========================
font = pygame.font.SysFont(None, 40)

# =========================
# SOUND
# =========================
flap_sound = pygame.mixer.Sound(
    "assets/sounds/sound_burung.mp3"
)

hit_sound = pygame.mixer.Sound(
    "assets/sounds/jatuh.mp3"
)

pygame.mixer.music.load(
    "assets/sounds/musik.mp3"
)

pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# =========================
# CLOCK
# =========================
clock = pygame.time.Clock()

# =========================
# GAME STATE
# =========================
score = 0
high_score = 0

running = True
game_over = False

# =========================
# GAME LOOP
# =========================
while running:

    clock.tick(FPS)

    # =========================
    # EVENT
    # =========================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over:

                if event.key == pygame.K_r:

                    bird = Bird()
                    pipe = Pipe()

                    score = 0
                    ground_x = 0

                    game_over = False

    # =========================
    # UPDATE
    # =========================
    flap = gesture.get_flap()

    if not game_over:

        if flap:
            bird.flap()
            flap_sound.play()

        bird.update()
        pipe.update()

        # Ground bergerak
        ground_x -= ground_speed

        if ground_x <= -WIDTH:
            ground_x = 0

        # Score
        if pipe.x + pipe.width < bird.x and not pipe.passed:

            score += 1

            if score > high_score:
                high_score = score

            pipe.passed = True

    # =========================
    # DRAW
    # =========================
    screen.blit(background, (0, 0))

    # Ground Scroll
    screen.blit(
        ground,
        (ground_x, HEIGHT - GROUND_HEIGHT)
    )

    screen.blit(
        ground,
        (ground_x + WIDTH, HEIGHT - GROUND_HEIGHT)
    )

    # Draw Object
    bird.draw(screen)
    pipe.draw(screen)
    
    # =========================
    # SCORE TEXT
    # =========================
    score_text = font.render(
        f"Score: {score}",
        True,
        BLACK
    )

    high_score_text = font.render(
        f"Best: {high_score}",
        True,
        BLACK
    )

    screen.blit(
        score_text,
        (20, 20)
    )

    screen.blit(
        high_score_text,
        (20, 60)
    )
    

    # =========================
    # COLLISION
    # =========================
    if not game_over:

        bird_rect = bird.get_rect()

        top_pipe = pipe.get_top_rect()
        bottom_pipe = pipe.get_bottom_rect()

        # Pipa Atas
        if bird_rect.colliderect(top_pipe):

            hit_sound.play()
            game_over = True

        # Pipa Bawah
        elif bird_rect.colliderect(bottom_pipe):

            hit_sound.play()
            game_over = True

        # Tanah
        elif bird.y > HEIGHT - GROUND_HEIGHT:

            hit_sound.play()
            game_over = True

        # Keluar layar atas
        elif bird.y < 0:

            game_over = True

    # =========================
    # RESTART GESTURE
    # =========================
    if game_over:

        restart_gesture = gesture.get_restart()

        if restart_gesture:

            bird = Bird()
            pipe = Pipe()

            score = 0
            ground_x = 0

            game_over = False

    # =========================
    # GAME OVER SCREEN
    # =========================
    if game_over:

        game_over_text = font.render(
            "GAME OVER",
            True,
            BLACK
        )

        final_score_text = font.render(
            f"Final Score: {score}",
            True,
            BLACK
        )

        best_score_text = font.render(
            f"Best Score: {high_score}",
            True,
            BLACK
        )

        # restart_text = font.render(
        #     "Press R to Restart",
        #     True,
        #     BLACK
        # )

        game_over_rect = game_over_text.get_rect(
            center=(WIDTH // 2, 220)
        )

        final_score_rect = final_score_text.get_rect(
            center=(WIDTH // 2, 280)
        )

        best_score_rect = best_score_text.get_rect(
            center=(WIDTH // 2, 330)
        )

        # restart_rect = restart_text.get_rect(
        #     center=(WIDTH // 2, 390)
        # )

        screen.blit(
            game_over_text,
            game_over_rect
        )

        screen.blit(
            final_score_text,
            final_score_rect
        )

        screen.blit(
            best_score_text,
            best_score_rect
        )

        # screen.blit(
        #     restart_text,
        #     restart_rect
        # )

    pygame.display.flip()
# =========================
# EXIT
# =========================
gesture.release()
pygame.quit()