import math
import pygame

from scene import Scene
from settings import WIDTH, HEIGHT

# (start time in seconds, lines). Blocks stay on screen once revealed.
BLOCKS = [
    (1.0, ["Amongst all the global issues,",
           "civil wars, financial crises, terrorism",
           "a brand new threat appears...",
           "The Battle Cats"]),
    (6.0, ["We found it too hard",
           "to fight back... because...",
           "these Cats... are too cute."]),
]
FADE_IN = 1.2       # seconds for a block to fade in
END_TIME = 12.0     # when the whole intro starts fading out
FADE_OUT = 1.5      # then moves on to the menu


def _build_back_layer():
    """Dark-to-fire gradient plus the big cat with red streaks."""
    surf = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        t = y / HEIGHT
        colour = (int(200 * t ** 2.4), int(70 * t ** 3.8), int(10 * t ** 5))
        pygame.draw.line(surf, colour, (0, y), (WIDTH, y))
    # the big watching cat on the right, with two red streaks under it
    bx, by = int(WIDTH * 0.76), int(HEIGHT * 0.50)
    for dx in (-14, 14):
        pygame.draw.rect(surf, (150, 20, 15), (bx + dx - 4, by - 10, 8, 110))
    _draw_cat(surf, bx, by, 70, (8, 4, 4))
    return surf


def _build_front_layer():
    """Rows of silhouetted cats at the bottom (transparent background)."""
    rng = random.Random(7)
    surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    rows = [  # (baseline y, cat size, brightness, spacing)
        (HEIGHT * 0.80, 60, 38, 55),
        (HEIGHT * 0.88, 80, 22, 70),
        (HEIGHT * 0.98, 105, 8, 95),
    ]
    for base_y, size, bright, spacing in rows:
        x = -20
        while x < WIDTH + 40:
            body = (bright, bright // 2, bright // 3, 255)
            _draw_cat(surf, x + rng.randint(-10, 10), base_y + rng.randint(-6, 6),
                      size * rng.uniform(0.85, 1.1), body)
            x += spacing
    return surf


class IntroScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.time = 0.0
        self.back = _build_back_layer()
        self.front = _build_front_layer()
        self.flames = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        rng = random.Random(3)
        # (x, width, height, phase)
        self.flame_data = [(rng.randint(0, WIDTH), rng.randint(40, 90),
                            rng.randint(80, 200), rng.uniform(0, 6.28))
                           for _ in range(45)]
        self.font = pygame.font.SysFont("arial", 22, bold=True)
        self.skip_btn = ButtonClass((WIDTH - 130, HEIGHT - 70, 105, 48), "Skip",
                                    pygame.font.SysFont("arial", 26, bold=True))
        self.line_cache = {}

    # ---- input -------------------------------------------------------
    def handle_events(self, events):
        for e in events:
            if self.skip_btn.is_clicked(e):
                self.finish()
            elif e.type == pygame.KEYDOWN and e.key in (pygame.K_RETURN, pygame.K_SPACE,
                                                        pygame.K_ESCAPE):
                self.finish()

    def finish(self):
        from menu_scene import MenuScene      # imported here to avoid a circular import
        self.game.change_scene(MenuScene(self.game))

    # ---- update / draw -----------------------------------------------
    def update(self, dt):
        self.time += dt
        if self.time >= END_TIME + FADE_OUT:
            self.finish()

    def _line_surface(self, text):
        if text not in self.line_cache:
            main = self.font.render(text, True, (255, 255, 255))
            shadow = self.font.render(text, True, (0, 0, 0))
            surf = pygame.Surface((main.get_width() + 2, main.get_height() + 2), pygame.SRCALPHA)
            surf.blit(shadow, (2, 2))
            surf.blit(main, (0, 0))
            self.line_cache[text] = surf
        return self.line_cache[text]

    def _draw_flames(self, screen):
        self.flames.fill((0, 0, 0, 0))
        base = HEIGHT * 0.85
        for x, w, h, phase in self.flame_data:
            flicker = 0.75 + 0.25 * math.sin(self.time * 5 + phase)
            tip_x = x + math.sin(self.time * 3 + phase) * 12
            top = base - h * flicker
            pygame.draw.polygon(self.flames, (255, 110, 20, 90),
                                [(x - w // 2, base), (tip_x, top), (x + w // 2, base)])
            pygame.draw.polygon(self.flames, (255, 190, 60, 70),
                                [(x - w // 4, base), (tip_x, top + h * 0.35), (x + w // 4, base)])
        screen.blit(self.flames, (0, 0))

    def draw(self, screen):
        screen.blit(self.back, (0, 0))
        self._draw_flames(screen)
        screen.blit(self.front, (0, 0))

        # whole-screen fade out at the end
        fade_out = 1.0
        if self.time > END_TIME:
            fade_out = max(0.0, 1 - (self.time - END_TIME) / FADE_OUT)

        y = HEIGHT * 0.50
        for start, lines in BLOCKS:
            alpha = max(0.0, min(1.0, (self.time - start) / FADE_IN)) * fade_out
            for line in lines:
                surf = self._line_surface(line)
                surf.set_alpha(int(255 * alpha))
                screen.blit(surf, surf.get_rect(midtop=(WIDTH // 2, y)))
                y += 32
            y += 26     # gap between blocks

        self.skip_btn.draw(screen)

        if self.time > END_TIME:          # black overlay for the fade out
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(int(255 * (1 - fade_out)))
            screen.blit(overlay, (0, 0))
