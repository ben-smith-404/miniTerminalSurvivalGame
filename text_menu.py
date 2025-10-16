# This class is used to generate menus that players can interact with. It extends the 
# basic funtionality of the message class, but adds the ability to display mutliple options. 
# Players can us the up and down arrow keys to change focus, and confirm an option with the 
# enter/return key. 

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

    def draw(self):
        super().draw()
        self.draw_options()

    def make_options_into_surfaces(self):
        self.option_surfaces = []
        for option in self.options:
            if option == self.highlighted_option:
                surface = self.font.render("> " + option, True, self.highlighed_option_font_colour, self.highlighted_option_bg_colour)
            else:
                surface = self.font.render(option, True, self.default_text_colour)
            self.option_surfaces.append(surface)

    def draw_options(self):
        self.make_options_into_surfaces()
        self.vertical_position += 20
        self.horizontal_position = 10
        for surface in self.option_surfaces:
            self.draw_rectangle(surface)
            self.horizontal_position += (surface.get_width() + 20)
        self.vertical_position += 30
        self.horizontal_position = 10
    
    def change_highlighted_option(self, direction):
        if direction == "LEFT":
            self.highlighted_option_key = self.highlighted_option_key - 1
        elif direction == "RIGHT":
            self.highlighted_option_key = self.highlighted_option_key + 1
        if self.highlighted_option_key >= len(self.options):
            self.highlighted_option_key = 0
        elif self.highlighted_option_key < 0:
            self.highlighted_option_key = len(self.options) - 1
        self.highlighted_option = self.options[self.highlighted_option_key]

    def option_right(self):
        self.change_highlighted_option("RIGHT")
    
    def option_left(self):
        self.change_highlighted_option("LEFT")

    def option_up(self):
        self.change_highlighted_option("RIGHT")
    
    def option_down(self):
        self.change_highlighted_option("LEFT")

    def change_editable_component(self):
        self.change_highlighted_option("RIGHT")

    def confirm_action(self):
        return self.highlighted_option
    
    def backspace(self):
        self.option_left()

    def add_text(self, char):
        pass