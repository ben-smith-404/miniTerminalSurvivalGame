# This class is used to generate menus that players can interact with.
# It extends the basic funtionality of the message class, but adds the ability to display 
# mutliple options. Players can us the up and down arrow keys to change focus, and select 
# an option with the enter/return key

import pygame
from text_message import Message
from pygame import Color

class Menu(Message):
    def __init__(self, screen, message, options):
        super().__init__(screen, message)
        self.highlighted_option_bg_colour = Color("azure")
        self.highlighed_option_font_colour = Color("deepskyblue")
        self.options = options
        self.highlighted_option_key = 0
        self.highlighted_option = options[self.highlighted_option_key]
        self.make_options_into_surfaces()

    def draw(self):
        self.surfaces = []
        self.make_message_into_surfaces()
        self.make_options_into_surfaces()
        super().draw()

    def make_options_into_surfaces(self):
        for option in self.options:
            if option == self.highlighted_option:
                option = "> " + option
                surface = self.font.render(option, True, self.highlighed_option_font_colour, self.highlighted_option_bg_colour)
            else:
                surface = self.font.render(option, True, self.default_text_colour)
            self.surfaces.append(surface)
    
    def change_highlighted_option(self, direction):
        if direction == "UP":
            self.highlighted_option_key = self.highlighted_option_key - 1
        elif direction == "DOWN":
            self.highlighted_option_key = self.highlighted_option_key + 1
        if self.highlighted_option_key >= len(self.options):
            self.highlighted_option_key = 0
        elif self.highlighted_option_key < 0:
            self.highlighted_option_key = len(self.options) - 1
        self.highlighted_option = self.options[self.highlighted_option_key]

    def option_up(self):
        self.change_highlighted_option("UP")
    
    def option_down(self):
        self.change_highlighted_option("DOWN")

    def get_highlighted_option(self):
        return self.highlighted_option