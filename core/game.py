import pygame

from core.map_controller import MapController

class Game:
    def __init__(self):
        self.screen_size = (1024, 768)
        self.screen = pygame.display.set_mode(self.screen_size)
        self.clock = pygame.time.Clock()

        self.map = MapController(seed=2893443)

    def main(self):

        for x in range(self.screen_size[0] // self.map.tile_size):
            for y in range(self.screen_size[1] // self.map.tile_size):
                self.map.generate_world_tile((x, y))

        while True:

            pygame.display.update()
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            self.screen.fill((0, 0, 0))
            for tile in self.map.tiles:
                tile.draw(self.screen)