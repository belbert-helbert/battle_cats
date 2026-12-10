# import stuff
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE
from intro_scene import IntroScene

# GameClass is the main game class that handles the game loop and scene management.
class GameClass:
    # Initializes the game, sets up the display, and starts with the IntroScene.
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_scene = IntroScene(self)      # runs every time the game starts

    # Changes the current scene to a new scene.
    def change_scene(self, new_scene):
        self.current_scene = new_scene

    # The main game loop that handles events, updates, and rendering.
    def run(self):
        while self.running:
            #set the delta time for the current frame
            dt = self.clock.tick(FPS) / 1000

            # Handle events, update the current scene, and draw the current scene.
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    self.running = False
            self.current_scene.handle_events(events)
            self.current_scene.update(dt)
            self.current_scene.draw(self.screen)

            # Update the display and maintain the frame rate.
            pygame.display.flip()
        pygame.quit()
