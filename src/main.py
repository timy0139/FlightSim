import pygame

from game import Game
from menu import Menu

pygame.init()
def main():
    while True:
        menu = Menu()
        action = menu.run()

        if action == "play":
            game = Game()
            game.run()
        elif action == "quit":
            break

if __name__ == "__main__":
    main()