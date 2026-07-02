import pygame
from src.settings import *
from src.model import Map, Player
from src.view import View
from src.controller import Controller

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Cartoon Doom Prototype")

    model_map = Map()
    player = Player()
    view = View(screen)
    controller = Controller(player, view)

    # Pass world map to controller/view as needed
    controller.model.world_map = model_map.world_map

    controller.run()
    pygame.quit()

if __name__ == '__main__':
    main()
