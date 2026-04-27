import pygame
import sys
import menu_screen
import ttt
import snake
import streetfighter1
import stats_screen
import database

pygame.init()
database.init_db()

screen = pygame.display.set_mode((1366, 768),pygame.FULLSCREEN)
pygame.display.set_caption("Game Library")
clock = pygame.time.Clock()


while True:
    result = menu_screen.run(screen, clock)
  
    if result == "quit":
        break

    elif result == "tic_tac_toe":
        ttt.run(screen, clock)

    elif result == "snake":
        snake.run(screen, clock)

    elif result == "street_fighter":
        #screen1 = pygame.display.set_mode((800, 400))
        streetfighter1.run(screen,clock)
        #screen = pygame.display.set_mode((1000, 600))

    if result == "stats":
        stats_screen.run(screen, clock)

pygame.quit()
sys.exit()