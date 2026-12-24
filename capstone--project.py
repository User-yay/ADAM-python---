import random
import pygame

class Button():
    def __init__(self,x,y,pos,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.pos = pos

        def clicked(self,pos):
            self.pos = pygame.mouse.get_pos()
            if self.pos[0] > self.x and self.pos[0] < self.x + self.width:
                if self.pos[1] > self.y and self.pos[1] < self.height:
                    return True
            return False
class rpsgame():
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set.mode((960, 640))
        pygame.display.set_caption("rps smasher")

        self.bg = pygame.image.load("bacckground.jpg")
        self.r_btn = pygame.image.load("r_button.png").convert_alpha()
        self.s_btn = pygame.image.load("s_button.png").convert_alpha()
        self.p_btn = pygame.image.load("p_button.png").convert_alpha()

        self.choose_rook = pygame.image.load("rock.png").convert_alpha()
        self.choose_paper = pygame.image.load("paper.png").convert_alpha()
        self.choose_sissors = pygame.image.load("sissors.png").convert_alpha()


        self.screen.blit(self.bg, (0,0))
        self.screen.blit(self.r_btn, (20,50))
        self.screen.blit(self.p_btn, (330,500))
        self.screen.blit(self.s_btn, (640,500))


        self.rock_btn - Button(30, 520, (30, 520,) 300, 140)
        self.paper_btn - Button(340, 520, (340, 520,) 300, 140)
        self.sissors_btn - Button(640, 520, (640, 520,) 300, 140)


        self.font = pygame.font.Font(('splatch.ttf'), 90)
        self.text = self.font.render(f" ", True (255, 255, 255 )

        self.pl_score = 0
        self.pc_score = 0

    def player(self):
    if self.rock_btn.clicked(30):
       self.p_option = rock
       self.screen.blit(self. choose_rock, (120, 200))    
    elif self.paper_btn.clicked(340):
       self.p_option = paper
       self.screen.blit(self. choose_paper, (120, 200))                      
    else self.sissors_btn.clicked(640):
       self.p_option = sissors
       self.screen.blit(self. choose_sissors, (120, 200))    
    return self.p_option                