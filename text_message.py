# This class is used to display a message to the player. It takes a message and displays it 
# in a default location to the player 

import pygame
from pygame import Color

class Message:
    def __init__(self, screen, message):
        self.font = pygame.font.SysFont('dejavusansmono',22)
        self.default_text_colour = Color("azure")
        self.last_position = 0
        self.screen = screen
        self.message = message
        self.surfaces = []
        self.make_message_into_surfaces()
    
    def draw(self):
        for surface in self.surfaces:
            self.draw_rect(surface)
        self.last_position = 0

    def make_message_into_surfaces(self):
        # initialise blank variable
        temp_message = ""

        # create a new empty surface as a default
        last_surface = self.font.render(temp_message, True, self.default_text_colour)

        # loop through each word
        for word in self.message.split():
            # add the word to the temporary message
            temp_message = temp_message + word + " "
            # render the temporary message
            new_surface = self.font.render(temp_message, True, self.default_text_colour)
            #  check if the temporary surface is wider than the screen minus some padding
            if new_surface.get_width() <= (self.screen.get_width() - 16):
                #  if it is not wider, it is a candidate to be rendered as one surface
                last_surface = new_surface
            else:
                # otherwise, the temporary surface won't fit on the screen, so we'll use the last
                # surface that fit, and make a new temporary message and last surface
                self.surfaces.append(last_surface)
                temp_message = word + " "
                last_surface = self.font.render(temp_message, True, self.default_text_colour)
        
        # if we have finished the loop and there is still a surface remaining, add the surface
        self.surfaces.append(last_surface)

    def draw_rect(self, surface):
        text_rect = surface.get_rect()
        text_rect.topleft = (8, self.last_position)
        self.last_position = self.last_position + 30
        self.screen.blit(surface, text_rect)