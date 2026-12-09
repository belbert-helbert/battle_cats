import math
import pygame

pygame.init()
screen = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()

# --- Load and slice the sheet (1 column, 4 rows) ---
sheet = pygame.image.load("death_animations.png").convert_alpha()
FRAMES = 4
frame_w = sheet.get_width()
frame_h = sheet.get_height() // FRAMES

frames = []
for i in range(FRAMES):
    frame = sheet.subsurface((0, i * frame_h, frame_w, frame_h)).copy()
    frame = pygame.transform.scale(frame, (frame_w * 3, frame_h * 3))  # nearest-neighbor, keeps pixels sharp
    frames.append(frame)


class DeathSpirit:
    def __init__(self, x, y):
        self.start_x = x
        self.x = x
        self.y = y
        self.frame_index = 0
        self.frame_timer = 0
        self.frame_delay = 120      # ms per frame
        self.age = 0                # ms since spawn
        self.lifetime = 2000        # ms until fully faded
        self.alive = True

    def update(self, dt):
        self.age += dt

        # Flap: advance frames on a timer
        self.frame_timer += dt
        if self.frame_timer >= self.frame_delay:
            self.frame_timer = 0
            self.frame_index = (self.frame_index + 1) % FRAMES

        # Rise and sway
        self.y -= 0.04 * dt
        self.x = self.start_x + math.sin(self.age / 250) * 8

        if self.age >= self.lifetime:
            self.alive = False

    def draw(self, surface):
        image = frames[self.frame_index].copy()
        alpha = max(0, 255 * (1 - self.age / self.lifetime))   # fade out
        image.set_alpha(int(alpha))
        rect = image.get_rect(center=(self.x, self.y))
        surface.blit(image, rect)


spirits = []

running = True
while running:
    dt = clock.tick(60)   # milliseconds since last frame

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            spirits.append(DeathSpirit(*event.pos))   # click to spawn a spirit

    for s in spirits:
        s.update(dt)
    spirits = [s for s in spirits if s.alive]         # remove finished animations

    screen.fill((30, 30, 40))
    for s in spirits:
        s.draw(screen)
    pygame.display.flip()

pygame.quit()
