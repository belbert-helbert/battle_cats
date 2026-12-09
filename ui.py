import pygame

class ButtonClass:
    def __init__(self, x, y, image, button_type):
        self.button_type = button_type
        
        # Base image
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))
        
        # Create a dimmed version automatically for the hover state
        self.hover_image = self.image.copy()
        dim_overlay = pygame.Surface(self.hover_image.get_size()).convert_alpha()
        dim_overlay.fill((0, 0, 0, 80))  # Black overlay with 80/255 transparency
        self.hover_image.blit(dim_overlay, (0, 0))
        
        self.is_hovered = False

    def update(self, events):
        """
        Updates the button state and checks for clicks. 
        Returns True if the button was clicked this frame.
        """
        mouse_pos = pygame.mouse.get_pos()
        self.is_hovered = self.rect.collidepoint(mouse_pos)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.is_hovered:
                    return True

        return False

    def draw(self, surface):
        """Renders the image or the dimmed image to the screen."""
        if self.is_hovered:
            surface.blit(self.hover_image, self.rect.topleft)
        else:
            surface.blit(self.image, self.rect.topleft)
