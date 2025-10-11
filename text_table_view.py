# This class is used to generate tables that players can view, but not interact with.
# It extends the basic funtionality of the message class, but adds the ability to display 
# a table

import pygame
from text_message import Message

class TableView(Message):
    def __init__(self, screen, message, table):
        super().__init__(screen, message)
        self.table = table
        self.table_surfaces = []
        # self.make_table_into_surfaces()

    def make_table_into_surfaces(self):
        self.table_spacing = [] 
        for row in self.table:
            i = 0
            row_surfaces = []
            while i < len(row):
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
        super().draw()
        self.table_surfaces = []
        self.make_table_into_surfaces()
        self.draw_table()
 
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