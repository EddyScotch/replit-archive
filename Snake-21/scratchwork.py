'''
reference: https://www.edureka.co/blog/snake-game-with-pygame/

http://blog.nodev.eu/index.php?controller=post&action=view&id_post=3

https://www.codegrepper.com/code-examples/python/snake+game+using+python

https://medium.com/byte-sized-code/making-a-simple-snake-game-in-python-part-1-42eb2890f0eb

https://gist.github.com/rajatdiptabiswas/bd0aaa46e975a4da5d090b801aba0611

1. Snake
2. Food
3. Walls
4. Hawks
5. Powerups
6. Scoring system


#### ------ Food ------ ####
class Food():
  ## Initialization ##
  def __init__(self):
    # spawns the food at random location on the board
    self.x = random.randrange(0, game_display_width, 25) 
    self.y = random.randrange(0, game_display_height, 25)
    self.color = red
    # size of the food (20,20)
    self.width = 20 
    self.height = 20

  ## Spawns the Food ##
  def food_spawn(self, surface):
    self.food = pygame.Rect(self.x, self.y, self.width, self.height) # creates the Spawns/draws the food at a specified loation 
    pygame.draw.rect(surface, self.color, self.food)
  
  ## Food Eaten? ##
  def is_eaten(self, head):
    return self.food.colliderect(head) # whether or not the head of the snake has collided with the food
  
  ## Spawns the food at a new location ##
  def new_location(self):
    # chooses a random location on the board to spawn
    self.x = random.randint(0, game_display_width - self.width)
    self.y = random.randint(0, game_display_height - self.width)


## Eating the Food ##
    if fd.is_eaten(snake head):#This should be the snake head)
      fd.new_location()
      snake_add_one_block # extend the snake's length by 1
      score += 10
      '''