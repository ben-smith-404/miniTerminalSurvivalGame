import pygame
from text_menu import Menu

class MainMenu(Menu):
    def __init__(self, screen):
        super().__init__(screen, 
                       "Welcome to Survival in 800AD! Use the arrow keys to select an option below and press the enter or return key to select it", 
                       ["New game", "Load game", "Quit game"]
                       )
