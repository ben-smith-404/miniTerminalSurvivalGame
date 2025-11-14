import pygame
from text_table import Table

class GameConfigTable(Table):
    def __init__(self, screen):
        super().__init__(
            screen, 
            "Welcome to Survival in 800AD! Use the arrow keys to select an option below and press the enter or return key to select it", 
            [["New game", "Load game", "Quit game"],[0, 1, 2],[3,4,5]],
            ["Back", "Next"]
                    )