import os
import random
import pygame
from scene import Scene
import math
from ui import ButtonClass
from settings import WIDTH, HEIGHT
from graphic2 import *

BLACK_TIME = 2.0          # plain black screen
BIG_WORD = "PONOR"         
WORD_FADE_IN = 1.5
WORD_HOLD = 1.5
BG_FADE_IN = 1.5          # word fades out while the background fades in
SCROLL_SPEED = 55         # pixels per second
END_FADE = 1.5            # fade to black before the menu

TEXT_BLOCKS = [
    ["Amongst all the global issues,",
     "civil wars, financial crises, terrorism",
     "a brand new threat appears...",
     "The Battle Cats"],
    ["We found it too hard",
     "to fight back... because...",
     "these Cats... are too cute."],
    ["We are powerless to their reign.",
     "We cannot stop their legion"],
    ["Come to think of it", 
     "Cats have already invaded the internet too.",
     "We have the best information technology systems"
     "and use them to look at Cats."] ,
    ["To be fair, ", 
     " \"The Battle Cats aren't so bad.\" ",
     "That's Pretty much it."]
]

def _load_background(): 
    background = pygame.image.load("intro_background.png").convert()
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))


