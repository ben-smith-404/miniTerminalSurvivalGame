import pygame
from menus.main_menu import MainMenu
from menus.table_test import TableTest

class Game:
    def __init__(self):
        self._init_pygame()
        self.screen = pygame.display.set_mode([800,500])
        self.menu = TableTest(self.screen)
        self.next_action = ""

    def _init_pygame(self):
        pygame.init()
        pygame.display.set_caption("Survival Simulator")

    def main_loop(self):
        while True:
            self._handle_inputs()
            self._process_logic()
            self._draw()

    def _handle_inputs(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.menu.option_up()
                elif event.key == pygame.K_DOWN:
                    self.menu.option_down()
                elif event.key == pygame.K_RETURN:
                    self.next_action = self.menu.get_highlighted_option()

    def _process_logic(self):
        if self.next_action == "New Game":
            self.menu = TableTest(self.screen)
        elif self.next_action == "Load Game":
            # self.menu = LoadGameMenu()
            pass
        elif self.next_action == "Quit Game":
            quit()
        self.next_action = ""
            
    def _draw(self):
        self.screen.fill("black")
        self.menu.draw()
        pygame.display.flip()