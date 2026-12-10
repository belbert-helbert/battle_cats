import os
import random
import pygame
from scene import Scene
import math
from ui import ButtonClass
from settings import WIDTH, HEIGHT
from graphic2 import *
from main_menu_scene import MainMenuScene

BLACK_TIME = 2.0          # plain black screen
BIG_WORD = "PONOS"        # the big word that appears in the middle of the screen 
WORD_FADE_IN = 1.5
WORD_HOLD = 1.5
BG_FADE_IN = 1.5          # word fades out while the background fades in
SCROLL_SPEED = 55         # pixels per second
END_FADE = 1.5            # fade to black before the menu

# Intro text blocks for the scrolling text. Each block is a list of lines.
TEXT_BLOCKS = [
    ["Amongst all the global issues,",
     "civil wars, financial crises, terrorism",
     "a brand new threat appears...",
     "The Battle Cats"],
    ["We found it too hard",
     "to fight back... because...",
     "these Cats... are too cute."],
    ["We are powerless to their reign.",
     "We cannot stop their legion."],
    ["Come to think of it", 
     "Cats have already invaded the internet too.",
     "We have the best information technology systems",
     "and use them to look at Cats."] ,
    ["To be fair, ", 
     " \"The Battle Cats\" aren't so bad. ",
     "I mean, nobody can resist a cute cat.",],
    ["Go Battle Cats!"]
]

# Function to load the background image, with a fallback if the image is missing.
def load_background(type): 
    if type.lower() == "intro":
        try:
            background = pygame.image.load("intro_background.png").convert()
        except FileNotFoundError:
            # Fallback if the image is missing from the directory
            background = pygame.Surface((WIDTH, HEIGHT))
            background.fill((30, 30, 30))
        return pygame.transform.scale(background, (WIDTH, HEIGHT))

# IntroScene class that manages the intro sequence, including the big word, background fade, scrolling text, and skip button.
class IntroScene(Scene):
    def __init__(self, game):
        # Initialize the IntroScene with the game instance and set up all necessary elements for the intro sequence.
        super().__init__(game)
        self.game = game
        
        # State machine and timing
        self.state = "BLACK_TIME"
        self.timer = 0.0
        self.last_ticks = pygame.time.get_ticks()
        
        # Big Word Setup
        self.logo_font = pygame.font.Font(None, 250)
        self.logo_surf = self.logo_font.render(BIG_WORD, True, (255, 165, 0))
        self.logo_rect = self.logo_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        self.logo_alpha = 0
        
        # Background Setup
        self.bg_surf = load_background("intro")
        self.bg_alpha = 0
        
        # Scrolling Text Setup
        self.lore_font = pygame.font.Font(None, 40)
        self.text_data = [] # Stores surface, relative_y_position

        #initailization
        line_spacing = 50
        block_spacing = 100
        current_rel_y = 0

        # Pre-render all text lines and calculate their relative positions for scrolling.
        for block in TEXT_BLOCKS:
            for line in block:
                surf = self.lore_font.render(line, True, (255, 255, 255))
                self.text_data.append((surf, current_rel_y))
                current_rel_y += line_spacing
            current_rel_y += block_spacing

        # Store the total height of all text for scrolling calculations.
        self.total_scroll_height = current_rel_y
        self.scroll_y = HEIGHT + 50 # Start slightly below the screen
        
        # Final Fade Setup
        self.fade_surf = pygame.Surface((WIDTH, HEIGHT))
        self.fade_surf.fill((0, 0, 0))
        self.fade_alpha = 0

        #button
        skip_image = pygame.image.load("skip_button.png").convert_alpha()
        self.skip_button = ButtonClass(WIDTH - 200, HEIGHT - 100, skip_image, "skip")

    # Handles events for the current scene, including checking if the skip button was clicked to transition to the end fade state.
    def handle_events(self, events):
        if self.state == "SCROLL":
            if self.skip_button.update(events):
                self.state = "END_FADE"
                self.timer = 0.0
    
    # Updates the scene based on the current state, managing transitions between black screen, word fade-in, background fade-in, scrolling text, and end fade.
    def update(self, dt):
        # Calculate delta time in seconds
        current_ticks = pygame.time.get_ticks()
        dt = (current_ticks - self.last_ticks) / 1000.0
        self.last_ticks = current_ticks

        #accumulate timer
        self.timer += dt

        #check progression of the scene
        if self.state == "BLACK_TIME":
            if self.timer >= BLACK_TIME:
                self.state = "WORD_FADE_IN"
                self.timer = 0.0
                
        elif self.state == "WORD_FADE_IN":
            self.logo_alpha = min(255, int((self.timer / WORD_FADE_IN) * 255))
            if self.timer >= WORD_FADE_IN:
                self.state = "WORD_HOLD"
                self.timer = 0.0
                self.logo_alpha = 255
                
        elif self.state == "WORD_HOLD":
            if self.timer >= WORD_HOLD:
                self.state = "BG_FADE_IN"
                self.timer = 0.0
                
        elif self.state == "BG_FADE_IN":
            progress = self.timer / BG_FADE_IN
            self.bg_alpha = min(255, int(progress * 255))
            self.logo_alpha = max(0, 255 - int(progress * 255))
            if self.timer >= BG_FADE_IN:
                self.state = "SCROLL"
                self.timer = 0.0
                self.bg_alpha = 255
                self.logo_alpha = 0
                
        elif self.state == "SCROLL":
            mouse_pressed = pygame.mouse.get_pressed()
            if mouse_pressed[0]:  
                current_scroll_speed = SCROLL_SPEED * 2  # 2x faster when held
            else:
                current_scroll_speed = SCROLL_SPEED
                
            self.scroll_y -= current_scroll_speed * dt
            
            # If the last line is off the top of the screen, start the fade
            if self.scroll_y + self.total_scroll_height < 0:
                self.state = "END_FADE"
                self.timer = 0.0
            
                
        elif self.state == "END_FADE":
            self.fade_alpha = min(255, int((self.timer / END_FADE) * 255))
            if self.timer >= END_FADE:
                # Transition to the main menu here
                self.game.change_scene(MainMenuScene(self.game))
                pass 

    def draw(self, surface):
        # Base background
        surface.fill((0, 0, 0))
        
        if self.state in ["WORD_FADE_IN", "WORD_HOLD"]:
            self.logo_surf.set_alpha(self.logo_alpha)
            surface.blit(self.logo_surf, self.logo_rect)
            
        elif self.state == "BG_FADE_IN":
            self.bg_surf.set_alpha(self.bg_alpha)
            surface.blit(self.bg_surf, (0, 0))
            
            self.logo_surf.set_alpha(self.logo_alpha)
            surface.blit(self.logo_surf, self.logo_rect)
            
        elif self.state in ["SCROLL", "END_FADE"]:
            # Draw fully visible background
            surface.blit(self.bg_surf, (0, 0))
            
            # Draw text lines
            for surf, rel_y in self.text_data:
                y_pos = self.scroll_y + rel_y
                # Only draw if the line is vertically on screen (optimization)
                if -100 < y_pos < HEIGHT + 100:
                    rect = surf.get_rect(center=(WIDTH // 2, int(y_pos)))
                    surface.blit(surf, rect)
            
        # Draw the skip button during SCROLL and END_FADE
        if self.state in ["SCROLL", "END_FADE"]:
            self.skip_button.draw(surface)

        # Apply fade out overlay at the very end
        if self.state == "END_FADE":
            self.fade_surf.set_alpha(self.fade_alpha)
            surface.blit(self.fade_surf, (0, 0))
