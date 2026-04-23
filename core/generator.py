import numpy as np
import matplotlib.pyplot as plt
from perlin_noise import PerlinNoise

class WorldGenerator:
    def __init__(self, seed: int = 0):
        self.generator = None

        self.new_generator(seed)

    def new_generator(self, seed: int = 0):
        self.generator = PerlinNoise(octaves=4, seed=seed)

    def get_block(self, coordinates: tuple[int, int]):
        n = [coordinates[0] / 50, coordinates[1] / 50]
        return self.generator(n)

    def draw_plot(self, world_size: tuple[int, int]):
        pic = np.zeros((world_size[0], world_size[1]))

        for x in range(world_size[0]):
            for y in range(world_size[1]):
                pic[x][y] = self.get_block((x, y))

        plt.imshow(pic, cmap='terrain')
        plt.show()

if __name__ == "__main__":
    world = WorldGenerator(seed=4535)
    world.draw_plot(world_size=(4096, 4096))

