##### Things to fix ######
#1. The snake body is too thick
#2. Snake movement isn't smooth or consistent


import pygame, random, time
pygame.init()

#### ------ Colors ------ ####
red = pygame.Color(255, 99, 71)  # text color
green = pygame.Color(0, 255, 0)  # snake color
black = pygame.Color(20, 20, 20)  # background color
white = pygame.Color(255, 255, 255)  # text color
grey = pygame.Color(100, 100, 100)  # grid color

display_width = 600
display_height = 500

pygame.display.set_caption("Snake Game 2.2") # sets the title of the game window
game_display = pygame.display.set_mode((display_width, display_height))  # sets the pygame display screen size to (600, 500)

appleimage = pygame.image.load("Apple.png") # loads the Apple image
appleimg = pygame.transform.scale(appleimage, (25, 25)) # resizes the apple image to fit inside of one grid space
snakeimage = pygame.image.load("Snake_head.png") # loads the snake head image
snakeimg = pygame.transform.scale(snakeimage, (25, 25)) # resizes the snake head image to fit inside of one grid space


clock = pygame.time.Clock()

score = 0 # score starts at 0

FPS = 15
direction = "LEFT" # the snake starts facing left

large_font = pygame.font.SysFont("Monaco", 50)
small_font = pygame.font.SysFont("Monaco", 35)

#### ------ Message to Screen System ------ ####
def text_objects(text, color, size):
  if size == "small":
    textSurface = small_font.render(text, True, color)
  elif size == "large":
    textSurface = large_font.render(text, True, color)
  return textSurface, textSurface.get_rect()

def print_message(message, color, y_displace = 0, size = "small"):
  textSurf, textRect = text_objects(message, color, size)
  textRect.center = (display_width/2), (display_height/2) + y_displace
  game_display.blit(textSurf, textRect)


#### ------ Pausing the Game ------ ####
def pause_game():
  paused = True
  print_message("Game paused!", red, -50, size = "large")
  print_message("Press 'p' to unpause or 'q' to quit", red, 50, size = "small")
  pygame.display.update()
  while paused:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        quit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_p:
          paused = False # returns to gameplay when 'p' key is pressed
        if event.key == pygame.K_q: # quit the game if escape key is pressed
          pygame.quit()
          quit()
    clock.tick(5)


#### ------ Displaying the Score ------ ####
def display_score(choice):
  score_message = small_font.render("Score: " + str(score), True, white)
  score_rect = score_message.get_rect()
  if choice == 1:
    score_rect.midtop = (display_width/5, 25) # display in the upper left corner of the screen
  else:
    score_rect.midtop = (display_width/2, display_height/1.25) # display in the middle of the screen
  game_display.blit(score_message, score_rect) # display the score


#### ------ Draws the Grid on the game_display ------ ####
def draw_grid(): 
  grid_size = 25 
  for x in range(display_width): # board_width: 600
    for y in range(display_height): # board_height: 500
      rect = pygame.Rect(x * grid_size, y * grid_size, grid_size, grid_size)
      pygame.draw.rect(game_display, grey, rect, 1)


#### ------ Food Location for Spawn ------ ####
def food_location():
  food_pos = [random.randrange(0, display_width, 25), random.randrange(0, display_height, 25)] # random location on the grid
  return food_pos


#### ------ The Intro Screen ------ ####
def game_intro():
  menu = True
  while menu:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        quit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE: # if SPACE is pressed, start the game
          menu = False
        if event.key == pygame.K_q: # if 'q' is pressed, quit the game
          pygame.quit()
          quit()

    game_display.fill(black)
    print_message("Eat apples, don't crash!", white, -100, size = 'large')
    print_message("Press 'SPACE' to start, 'p' to pause, 'q' to quit.", white, 25, size = 'small')
    pygame.display.update()
    clock.tick(15)

#### ------ Snake ------ ####
def snake(snakeList):
  head = snakeimg
  if direction == "LEFT":
    head = snakeimg # snake faces left
  if direction == "RIGHT":
    head = pygame.transform.rotate(snakeimg, 180) # snake faces right
  if direction == "UP":
    head = pygame.transform.rotate(snakeimg, 270) # snake faces up
  if direction == "DOWN":
    head = pygame.transform.rotate(snakeimg, 90) # snake faces down

  game_display.blit(head, (snakeList[-1][0], snakeList[-1][1]))

  for block in snakeList[:-1]: # draws the snake
    pygame.draw.rect(game_display, green, [block[0], block[1], 20, 20])


#### ------ The Main Game Loop ------ ####
def gameLoop():
  global direction
  global score

  draw_grid()
  direction = "LEFT"

  game_exit = False
  game_over = False

  snake_pos = [display_width / 2, display_height / 2] # starting position of the snake, center of the map
  snake_x_change = -25 # snake starts moving right
  snake_y_change = 0

  food_pos = food_location() # random food location

  snake_list = [] # snake body, should start empty
  snake_length = 1 # snake length starts at 1, just the head

  while not game_exit:
    pygame.time.delay(300) # slows the snake down by making it wait 300 miliseconds before each movement

    if game_over == True:
      print_message("Game Over!", red, -100, size = 'large')
      print_message("Press SPACE to play again or 'q' to quit.", red, -50, size = 'small')
      display_score(0)
      pygame.display.update()

    while game_over == True:
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          game_exit = True
          game_over = False
        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_q:
            game_exit = True
            game_over = False
          if event.key == pygame.K_SPACE:
            gameLoop()

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        game_exit = True
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT: # face left and move left
          direction = "LEFT"
          snake_x_change = -25
          snake_y_change = 0
        elif event.key == pygame.K_RIGHT: # face right and move right
          direction = "RIGHT"
          snake_x_change = 25
          snake_y_change = 0
        elif event.key == pygame.K_UP: # face up and move up 
          direction = "UP"
          snake_x_change = 0
          snake_y_change = -25
        elif event.key == pygame.K_DOWN: # face down and move down
          direction = "DOWN"
          snake_x_change = 0
          snake_y_change = 25
        elif event.key == pygame.K_p: # If 'p' is pressed, pause game
          pause_game()

    ## Snake Movement ##
    snake_pos[0] += snake_x_change # snake should always be moving
    snake_pos[1] += snake_y_change 
    
    ## Wall is Hit / Out of Bounds ##
    if snake_pos[0] < 0 or snake_pos[0] >= display_width:
      print ("Crashed into a wall")
      game_over = True

    if snake_pos[1] < 0 or snake_pos[1] >= display_height:
      print ("Crashed into a wall")      
      game_over = True

    ## Spawn an Apple on the Screen ##
    game_display.fill(black)
    game_display.blit(appleimg, (food_pos)) # apple picture at the random position

    snakeHead = []
    snakeHead.append(snake_pos[0])
    snakeHead.append(snake_pos[1])
    snake_list.append(snakeHead)
    if len(snake_list) > snake_length:
      del snake_list[0]

    for segment in snake_list[:-1]:
      if segment == snakeHead:
          game_over = True

    snake(snake_list)
    display_score(1)
    pygame.display.update()

    if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]: # snake touching food?
      score += 1 
      snake_length += 1
      food_pos = food_location()  # set a new location to spawn a food

    clock.tick(FPS)
  pygame.quit()
  quit()

game_intro()
gameLoop()
