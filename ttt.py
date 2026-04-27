import pygame
import database
from pygame import mixer

pygame.mixer.init()

def run(screen, clock):
    S_WIDTH = screen.get_width()
    S_HEIGHT = screen.get_height()

    # ----- CONFIG -----
    BOARD_SIZE = int(min(S_WIDTH,S_HEIGHT * 0.80))
    CELL_SIZE = BOARD_SIZE // 3

    BOARD_OFFSET_X = (S_WIDTH - BOARD_SIZE) // 2
    BOARD_OFFSET_Y = (S_HEIGHT - BOARD_SIZE) // 2
    LEFT_PANEL_X = S_WIDTH * 0.03
    RIGHT_PANEL_X = S_WIDTH * 0.85

    line_width = 7
    font = pygame.font.SysFont(None, 50)
    font1 = pygame.font.SysFont(None, 80)
    font2 = pygame.font.SysFont(None, 60)


    #Sounds
    pygame.mixer.music.load("ttt assets/bgm.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1, 0.0)

    click_sound = pygame.mixer.Sound("ttt assets/click.wav")
    click_sound.set_volume(0.5)    
    
    # Colors
    WHITE = (255, 255, 255)
    GRID = (50, 50, 50)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    BORDER = (30, 30, 30)
    COLOR = (138,76,245)
    BLACK = (0,0,0)
    # ----- GAME STATE -----
    player = 1
    winner = 0
    game_over = False
    clicked = False
    score_x = 0
    score_o = 0
    sound_on = True

    markers = [[0 for _ in range(3)] for _ in range(3)]

    # ----- FUNCTIONS -----

    def draw_grid():
        screen.fill(WHITE)
        
        border_thickness = 5
        pygame.draw.rect(
            screen, BORDER,
            (BOARD_OFFSET_X - border_thickness,
             BOARD_OFFSET_Y - border_thickness,
             BOARD_SIZE + border_thickness * 2,
             BOARD_SIZE + border_thickness * 2),
            border_thickness
        )


        for x in range(1, 3):
            pygame.draw.line(
                screen, GRID,
                (BOARD_OFFSET_X, BOARD_OFFSET_Y + x * CELL_SIZE),
                (BOARD_OFFSET_X + BOARD_SIZE, BOARD_OFFSET_Y + x * CELL_SIZE),
                line_width
            )
            pygame.draw.line(
                screen, GRID,
                (BOARD_OFFSET_X + x * CELL_SIZE, BOARD_OFFSET_Y),
                (BOARD_OFFSET_X + x * CELL_SIZE, BOARD_OFFSET_Y + BOARD_SIZE),
                line_width
            )

    def draw_markers():
        for x in range(3):
            for y in range(3):

                start_x = BOARD_OFFSET_X + x * CELL_SIZE
                start_y = BOARD_OFFSET_Y + y * CELL_SIZE

                if markers[x][y] == 1:
                    pygame.draw.line(screen, RED,
                                     (start_x + 30, start_y + 30),
                                     (start_x + CELL_SIZE - 30, start_y + CELL_SIZE - 30),
                                     line_width)
                    pygame.draw.line(screen, RED,
                                     (start_x + CELL_SIZE - 30, start_y + 30),
                                     (start_x + 30, start_y + CELL_SIZE - 30),
                                     line_width)

                if markers[x][y] == -1:
                    pygame.draw.circle(screen, GREEN,
                                       (start_x + CELL_SIZE // 2,
                                        start_y + CELL_SIZE // 2),
                                       CELL_SIZE // 2 - 30,
                                       line_width)

    def check_win():
        nonlocal winner, game_over,score_x,score_o

        # Rows & Columns
        for i in range(3):
            if sum(markers[i]) == 3:
                winner, game_over = 1, True
            if sum(markers[i]) == -3:
                winner, game_over = 2, True

            if markers[0][i] + markers[1][i] + markers[2][i] == 3:
                winner, game_over = 1, True
            if markers[0][i] + markers[1][i] + markers[2][i] == -3:
                winner, game_over = 2, True

        # Diagonals
        if markers[0][0] + markers[1][1] + markers[2][2] == 3:
            winner, game_over = 1, True
        if markers[0][0] + markers[1][1] + markers[2][2] == -3:
            winner, game_over = 2, True

        if markers[0][2] + markers[1][1] + markers[2][0] == 3:
            winner, game_over = 1, True
        if markers[0][2] + markers[1][1] + markers[2][0] == -3:
            winner, game_over = 2, True

        # Tie
        if not game_over:
            if all(markers[x][y] != 0 for x in range(3) for y in range(3)):
                winner, game_over = 0, True
        if game_over:
            if winner == 1:
                score_x += 1
            elif winner == 2:
                score_o += 1
        
        

        # SAVE RESULT IN DATABASE
        if game_over:
            if winner == 1:
                database.save_match("Tic Tac Toe", "Player 1", "Win")
            elif winner == 2:
                database.save_match("Tic Tac Toe", "Player 2", "Win")
            else:
                database.save_match("Tic Tac Toe", "Draw", "Draw")
        
                

    def draw_game_over():
        if winner != 0:
            text = f"Player {winner} Won!"
        else:
            text = "Draw!"

        text_img = font.render(text, True, BLUE)
        text_rect = text_img.get_rect(center=(S_WIDTH // 2 , S_HEIGHT // 2 - 40))

        #pygame.draw.rect(screen, COLOR,
         #                (text_rect.x - 15, text_rect.y - 15,
          #                text_rect.width + 30, text_rect.height + 30))

        screen.blit(text_img, text_rect)

        # Restart Button
        restart_img = font.render("Play Again?", True, BLUE)
        restart_rect = restart_img.get_rect(center=(S_WIDTH // 2, S_HEIGHT // 2 + 40))

        button_rect = pygame.Rect(
            restart_rect.x - 15,
            restart_rect.y - 15,
            restart_rect.width + 30,
            restart_rect.height + 30
        )

        #pygame.draw.rect(screen, COLOR, button_rect)
        screen.blit(restart_img, restart_rect)

        return button_rect

    def draw_font(text,font,text_col,x,y):
        img = font.render(text,True,text_col)
        screen.blit(img,(x,y))

    def turn(score_x,score_o):
        
        X = "X"
        O = "O"
        draw_font(X,font1,GREEN,LEFT_PANEL_X, S_HEIGHT * 0.03)
        draw_font(O,font1,RED,LEFT_PANEL_X + 80, S_HEIGHT * 0.03)

        box_y = int(S_HEIGHT * 0.13)
        box_size = int(S_WIDTH * 0.05)

        pygame.draw.rect(screen, BLACK, (LEFT_PANEL_X - 2,       box_y - 2, box_size + 4, box_size + 4))
        pygame.draw.rect(screen, WHITE, (LEFT_PANEL_X,           box_y,     box_size,     box_size))
        pygame.draw.rect(screen, BLACK, (LEFT_PANEL_X + 80 - 2,  box_y - 2, box_size + 4, box_size + 4))
        pygame.draw.rect(screen, WHITE, (LEFT_PANEL_X + 80,      box_y,     box_size,     box_size))
       
        if player == 1:
             pygame.draw.rect(screen, BLUE, (LEFT_PANEL_X,      box_y, box_size, box_size))
        else:
             pygame.draw.rect(screen, BLUE, (LEFT_PANEL_X + 80, box_y, box_size, box_size))

        draw_font("SCORE", font2, BLACK, LEFT_PANEL_X, S_HEIGHT * 0.30)
        draw_font(X,       font1, GREEN, LEFT_PANEL_X, S_HEIGHT * 0.38)
        draw_font(O,       font1, RED,   LEFT_PANEL_X, S_HEIGHT * 0.50)
        draw_font(str(score_x), font1, BLACK, LEFT_PANEL_X + 80, S_HEIGHT * 0.38)
        draw_font(str(score_o), font1, BLACK, LEFT_PANEL_X + 80, S_HEIGHT * 0.50)

        draw_font("MENU", font2, BLACK, RIGHT_PANEL_X, S_HEIGHT * 0.06)

    def sound_toggle():
            draw_font("SFX", font2, BLACK, RIGHT_PANEL_X, S_HEIGHT * 0.14)
            if not sound_on:
                pygame.draw.line(screen, BLACK,
                                (RIGHT_PANEL_X, S_HEIGHT * 0.14),
                                (RIGHT_PANEL_X + 80, S_HEIGHT * 0.14 + 34), 3)
            
    # ----- GAME LOOP -----
    while True:

        draw_grid()
        draw_markers()
        sfx_rect  = pygame.Rect(RIGHT_PANEL_X, S_HEIGHT * 0.14,  80, 35)
        #pygame.draw.rect(screen,GREEN,sfx_rect)
    
        menu_rect = pygame.Rect(RIGHT_PANEL_X, S_HEIGHT * 0.06, 120, 40)
        #pygame.draw.rect(screen,GREEN,menu_rect)
        turn(score_x,score_o)
        sound_toggle()
        
        if game_over:
            reset_button = draw_game_over()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                return "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.stop()
                    return "menu"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if menu_rect.collidepoint(event.pos):
                    pygame.mixer.music.stop()
                    return "menu"
                if sfx_rect.collidepoint(event.pos):  
                    sound_on = not sound_on               
                    if sound_on:
                            pygame.mixer.music.unpause()
                    else:
                            pygame.mixer.music.pause()

            if not game_over:

                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()

                    # Check click inside board only
                    if (BOARD_OFFSET_X <= pos[0] <= BOARD_OFFSET_X + BOARD_SIZE and
                        BOARD_OFFSET_Y <= pos[1] <= BOARD_OFFSET_Y + BOARD_SIZE):

                        cell_x = (pos[0] - BOARD_OFFSET_X) // CELL_SIZE
                        cell_y = (pos[1] - BOARD_OFFSET_Y) // CELL_SIZE

                        if markers[cell_x][cell_y] == 0:
                            markers[cell_x][cell_y] = player
                            player *= -1
                            if sound_on:
                                 click_sound.play()
                            check_win()

            else:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if reset_button.collidepoint(event.pos):
                        markers = [[0 for _ in range(3)] for _ in range(3)]
                        player = 1
                        winner = 0
                        game_over = False

        pygame.display.update()
        clock.tick(60)