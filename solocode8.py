import pygame
import random


class Raindrop:
    __slots__ = ("x", "y", "radius")

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 1

    def draw(self, window):
        pygame.draw.circle(window, (0, 0, 255), (self.x, self.y), self.radius)

    def update(self):
        self.radius += 1


class RaindropsManager:
    RAIN_RATE = 300      # starting speed (milliseconds)
    MAX_RADIUS = 40
    MIN_RAIN_RATE = 50   # fastest limit

    def __init__(self, width=800, height=600):
        pygame.init()
        self.width = width
        self.height = height
        self.window = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Raindrops on Glass")
        self.clock = pygame.time.Clock()
        self.running = True
        self.raindrops = []
        self.last_drop_time = pygame.time.get_ticks()

    def add_raindrop(self):
        x = random.randint(0, self.width)
        y = random.randint(0, self.height)
        self.raindrops.append(Raindrop(x, y))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        current_time = pygame.time.get_ticks()

        # Add multiple raindrops across screen
        if current_time - self.last_drop_time >= self.RAIN_RATE:
            for _ in range(3):  # spawn multiple at once
                self.add_raindrop()
            self.last_drop_time = current_time

            # Gradually increase speed (decrease delay)
            if self.RAIN_RATE > self.MIN_RAIN_RATE:
                self.RAIN_RATE -= 5

        for raindrop in self.raindrops[:]:
            raindrop.update()
            if raindrop.radius > self.MAX_RADIUS:
                self.raindrops.remove(raindrop)

    def draw(self):
        self.window.fill((230, 230, 230))

        for raindrop in self.raindrops:
            raindrop.draw(self.window)

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

        pygame.quit()


if __name__ == "__main__":
    manager = RaindropsManager()
    manager.run()