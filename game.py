import pygame
from menus.main_menu import MainMenu
from menus.new_game_config import GameConfigTable

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Survival Simulator")
        self.screen = pygame.display.set_mode([800,500])

        self.clock = pygame.time.Clock()
        self.time = 0
        self.timer_event = pygame.USEREVENT+1
        pygame.time.set_timer(self.timer_event, 500)

        self.menu = MainMenu(self.screen)
        self.next_action = ""

    def main_loop(self):
        while True:
            self.clock.tick(60)
            self.handle_inputs()
            self.process_logic()
            self.draw()

    def handle_inputs(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            elif event.type == self.timer_event:
                self.time += 1
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.menu.option_right()
                elif event.key == pygame.K_LEFT:
                    self.menu.option_left()
                elif event.key == pygame.K_UP:
                    self.menu.option_up()
                elif event.key == pygame.K_DOWN:
                    self.menu.option_down()
                elif event.key == pygame.K_RETURN:
                    self.next_action = self.menu.confirm_action()
                elif event.key == pygame.K_TAB:
                    self.menu.change_editable_component()
                elif event.key == pygame.K_BACKSPACE:
                    self.menu.backspace()
                else:
                    self.menu.add_text(event.unicode)

    def process_logic(self):
        if self.next_action == "New game":
            self.menu = GameConfigTable(self.screen)
        elif self.next_action == "Back to main menu":
            self.menu = MainMenu(self.screen)
        elif self.menu == "Start the game":
            self.menu = GameConfigTable(self.screen)
        elif self.next_action == "Load game":
            # self.menu = LoadGameMenu(self.screen)
            pass
        elif self.next_action == "Quit game":
            quit()
        self.next_action = ""
            
    def draw(self):
        self.screen.fill("black")
        self.menu.draw(self.time)
        pygame.display.flip()