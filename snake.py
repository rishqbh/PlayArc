import pygame
from pygame.locals import *
import random
from pygame import mixer
import database
from button import button
pygame.mixer.init()

def run(screen,clock):


    #Sounds
    pygame.mixer.music.load("snake assets/bgm.mp3")
    pygame.mixer.music.set_volume(0.1)
    pygame.mixer.music.play(-1, 0.0,5000)

    turn_sound = pygame.mixer.Sound("snake assets/woosh.wav")
    turn_sound.set_volume(0.2)
    turn_sound1 = pygame.mixer.Sound("snake assets/woosh1.mp3")
    turn_sound1.set_volume(0.2)

    screen_width = screen.get_width()
    screen_height = screen.get_height()
    cell_size = 10
    top_bar = 50
    sound_on = True
    pause = False

    font = pygame.font.SysFont(None, 40)

    again_rect = Rect(screen_width // 2 - 80, screen_height // 2, 160, 50)

    # Colors
    bg = (255, 200, 150)
    body_inner = (50, 175, 25)
    body_outer = (100, 100, 200)
    food_col = (200, 50, 50)
    blue = (0, 0, 255)
    red = (255, 0, 0)
    WHITE = (255, 255, 255)
    GRID = (50, 50, 50)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    BORDER = (30, 30, 30)
    COLOR = (138,76,245)
    BLACK = (0,0,0)

    def draw_start_screen():
        title_font = pygame.font.SysFont(None, 80)
        sub_font = pygame.font.SysFont(None, 40)
        
        while True:
            screen.fill(bg)
            draw_bar()
            
            # Title
            title = title_font.render("SNAKE", True, body_outer)
            screen.blit(title, (screen_width // 2 - title.get_width() // 2, screen_height // 3))
            
            # Blinking "Press Space" text
            if (pygame.time.get_ticks() // 500) % 2 == 0:  # ✅ blinks every 500ms
                sub = sub_font.render("Press SPACE to Start", True, BLACK)
                screen.blit(sub, (screen_width // 2 - sub.get_width() // 2, screen_height // 2))
            
            # Controls hint
            controls = sub_font.render("Arrow Keys to Move  |  ESC to Menu", True, GRID)
            screen.blit(controls, (screen_width // 2 - controls.get_width() // 2, screen_height // 2 + 60))
            
            pygame.display.update()
            clock.tick(60)
            
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.mixer.music.stop()
                    return "quit"
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.mixer.music.stop()
                        return "menu"
                    if event.key == K_SPACE:
                        return "start" 
                     
    def draw_countdown():
        count_font = pygame.font.SysFont(None, 150)
        
        for i in range(3, 0, -1):  # 3, 2, 1
            screen.fill(bg)
            draw_bar()
            
            # Draw snake and food in background so it's visible
            pygame.draw.rect(screen, food_col, (food[0], food[1], cell_size, cell_size))
            for j, segment in enumerate(snake_pos):
                pygame.draw.rect(screen, body_outer, (segment[0], segment[1], cell_size, cell_size))
                if j == 0:
                    pygame.draw.rect(screen, RED, (segment[0]+1, segment[1]+1, cell_size-2, cell_size-2))
                else:
                    pygame.draw.rect(screen, body_inner, (segment[0]+1, segment[1]+1, cell_size-2, cell_size-2))
            
            # Big countdown number
            num = count_font.render(str(i), True, COLOR)
            screen.blit(num, (screen_width // 2 - num.get_width() // 2,
                            screen_height // 2 - num.get_height() // 2))
            
            pygame.display.update()
            pygame.time.delay(1000) 
            
            for event in pygame.event.get():
                if event.type == QUIT:
                    return "quit"
        
        # "GO!" flash
        screen.fill(bg)
        draw_bar()
        go = count_font.render("GO!", True, GREEN)
        screen.blit(go, (screen_width // 2 - go.get_width() // 2,
                        screen_height // 2 - go.get_height() // 2))
        pygame.display.update()
        pygame.time.delay(600)  

    def pause_fun():
        nonlocal sound_on
        pause_img = pygame.image.load("snake assets/pause.png")
        scaled_pause = pygame.transform.scale(pause_img,(50,50))
        screen.blit(scaled_pause,(screen_width // 2 - 20 ,0))
        if pause == True:
            game_pause = "GAME PAUSED"
            draw_font(game_pause,font,BLACK,screen_width // 2 - 100, screen_height //2)


    def reset_game():
        start_x = (screen_width // 2 // cell_size) * cell_size
        start_y = (screen_height // 2 // cell_size) * cell_size

        snake = [
            [start_x, start_y],
            [start_x, start_y + cell_size],
            [start_x, start_y + cell_size * 2]
        ]
        direction = 1
        score = 0
        return snake, direction, score

    def spawn_food(snake):
        while True:
            food = [
                cell_size * random.randint(0, (screen_width // cell_size) - 1),
                cell_size * random.randint(top_bar // cell_size, (screen_height // cell_size) - 1)
            ]
            if food not in snake:
                return food

    def check_game_over(snake):
        head = snake[0]
        game_over = False

        # Self collision
        if head in snake[1:]:
            return True

        # Wall collision
        if head[0] < 0 or head[0] >= screen_width or \
        head[1] < top_bar or head[1] >= screen_height:
            return True
        
        return False

    def draw_game_over(score):
        over_img = font.render("Game Over!", True, blue)
        #pygame.draw.rect(screen, red, (screen_width // 2 - 100, screen_height // 2 - 70, 200, 50))
        screen.blit(over_img, (screen_width // 2 - 80, screen_height // 2 - 60))

        again_img = font.render("Play Again?", True, blue)
        #pygame.draw.rect(screen, red, again_rect)
        screen.blit(again_img, (screen_width // 2 - 75, screen_height // 2 + 10))

        score_img = font.render(f"Final Score: {score}", True, blue)
        screen.blit(score_img, (screen_width // 2 - 100, screen_height // 2 - 120))

    snake_pos, direction, score = reset_game()
    food = spawn_food(snake_pos)

    def draw_font(text,font,text_col,x,y): 
        img = font.render(text,True,text_col)
        screen.blit(img,(x,y))
    
    def draw_bar():
        nonlocal sound_on
        pygame.draw.rect(screen, (128,128,128), (0, 0, screen_width, top_bar))
        sfx_col = (0, 255, 100)
        sfx_rect = pygame.Rect(screen_width - 90, 10, 80, 30)
        #pygame.draw.rect(screen, sfx_col, sfx_rect)
        sfx_text = font.render("SFX", True, (0, 0, 0))
        screen.blit(sfx_text, (screen_width - 80, 15))
        if not sound_on:
            pygame.draw.line(screen, BLACK, (screen_width - 90, 10), (screen_width - 10, 40), 2)
        return sfx_rect

    clock = pygame.time.Clock()
    game_over = False
    run = True

    result = draw_start_screen()
    if result in ("quit","menu"):
        return result
    
    draw_countdown()

    while run:
        screen.fill(bg)
        sfx_rect = draw_bar()
        pause_rect = pygame.Rect(screen_width // 2 - 20,0,50,50)
        #pygame.draw.rect(screen,GREEN,pause_rect)
        pause_fun()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.mixer.music.stop()
                return "menu"
            if event.type == KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.stop()
                    return "menu"
            

            if event.type == MOUSEBUTTONDOWN:
                if sfx_rect.collidepoint(event.pos):  # ✅ handle sfx toggle
                    sound_on = not sound_on
                    if sound_on:
                        pygame.mixer.music.unpause()
                    else:
                        pygame.mixer.music.pause()

            if event.type == KEYDOWN and not game_over:    
                if event.key == K_UP and direction != 3:
                    turn_sound.play()
                    direction = 1
                if event.key == K_RIGHT and direction != 4:
                    turn_sound1.play()
                    direction = 2
                if event.key == K_DOWN and direction != 1:
                    turn_sound.play()
                    direction = 3
                if event.key == K_LEFT and direction != 2:
                    turn_sound1.play()
                    direction = 4

            if event.type == MOUSEBUTTONDOWN:
                if game_over:
                    if again_rect.collidepoint(event.pos):
                        snake_pos, direction, score = reset_game()
                        food = spawn_food(snake_pos)
                        game_over = False
                        draw_countdown()
                if pause_rect.collidepoint(event.pos):
                    pause = not pause
             

        if not game_over and not pause:
            # Create new head
            new_head = list(snake_pos[0])

            if direction == 1:  # Up
                new_head[1] -= cell_size
            elif direction == 2:  # Right
                new_head[0] += cell_size
            elif direction == 3:  # Down
                new_head[1] += cell_size
            elif direction == 4:  # Left
                new_head[0] -= cell_size

            snake_pos.insert(0, new_head)

            # Check food collision
            if new_head == food:
                score += 1
                food = spawn_food(snake_pos)
            else:
                snake_pos.pop()

            game_over = check_game_over(snake_pos)

            if game_over:
                database.save_match("SNAKE", "Player", score )
        

        # Draw food
        pygame.draw.rect(screen, food_col, (food[0], food[1], cell_size, cell_size))

        # Draw snake
        for i, segment in enumerate(snake_pos):
            pygame.draw.rect(screen, body_outer, (segment[0], segment[1], cell_size, cell_size))
            if i == 0:
                pygame.draw.rect(screen, (255, 0, 0),
                                (segment[0] + 1, segment[1] + 1, cell_size - 2, cell_size - 2))
            else:
                pygame.draw.rect(screen, body_inner,
                                (segment[0] + 1, segment[1] + 1, cell_size - 2, cell_size - 2))

        if game_over:
             draw_game_over(score)
        # Draw score
        score_img = font.render("Score: " + str(score), True, blue)
        screen.blit(score_img, (10, 10))


        pygame.display.update()
        clock.tick(15)
  