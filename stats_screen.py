import pygame
import database
from pygame import mixer

mixer.init()

def run(screen, clock):

    pygame.mixer.music.unpause()
    pygame.event.clear()
    scroll = 0

    s_width  = screen.get_width()
    s_height = screen.get_height()
    print(f"Screen size: {s_width} x {s_height}")

    font       = pygame.font.SysFont(None, 40)
    small_font = pygame.font.SysFont(None, 25)

    white     = (255, 255, 255)
    grey      = (200, 200, 200)
    red       = (200, 50, 50)
    red_hover = (230, 80, 80)
    yellow    = (255, 220, 50)
    dark      = (30, 30, 50)

    row_height   = 30
    selected_idx = None

    data = database.get_matches()
    
    btn_w, btn_h = 140, 36
    btn_x = s_width - btn_w - 20
    btn_y = s_height - 50

    while True:

        clock.tick(60)

        max_scroll = max(0, len(data[:100]) * row_height - (s_height - 160))
        scroll = max(0, min(scroll, max_scroll))

        screen.fill((10, 10, 20))

        mouse_pos = pygame.mouse.get_pos()

        title = font.render("Game Stats", True, white)
        screen.blit(title, (s_width // 2 - title.get_width() // 2, 30))

        for i, match in enumerate(data[:100]):
            y = 100 + i * row_height - scroll
            if i < 3:
                print(f"Row {i}: y={y}, s_height={s_height}, visible={80 < y < s_height - 70}")
            if y < 80 or y > s_height - 70:
                continue

            row_rect = pygame.Rect(40, y - 2, s_width - 80, row_height - 2)

            if i == selected_idx:
                pygame.draw.rect(screen, (50, 80, 130), row_rect, border_radius=4)
                color = yellow
            else:
                color = white

            text = small_font.render(
                f"{i+1}.  |  {match[1]}  |  {match[2]}  |  {match[3]}  |  {match[4]}",
                True, color
            )
            screen.blit(text, (50, y))

        if selected_idx is not None:
            hovering = pygame.Rect(btn_x, btn_y, btn_w, btn_h).collidepoint(mouse_pos)
            btn_color = red_hover if hovering else red
            pygame.draw.rect(screen, btn_color, (btn_x, btn_y, btn_w, btn_h), border_radius=6)
            btn_label = small_font.render("Delete Selected", True, white)
            screen.blit(btn_label, (
                btn_x + btn_w // 2 - btn_label.get_width() // 2,
                btn_y + btn_h // 2 - btn_label.get_height() // 2
            ))

        hint = small_font.render("Click a row to select   |   Scroll: mouse wheel   |   ESC: go back", True, grey)
        screen.blit(hint, (50, s_height - 40 if selected_idx is None else s_height - 15))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.K_DELETE and selected_idx is not None:
                    match_to_delete = data[selected_idx]
                    database.delete_match(match_to_delete[0])
                    data = database.get_matches()
                    selected_idx = None

            if event.type == pygame.MOUSEWHEEL:
                scroll -= event.y * row_height

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos

                if selected_idx is not None and pygame.Rect(btn_x, btn_y, btn_w, btn_h).collidepoint(mx, my):
                    match_to_delete = data[selected_idx]
                    database.delete_match(match_to_delete[0])
                    data = database.get_matches()
                    selected_idx = None
                else:
                    for i in range(len(data[:100])):
                        y = 100 + i * row_height - scroll
                        row_rect = pygame.Rect(40, y - 2, s_width - 80, row_height - 2)
                        if row_rect.collidepoint(mx, my):
                            selected_idx = i if selected_idx != i else None
                            break