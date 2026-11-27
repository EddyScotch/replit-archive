'''
reference: https://www.edureka.co/blog/snake-game-with-pygame/

http://blog.nodev.eu/index.php?controller=post&action=view&id_post=3

https://www.codegrepper.com/code-examples/python/snake+game+using+python

1. Snake
2. Walls
3. Hawks
4. Powerups (impact game mechanics)
5. Scoring system

'''

import pygame

#### ------ Colors ------ ####
red = pygame.Color(255, 0, 0) # food
green = pygame.Color(0, 255, 0) # snake
black = pygame.Color(0, 0, 0) # background color
white = pygame.Color(255, 255, 255) # walls
brown = pygame.Color(165, 42, 42) # hawk color

#### ------ Start of game ------ ####
pygame.init() # initializes pygame
game_display = pygame.display.set_mode((400, 400)) # sets the pygame display screen size to (400,400)

game_over = False # the game is not over
while not game_over: # while the game is not over, run the game
  
  for event in pygame.event.get(): 
      if event.type == pygame.QUIT: # if the player quits, 
          game_over = True # the game should end
  
  pygame.draw.rect(game_display, green,[200,150,10,10]) # Snake!
  pygame.display.update() # updates the pygame screen

#### ------ End of game ------ ####
pygame.quit() # ends pygame
quit()
