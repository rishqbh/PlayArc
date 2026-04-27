import pygame

class button:
    @staticmethod
    def button1(screen,text,text_col,font,x,y,draw):
        img = font.render(text,True,text_col)
        text_rect = img.get_rect(center=( x, y))
        if draw:
            pygame.draw.rect(screen, (0,255,0),
                       (text_rect.x - 15, text_rect.y - 15,
                        text_rect.width + 30, text_rect.height + 30))
        screen.blit(img,text_rect)
        return text_rect
    