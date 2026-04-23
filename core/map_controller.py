from core.base_sprite import BaseSprite
from core.generator import WorldGenerator
from core.blocks import BLOCKS

class MapController:
    tile_size = 16

    def __init__(self, seed: int=0):
        self.tiles: list[BaseSprite] = []
        self.generator = WorldGenerator(seed=seed)

    def generate_world_tile(self, coordinates: tuple[int, int]):
        new_tile_noised = self.generator.get_block(coordinates=coordinates)
        new_tile_texture = None

        if -1.0 <= new_tile_noised < 0:
            new_tile_texture = "water"
        elif 0 <= new_tile_noised < 0.55:
            new_tile_texture = "grass"
        elif 0.55 <= new_tile_noised <= 1.0:
            new_tile_texture = "stone"

        self.tiles.append(
            BaseSprite(
                img=BLOCKS[new_tile_texture],
                coordinates=(coordinates[0] * self.tile_size, coordinates[1] * self.tile_size),
                size=(self.tile_size, self.tile_size),
            )
        )