class Scene:
    # Base class for every screen. GameClass only talks to this interface.
    def __init__(self, game):
        self.game = game

    def handle_events(self, events):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        pass
