import pygame
pygame.init()

from game import Game


import cProfile
import pstats

def profile_game():
    game = Game()
    profiler = cProfile.Profile()
    profiler.enable()
    game.run()  # Lance le jeu
    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats('cumulative')
    stats.print_stats()

#if __name__ == "__main__":
#    profile_game()

if __name__ == "__main__":
    game = Game()
    game.run()