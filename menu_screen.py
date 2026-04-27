import pygame
import os
import random
from button import button
from pygame import mixer

pygame.mixer.init()


sound_on = True
particles = []
for _ in range(60):
    particles.append({
        "x": random.randint(0, 1366),
        "y": random.randint(0, 1300 ),
        "speed": random.uniform(0.3, 1.2),
        "radius": random.randint(2, 5),
        "alpha": random.randint(100, 255),
        "shape": "circle"
    })
for _ in range(30):
    particles.append({
        "x": random.randint(0, 1366),
        "y": random.randint(-1300,0),
        "speed": random.uniform(0.3, 1.2),
        "width": random.randint(8, 20),
        "height": random.randint(8, 20),
        "alpha": random.randint(100, 255),
        "shape": "rect"
    })    

def draw_particles(surface):
    for p in particles:
        if p["shape"] == "circle":
            p["y"] -= p["speed"]
            if p["y"] < 0:
                p["y"] = 600
                p["x"] = random.randint(0, 1000)

            temp = pygame.Surface((p["radius"] * 2, p["radius"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp, (0, 255, 100, p["alpha"]), (p["radius"], p["radius"]), p["radius"])
            surface.blit(temp, (p["x"] - p["radius"], p["y"] - p["radius"]))

        elif p["shape"] == "rect":
            p["y"] += p["speed"]
            if p["y"] > 600:
                p["y"] = 0
                p["x"] = random.randint(0, 1000)

            temp = pygame.Surface((p["width"], p["height"]), pygame.SRCALPHA)
            pygame.draw.rect(temp, (138, 76, 245, p["alpha"]), (0, 0, p["width"], p["height"]), 2)
            surface.blit(temp, (p["x"], p["y"]))   

# ---------------- SETTINGS MENU ----------------
def settings_menu(screen, clock, sound_on):
    font = pygame.font.SysFont(None, 40)
    selected = 0

    while True:
        screen.fill((30, 30, 40))

        options = [f"Sound: {'ON' if sound_on else 'OFF'}", "Back"]

        mouse_pos = pygame.mouse.get_pos()
        option_rects = []

        for i, option in enumerate(options):
            text_x = 100
            text_y = 200 + i * 60
            text_surf = font.render(option, True, (255, 255, 255))
            rect = pygame.Rect(text_x - 10, text_y - 8, text_surf.get_width() + 20, text_surf.get_height() + 16)
            option_rects.append(rect)

            is_hovered = rect.collidepoint(mouse_pos)
            is_selected = i == selected

            # Background highlight
            if is_selected or is_hovered:
                overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
                overlay.fill((0, 255, 100, 40) if is_selected else (255, 255, 255, 20))
                screen.blit(overlay, (rect.x, rect.y))

            color = (0, 255, 100) if is_selected else (200, 200, 200) if is_hovered else (255, 255, 255)
            text_surf = font.render(option, True, color)
            screen.blit(text_surf, (text_x, text_y))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit", sound_on

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                if event.key == pygame.K_RETURN:
                    if selected == 0:
                        sound_on = not sound_on
                        if sound_on:
                            pygame.mixer.music.unpause()
                        else:
                            pygame.mixer.music.pause()
                    elif selected == 1:
                        return "back", sound_on

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, rect in enumerate(option_rects):
                    if rect.collidepoint(event.pos):
                        selected = i
                        if i == 0:
                            sound_on = not sound_on
                            if sound_on:
                                pygame.mixer.music.unpause()
                            else:
                                pygame.mixer.music.pause()
                        elif i == 1:
                            return "back", sound_on



# ---------------- MAIN MENU ----------------
def run(screen, clock):
    global sound_on
    if not pygame.mixer.music.get_busy(): 
        pygame.mixer.music.load("menu assets/bgm.mpeg")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        

    font = pygame.font.SysFont(None, 50)
    small_font = pygame.font.SysFont(None, 30)

    # Load images
    ttt_img = pygame.image.load(os.path.join("images for menu", "ttt_img.png"))
    snake_img = pygame.image.load(os.path.join("images for menu", "snake_img.jpg"))
    VS = pygame.image.load(os.path.join("images for menu", "VS.png"))
    stats = pygame.image.load(os.path.join("images for menu", "stats.png"))

    settings_icon = pygame.image.load(os.path.join("images for menu", "settings.png"))

    # Logo
    logo = pygame.image.load(os.path.join("images for menu", "logo.png"))

    # Scale elements
    item_width = 150
    item_height = 150

    ttt_img = pygame.transform.scale(ttt_img, (item_width, item_height))
    snake_img = pygame.transform.scale(snake_img, (item_width, item_height))
    VS = pygame.transform.scale(VS, (item_width, item_height))
    stats = pygame.transform.scale(stats, (item_width, item_height))

    settings_icon = pygame.transform.scale(settings_icon, (50, 50))

    # Keep logo ratio
    logo_height = 100
    logo_width = int(logo.get_width() * (logo_height / logo.get_height()))
    logo = pygame.transform.scale(logo, (logo_width, logo_height))

    # Fonts
    title_font = title_font = pygame.font.SysFont("arial", 60)

    games = [
        {"name": "Tic Tac Toe", "image": ttt_img, "id": "tic_tac_toe", "scale": 1.0},
        {"name": "Snake", "image": snake_img, "id": "snake", "scale": 1.0},
        {"name": "Street Fighter", "image": VS, "id": "street_fighter", "scale": 1.0},
        {"name": "Stats", "image": stats, "id": "stats", "scale": 1.0},
    ]

    selected = 0

    spacing = 40
    total_width = len(games) * item_width + (len(games) - 1) * spacing
    start_x = (screen.get_width() - total_width) // 2

    while True:
        clock.tick(60)
        screen.fill((20, 20, 30))
        draw_particles(screen)
                          
        mouse_pos = pygame.mouse.get_pos()
        Q = "QUIT"
        Quit_rect = button.button1(screen,Q,(0,0,0),font,screen.get_width() - 80,screen.get_height() - 40, False)

        # -------- HEADER (LOGO + TEXT) --------
        title_text = title_font.render("PlayArc", True, (255, 255, 255))
        glow = title_font.render("PlayArc", True, (0, 255, 100))

        total_header_width = logo.get_width() + 20 + title_text.get_width()
        start_header_x = screen.get_width()//2 - total_header_width//2

        screen.blit(logo, (start_header_x, 40))
        screen.blit(glow, (start_header_x + logo.get_width() + 22, 51))
        screen.blit(title_text, (start_header_x + logo.get_width() + 20, 50))

        # -------- SETTINGS BUTTON --------
        settings_rect = pygame.Rect(screen.get_width() - 70, 20, 50, 50)
        screen.blit(settings_icon, (settings_rect.x, settings_rect.y))

        if settings_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (0, 255, 100), settings_rect, 2)

        # -------- GAME ICONS --------
        for i, game in enumerate(games):

            x_pos = start_x + i * (item_width + spacing)
            y_pos = 220

            rect = pygame.Rect(x_pos, y_pos, item_width, item_height)

            target_scale = 1.0

            if rect.collidepoint(mouse_pos):
                target_scale = 1.1
                selected = i

            if i == selected:
                target_scale = 1.15

            # Smooth scaling
            game["scale"] += (target_scale - game["scale"]) * 0.15

            scaled_w = int(item_width * game["scale"])
            scaled_h = int(item_height * game["scale"])

            scaled_img = pygame.transform.scale(game["image"], (scaled_w, scaled_h))

            draw_x = x_pos - (scaled_w - item_width)//2
            draw_y = y_pos - (scaled_h - item_height)//2

            screen.blit(scaled_img, (draw_x, draw_y))

            if i == selected:
                pygame.draw.rect(
                    screen,
                    (0, 255, 100),
                    (draw_x - 5, draw_y - 5, scaled_w + 10, scaled_h + 10),
                    2
                )

            name_text = small_font.render(game["name"], True, (255, 255, 255))
            screen.blit(
                name_text,
                (x_pos + item_width//2 - name_text.get_width()//2,
                 y_pos + item_height + 20)
            )

        pygame.display.update()

        # -------- EVENTS --------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    selected = (selected + 1) % len(games)

                if event.key == pygame.K_LEFT:
                    selected = (selected - 1) % len(games)

                if event.key == pygame.K_RETURN:
                    return games[selected]["id"]

            if event.type == pygame.MOUSEBUTTONDOWN:

                # Settings click
                if settings_rect.collidepoint(mouse_pos):
                    _, sound_on = settings_menu(screen, clock, sound_on)
                    continue
                
                if Quit_rect.collidepoint(mouse_pos):
                    return "quit"

                # Game clicks
                for i, game in enumerate(games):
                    x_pos = start_x + i * (item_width + spacing)
                    y_pos = 220
                    rect = pygame.Rect(x_pos, y_pos, item_width, item_height)

                    if rect.collidepoint(mouse_pos):
                        return game["id"]