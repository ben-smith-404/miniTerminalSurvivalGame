# This class is used to generate tables that players can view and interact with. It extends the 
# basic funtionality of the menu class, but adds the ability to display a table between the message
# and the menu. This table can be made editable so players can enter values and confirm them using the menu

import pygame
from enum import Enum
from text_menu import Menu

class Editable(Enum):
    CELL = 1
    TABLE = 2
    MENU = 3

class Table(Menu):
    def __init__(self, screen, message, table, options, editable=True, uneditable_columns=[]):
        super().__init__(screen, message, options)
        self.table = table
        self.is_table_editable = editable
        self.uneditable_columns = uneditable_columns
        self.time = 0
        if self.is_table_editable:
            self.editable = Editable.TABLE
            self.highlighted_option = ""
            self.highlighted_table_cell = [1,1]
            self.check_highlighted_column_is_editable()
        else:
            self.editable = Editable.MENU

    def make_table_into_surfaces(self):
        self.table_surfaces = []
        self.table_spacing = []
        for row_index, row in enumerate(self.table):
            i = 0
            row_surfaces = []
            while i < len(row):
                if self.editable != Editable.MENU and [row_index, i] == self.highlighted_table_cell:
                    if self.editable == Editable.CELL and self.time%2 == 0:
                        surface = self.font.render(str(self.show_cursor_position()), True, self.highlighed_option_font_colour)
                    else:
                        surface = self.font.render(str(row[i]), True, self.highlighed_option_font_colour)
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

    def draw(self, time):
        self.time = time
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
        if self.editable == Editable.CELL:
            pass
        elif self.editable == Editable.TABLE:
            self.editable = Editable.MENU
            self.highlighted_option = self.options[self.highlighted_option_key]
        elif self.is_table_editable:
            self.editable = Editable.TABLE
            self.highlighted_option = ""
        else:
            super().change_editable_component()        

    def change_highlighted_cell(self, direction):
        if direction == "LEFT":
            self.highlighted_table_cell[1] -= 1
        elif direction == "RIGHT":
            self.highlighted_table_cell[1] += 1
        elif direction == "UP":
            self.highlighted_table_cell[0] -= 1
        elif direction == "DOWN":
            self.highlighted_table_cell[0] += 1
        
        self.check_highlighted_column_is_editable()
        
        if self.highlighted_table_cell[0] == 0:
            self.highlighted_table_cell[0] = len(self.table) - 1
        elif self.highlighted_table_cell[0] >= len(self.table):
            self.highlighted_table_cell[0] = 1

    def check_highlighted_column_is_editable(self):
        if self.highlighted_table_cell[1] == 0:
            self.highlighted_table_cell[1] = len(self.table[0]) - 1
        elif self.highlighted_table_cell[1] >= len(self.table[0]):
            self.highlighted_table_cell[1] = 1
        if self.highlighted_table_cell[1] in self.uneditable_columns:
            self.change_highlighted_cell("RIGHT")

    def move_option_in_direction(self, direction):
        if self.editable == Editable.CELL:
            self.change_cursor_position(direction)
        elif self.editable == Editable.TABLE:
            self.change_highlighted_cell(direction)
        else:
            if direction == "RIGHT" or direction == "DOWN":
                super().option_right()
            else:
                super().option_left()

    def option_right(self):
        self.move_option_in_direction("RIGHT")
    
    def option_left(self):
        self.move_option_in_direction("LEFT")

    def option_up(self):
        self.move_option_in_direction("UP")
    
    def option_down(self):
        self.move_option_in_direction("DOWN")

    def confirm_action(self):
        if self.editable == Editable.MENU:
            return super().confirm_action()
        else:
            self.edit_highlighted_cell()
            return ""
        
    def change_cursor_position(self, direction):
        if direction == "RIGHT":
            self.cursor_position += 1
        elif direction == "LEFT":
            self.cursor_position -= 1

        if self.cursor_position < 0:
            self.cursor_position = len(self.editing)
        if self.cursor_position > len(self.editing):
            self.cursor_position = 0
        
    def edit_highlighted_cell(self):
        if self.editable == Editable.TABLE:
            self.editable = Editable.CELL
            self.editing = str(self.table[self.highlighted_table_cell[0]][self.highlighted_table_cell[1]])
            self.cursor_position = len(self.editing)
            self.table[self.highlighted_table_cell[0]][self.highlighted_table_cell[1]] = self.editing
        else:
            self.editable = Editable.TABLE
            self.table[self.highlighted_table_cell[0]][self.highlighted_table_cell[1]] = self.editing
            self.editing = ""
            self.cursor_position = 0
        pass

    def backspace(self):
        if self.editable == Editable.TABLE:
            self.edit_highlighted_cell()
        if self.editable == Editable.CELL:
            if len(self.editing) > 0:
                new_string = self.editing[:self.cursor_position-1] + self.editing[self.cursor_position:]
                self.editing = new_string
                self.table[self.highlighted_table_cell[0]][self.highlighted_table_cell[1]] = self.editing
                self.cursor_position -= 1
            else:
                pass
        else:
            super().option_left()

    def add_text(self, char):
        if self.editable == Editable.CELL:
            new_string = self.editing[:self.cursor_position] + char + self.editing[self.cursor_position:]
            self.editing = new_string
            self.table[self.highlighted_table_cell[0]][self.highlighted_table_cell[1]] = self.editing
            self.change_cursor_position("RIGHT")
        else:
            pass

    def show_cursor_position(self):
        return self.editing[:self.cursor_position] + "_" + self.editing[self.cursor_position+1:]