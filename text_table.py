# This class is used to generate tables that players can view and interact with. It extends the 
# basic funtionality of the menu class, but adds the ability to display a table between the message
# and the menu. This table is editable so players can enter values and confirm them using the menu

import pygame
from text_menu import Menu

class Table(Menu):
    def __init__(self, screen, message, table, options):
        super().__init__(screen, message, options)
        self.table = table
        self.editable = "table"
        self.highlighted_table_cell = [1,1]
        self.highlighted_option = ""

    def make_table_into_surfaces(self):
        self.table_surfaces = []
        self.table_spacing = []
        for row_index, row in enumerate(self.table):
            i = 0
            row_surfaces = []
            while i < len(row):
                if self.editable == "table" and [row_index, i] == self.highlighted_table_cell:
                    surface = self.font.render(str(row[i]), True, self.highlighed_option_font_colour, self.highlighted_option_bg_colour)
                else:
                    surface = self.font.render(str(row[i]), True, self.default_text_colour)
                try:
                    if (surface.get_width() + 2) > self.table_spacing[i]:
                        self.table_spacing[i] = surface.get_width() + 5
                except IndexError:
                    self.table_spacing.append(surface.get_width() + 5)
                row_surfaces.append(surface)
                i += 1
            self.table_surfaces.append(row_surfaces)

    def draw(self):
        self.draw_message()
        self.make_table_into_surfaces()
        self.draw_table()
        self.draw_options()
 
    def draw_table(self):
        # calculate the height and width of the table
        table_width = sum(self.table_spacing) + (len(self.table_spacing) * 2) + 2
        table_height = len(self.table) * 32

        # draw the first horizontal and vertical lines for the table
        self.draw_table_line(table_width, 2)
        self.draw_table_line(2, table_height)

        # update the horizontal position to draw the next element
        self.horizontal_position = 12

        # loop through the surfaces and draw the rest of the vertical lines
        for width in self.table_spacing:
            self.horizontal_position += width
            self.draw_table_line(2, table_height)
            self.horizontal_position += 2
        self.horizontal_position = 12

        for row in self.table_surfaces:
            i = 0
            for surface in row:
                self.horizontal_position += 2
                self.draw_table_rectangle(surface)
                self.horizontal_position += self.table_spacing[i]
                i += 1
            self.horizontal_position = 10
            self.vertical_position += 30
            self.draw_table_line(table_width, 2)
            self.horizontal_position = 12
            self.vertical_position += 2

    def draw_table_rectangle(self, surface):
        text_rect = surface.get_rect()
        text_rect.topleft = (self.horizontal_position, self.vertical_position)
        self.screen.blit(surface, text_rect)        

    def draw_table_line(self, width, height):
        pygame.draw.rect(self.screen, self.default_text_colour,(
                self.horizontal_position,
                self.vertical_position,
                width,
                height))
    
    def change_editable_component(self):
        if self.editable == "table":
            self.editable = "menu"
            self.highlighted_option = self.options[self.highlighted_option_key]
        else:
            self.editable = "table"
            self.highlighted_option = ""

    def change_highlighted_cell(self, direction):
        if direction == "LEFT":
            self.highlighted_table_cell[1] -= 1
        elif direction == "RIGHT":
            self.highlighted_table_cell[1] += 1
        elif direction == "UP":
            self.highlighted_table_cell[0] -= 1
        elif direction == "DOWN":
            self.highlighted_table_cell[0] += 1

        if self.highlighted_option_key >= len(self.options):
            self.highlighted_option_key = 0
        elif self.highlighted_option_key < 0:
            self.highlighted_option_key = len(self.options) - 1

    def option_right(self):
        if self.editable == "table":
            self.change_highlighted_cell("RIGHT")
        else:
            super().option_right()
    
    def option_left(self):
        if self.editable == "table":
            self.change_highlighted_cell("LEFT")
        else:
            super().option_left()

    def option_up(self):
        if self.editable == "table":
            self.change_highlighted_cell("UP")
        else:
            super().option_up()
    
    def option_down(self):
        if self.editable == "table":
            self.change_highlighted_cell("DOWN")
        else:
            super().option_down()