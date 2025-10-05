# This class is used to generate tables that players can view, but not interact with.
# It extends the basic funtionality of the message class, but adds the ability to display 
# a table

import pygame
from text_message import Message

class TableView(Message):
    def __init__(self, screen, message, table):
        super().__init__(screen, message)
        self.table = table
        self.table_spacing = (self.screen.get_width() - 16) / len(self.table[0])
        self.make_table_into_surfaces()

    def make_table_into_surfaces(self):
        for row in self.table:
            for item in row:
                self.surfaces.append(self.font.render("| " + str(item), True, self.default_text_colour))

    # this method draws a rectangle containing a surface onto the existing screen. It updates the 
    # last_vertical_position variable to allow the next rectance to be drawn below it
    def draw_rectangle(self, surface):
        # if the surface is bigger than the table spacing, it's not a table and should be drawn on a 
        # new line
        if surface.get_width() > self.table_spacing:
            self.horizontal_position = 8
            text_rect = surface.get_rect()
            text_rect.topleft = (self.horizontal_position, self.vertical_position)
            self.vertical_position = self.vertical_position + 30
        # if the surface is smaller than the table space but adding it would make it wider than the 
        # screen it needs to be on a new row
        elif (self.horizontal_position + self.table_spacing) > (self.screen.get_width() - 16):
            self.horizontal_position = 8
            self.vertical_position = self.vertical_position + 30
            text_rect = surface.get_rect()
            text_rect.topleft = (self.horizontal_position, self.vertical_position)
        # Otherwise the surface will fit
        else:
            self.horizontal_position = self.horizontal_position + self.table_spacing
            text_rect = surface.get_rect()
            text_rect.topleft = (self.horizontal_position, self.vertical_position)
        self.screen.blit(surface, text_rect)