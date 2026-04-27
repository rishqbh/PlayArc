import pygame 
import fightclass1
from button import button 
import database
from pygame import mixer


mixer.init()
def run(screen, clock):
    pygame.event.clear()
    pygame.mixer.music.stop()
    pygame.mixer.music.load("music/bgm.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1, 0.0, 5000)

    s_width  = screen.get_width()   
    s_height = screen.get_height()  

    cx = s_width  // 2          
    cy = s_height // 2          
    # Game variables 
    clock      = pygame.time.Clock()
    score      = [0, 0]          # [P1, P2]
    Round_over = False
    pause      = False

    #Intro countdown 
    intro_count       = 3
    last_count_update = pygame.time.get_ticks()

    # Colors 
    blue   = (0,   0,   200)
    yellow = (255, 255,   0)
    red    = (255,   0,   0)
    white  = (255, 255, 255)

    sword_fx = pygame.mixer.Sound("music/sword (1).wav")
    sword_fx.set_volume(0.2)
    magic_fx = pygame.mixer.Sound("music/sword (2).wav")
    magic_fx.set_volume(0.5)

    bg_image = pygame.image.load("image/bg3.jpg").convert_alpha()
    def draw_bg():
        scaled_bg = pygame.transform.scale(bg_image, (s_width, s_height))
        screen.blit(scaled_bg, (0, 0))

    
    warrior_sheet = pygame.image.load(r"images\warrior\Sprites\warrior.png").convert_alpha()
    wizard_sheet  = pygame.image.load(r"images\wizard\Sprites\wizard.png").convert_alpha()

    warrior_size   = 162
    warrior_scale  = 4
    warrior_offset = [70, 42]
    warrior_DATA   = [warrior_size, warrior_scale, warrior_offset]

    wizard_size   = 250
    wizard_scale  = 3.5
    wizard_offset = [112, 100]
    wizard_DATA   = [wizard_size, wizard_scale, wizard_offset]

    warrior_steps = [10, 8, 1, 7, 7, 3, 7]
    wizard_steps  = [8,  8, 1, 8, 8, 3, 7]

    count_font = pygame.font.Font("images/turok.ttf", 90)   # big countdown / round-over
    reset_font = pygame.font.Font("images/turok.ttf", 75)   # play-again / pause
    score_font = pygame.font.Font("images/turok.ttf", 32)   # score labels
    score_font1 = pygame.font.Font("images/turok.ttf", 60)

    def draw_font(text, font, text_col, x, y):
        img = font.render(text, True, text_col)
        screen.blit(img, (x, y))

    BAR_W      = 400   
    BAR_H      = 28
    BAR_BORDER = 4
    BAR_Y      = 18    

    BAR_P1_X = 40
    BAR_P2_X = s_width - BAR_W - 40   # 1366 - 400 - 40 = 926

    def draw_health(surf, x, y, current_health):
        pygame.draw.rect(surf, white, (x - BAR_BORDER, y - BAR_BORDER,
                                       BAR_W + BAR_BORDER * 2, BAR_H + BAR_BORDER * 2))
        pygame.draw.rect(surf, red,   (x, y, BAR_W, BAR_H))
        pygame.draw.rect(surf, yellow,(x, y, current_health * (BAR_W / 100), BAR_H))

    P1_SPAWN_X = 250
    P2_SPAWN_X = 950
    SPAWN_Y    = 600

    Player1 = fightclass1.Player(1, P1_SPAWN_X, SPAWN_Y, False,
                                 warrior_DATA, warrior_sheet, warrior_steps, sword_fx)
    Player2 = fightclass1.Player(2, P2_SPAWN_X, SPAWN_Y, True,
                                 wizard_DATA,  wizard_sheet,  wizard_steps,  magic_fx)

    
    BTN_W, BTN_H = 380, 80
    btn_cx = cx - BTN_W // 2   # left edge of centred button

    
    while True:
        screen.fill((255, 255, 150))
        draw_bg()

        pause_rect = button.button1(screen,"||",red,count_font,screen.get_width()// 2 - 20 ,screen.get_height() - 700, False)
        quit_rect = pygame.Rect(cx - 150, cy - 70, 300, 70)

        key = pygame.key.get_pressed()
        #pygame.draw.rect(screen,(0,255,0),quit_rect)
        # Clickable overlays
        reset_button = pygame.Rect(btn_cx, cy - 30, BTN_W, BTN_H)
        pause_button = pygame.Rect(btn_cx, cy - 200, BTN_W, BTN_H)
        #pygame.draw.rect(screen,(0,255,0),pause_button)
        #quit_rect = button.button1(screen,"QUIT",red,reset_font,screen.get_width()// 2 - 20 ,screen.get_height() - 700, True)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                return "menu"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if Round_over:
                    if reset_button.collidepoint(event.pos):
                        Round_over  = False
                        intro_count = 4
                        Player1 = fightclass1.Player(1, P1_SPAWN_X, SPAWN_Y, False,
                                                    warrior_DATA, warrior_sheet, warrior_steps, sword_fx)
                        Player2 = fightclass1.Player(2, P2_SPAWN_X, SPAWN_Y, True,
                                                    wizard_DATA,  wizard_sheet,  wizard_steps,  magic_fx)
                if pause:
                    if pause_button.collidepoint(event.pos):
                        pause = not pause
                    if quit_rect.collidepoint(event.pos):
                        pygame.mixer.music.pause()
                        return "menu"    

                if pause_rect.collidepoint(event.pos):
                    pause = not pause


            if event.type == pygame.KEYDOWN:
                if  event.key == pygame.K_p:
                    pause = not pause



        
        draw_health(screen, BAR_P1_X, BAR_Y, Player1.health)
        draw_health(screen, BAR_P2_X, BAR_Y, Player2.health)

        score_P1 = "Warrior [" + str(score[0]) + "]"
        score_P2 = "Wizard ["  + str(score[1]) + "]"
        draw_font(score_P1, score_font, red, BAR_P1_X,      BAR_Y + BAR_H + 8)
        draw_font(score_P2, score_font, red, BAR_P2_X,      BAR_Y + BAR_H + 8)

       
        if not pause:
            Player1.move(s_width, s_height, screen, Player2, Round_over or intro_count > 0)
            Player2.move(s_width, s_height, screen, Player1, Round_over or intro_count > 0)

            if intro_count > 0:
                count_surf = count_font.render(str(intro_count), True, red)
                count_x = cx - count_surf.get_width() // 2
                count_y = cy - s_height // 5
                screen.blit(count_surf, (count_x, count_y))
                if pygame.time.get_ticks() - last_count_update >= 1000:
                    intro_count      -= 1
                    last_count_update = pygame.time.get_ticks()
        else:
           
            pause_surf = reset_font.render("Paused", True, red)
            screen.blit(pause_surf, (cx - pause_surf.get_width() // 2, cy - 200))

            quit_surf = reset_font.render("QUIT", True, red)
            screen.blit(quit_surf, (cx - quit_surf.get_width() // 2, cy - 70))

        Player1.update()
        Player2.update()
        Player1.draw(screen)
        Player2.draw(screen)

       
        if not Round_over:
            if not Player1.alive:
                score[1]         += 1
                Round_over        = True                
                database.save_match("War vs Wiz", "Wizard", score[1])
                Round_cooldown_time = pygame.time.get_ticks()
            elif not Player2.alive:
                score[0]         += 1
                Round_over        = True
                database.save_match("War vs Wiz", "Warrior", score[0])
                Round_cooldown_time = pygame.time.get_ticks()

        if Round_over:
            ro_surf = count_font.render("ROUND OVER", True, red)
            screen.blit(ro_surf, (cx - ro_surf.get_width() // 2, cy - 140))

            pa_surf = reset_font.render("PLAY AGAIN", True, red)
            screen.blit(pa_surf, (cx - pa_surf.get_width() // 2, cy - 40))

        pygame.display.update()
        clock.tick(60)
