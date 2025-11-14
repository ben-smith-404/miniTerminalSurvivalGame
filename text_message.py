# This class is used to display a message to the player. It takes a message and displays it 
# in a default location to the player. 

import pygame
from pygame import Color

class Message:
    def __init__(self, screen, message):
        # set some default values for displaying text
        self.font = pygame.font.SysFont('dejavusansmono',22)
        self.default_text_colour = Color("azure")

        #  initialise some empty variables to keep track of the position on screen
        self.vertical_position = 0
        self.horizontal_position = 8
        self.screen = screen
        self.message = message
        self.message_surfaces = []
    
    # this method draws all the surfaces created using make_message_into_surfaces onto the screen
    def draw(self, time):
        self.draw_message()

    def draw_message(self):
        self.vertical_position = 0
        self.horizontal_position = 8
        # create the surfaces we need to display the message
        self.make_message_into_surfaces()
        for surface in self.message_surfaces:
            self.draw_rectangle(surface)
            self.vertical_position = self.vertical_position + 30

    # this method loops through all words in the message and turns them into surfaces that fit on the 
    # screen
    def make_message_into_surfaces(self):
        # initialise blank variable for testing the length of the message
        temp_message = ""
        self.message_surfaces = []

        # create a new empty surface as a default
        last_surface = self.font.render(temp_message, True, self.default_text_colour)

        # loop through each word
        for word in self.message.split():
            # add the word to the temporary message
            temp_message = temp_message + word + " "
            # render the temporary message
            new_surface = self.font.render(temp_message, True, self.default_text_colour)
            #  check if the temporary surface is wider than the screen (minus some padding)
            if new_surface.get_width() <= (self.screen.get_width() - 16):
                #  if it is not wider, it is a candidate to be rendered as one surface
                last_surface = new_surface
            else:
                # otherwise, the temporary surface won't fit on the screen, so we'll use the last
                # surface that fit, and make a new temporary message and last surface
                self.message_surfaces.append(last_surface)
                temp_message = word + " "
                last_surface = self.font.render(temp_message, True, self.default_text_colour)
        
        # if we have finished the loop and there is still a surface remaining, add the surface
        self.message_surfaces.append(last_surface)

    # this method draws a rectangle containing a surface onto the existing screen
    def draw_rectangle(self, surface):
        text_rect = surface.get_rect()
        text_rect.topleft = (self.horizontal_position, self.vertical_position)
        self.screen.blit(surface, text_rect)