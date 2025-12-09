import pygame
from text_table import Table

class GameConfigTable(Table):
    def __init__(self, screen):
        super().__init__(
            screen, 
            """
            It was a moody night on the shores of the great sea. The moon and stars barely visible through
            low and ominous clouds. 
            \r\nA new legend had been born that night, leading the people to their hard won freedom with a simple 
            message. \"No more kings, no more slaves, we are free\"
            """, 
            [["The name of this leader", "Jack Rogers"],["The number of people rescued", "80"]],
            ["Back to main menu", "Start the game"],
            [["un", "al"],["un", "nu"]]
                    )