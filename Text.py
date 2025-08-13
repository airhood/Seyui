import pygame
import copy
from utils import conditional_render

class Text():
    def __init__(self, x, y, text, font, color, width, height, childs):
        self.x = x
        self.y = y
        self.text = text
        self.font = font
        self.color = color
        self.width = width
        self.height = height
        if childs is not None:
            self.childs = childs
        else:
            self.childs = []

        self.world_rect = None
    
    def draw(self, surface_p, parent_pos):
        x_result = conditional_render(self.x)
        y_result = conditional_render(self.y)
        text_result = conditional_render(self.text)
        color_result = conditional_render(self.color)
        width_result = conditional_render(self.width)
        height_result = conditional_render(self.height)

        surface = self.font.render(text_result, True, color_result)

        rect = surface.get_rect()
        rect.width = width_result
        rect.height = height_result
        rect.x = x_result
        rect.y = y_result
        rect.topleft = (x_result, y_result)
        
        surface_p.blit(surface, (rect.x + parent_pos[0], rect.y + parent_pos[1]))

        self.world_rect = copy.deepcopy(rect)
        self.world_rect.topleft = (rect.topleft[0] + parent_pos[0], rect.topleft[1] + parent_pos[1])

        for child in self.childs:
            child_result = conditional_render(child)
            child_result.draw(surface_p, (parent_pos[0] + rect.x, parent_pos[1] + rect.y))