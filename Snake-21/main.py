## ---- Things to Fix ---- ##
# Snake doesn't move

import pygame, random, time
pygame.init()  # initializes pygame

#### ------ Colors ------ ####
red = pygame.Color(255, 99, 71)  # food color
green = pygame.Color(60, 179, 113)  # snake color
black = pygame.Color(20, 20, 20)  # background color
white = pygame.Color(255, 255, 255)  # wall color
grey = pygame.Color(100, 100, 100)  # grid color
brown = pygame.Color(165, 42, 42)  # hawk color

#### ------ Font ------ ####
our_font = pygame.font.SysFont("Monaco", 50)

#### ------ Other Global Variables ------ ####
clock = pygame.time.Clock()
speed = 10  # speed of the snake

score = 0

display_width = 600
display_height = 500

pygame.display.set_caption("Snake Game 2.1") # sets the title of the game window
game_display = pygame.display.set_mode((display_width, display_height))  # sets the pygame display screen size to (600, 500)

appleimg = pygame.image.load("Apple.png")
snakeimg = pygame.image.load("Snake_head.png")

snake_square = 25  # size of each segment of the snake
snake_position = [300, 250]  # start location of snake's head
snake_body = [[300, 250], [300 - 25, 250], [300 - (2 * 25), 250]]  # locations of the snake's body segments

food_position = [random.randrange(0, display_width, 25), random.randrange(0, display_height, 25)] # the location of the food will be in a random square on the grid
food_spawn = True # when food_spawn = True, a food needs to spawn

direction = "RIGHT" # starting direction of the snake
facing = direction # the snake is facing that direction

#### ------ Pause Game Function ------ ####
def pause_game():
  paused = True
  pause_message = our_font.render("Paused! Press Space to continue. Press Escape to quit.", True, white)
  pause_rect = pause_message.get_rect()
  pause_rect.midtop = (display_width / 2, display_height / 2)  # puts the pause message in the middle of the screen
  game_display.blit(pause_message, pause_rect)
  pygame.display.flip()
  clock.tick()
  while paused:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        quit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
          paused = False # returns to gameplay when space key is pressed
        if event.key == pygame.K_ESCAPE: # quit the game if escape key is pressed
          pygame.quit()
          quit()

#### ------ Game Over Function ------ ####
def game_is_over():
    game_over_message = our_font.render("You crashed!", True, red)
    game_over_rect = game_over_message.get_rect()
    game_over_rect.midtop = (display_width/2, display_height/2)  # puts the game over message in the middle of the screen
    game_display.fill(black)  # makes the whole screen black
    game_display.blit(game_over_message, game_over_rect)
    display_score(0)
    pygame.display.flip()
    time.sleep(3)  # wait for a few seconds


#### ------ Scoring System ------ ####
def display_score(choice):
    score_message = our_font.render("Score: " + str(score), True, white)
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


#### ------ Pops a message screen in the game_display ------ ####
def msg_screen(msg, color):
  message = our_font.render(msg, True, color) 
  game_display.blit(message,[display_width-400, display_height/2])
  # blit - let us draw on the pygame display


#### ------ The Game Itself ------ ####
def game_loop():
  global food_position
  global score
  global food_spawn
  global facing 
  global direction

  game_over = False # the game is not over

  while not game_over: # while the game is not over, run the game
    draw_grid()

    ## Changing the Direction ##
    for event in pygame.event.get(): 
      if event.type == pygame.QUIT: # if the player quits, 
        print("problem")
        game_is_over() # the game should end
        game_over = True
      elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT: # face left
          facing = "LEFT"

        if event.key == pygame.K_RIGHT: # face right
          facing = "RIGHT"

        if event.key == pygame.K_UP: # face up 
          facing = "UP"

        if event.key == pygame.K_DOWN: # face down
          facing = "DOWN"

        if event.key == pygame.K_SPACE: # pause the game if space key is pushed
          pause_game()

        if event.key == pygame.K_ESCAPE: # end the game if escape key is pushed
          pygame.event.post(pygame.event.Event(pygame.QUIT))
          game_over = True
     
    ## Snake can't move in opposite direction instantaneously ##
    if facing == "UP" and direction != "DOWN":
      direction == "UP"
    if facing == "DOWN" and direction != "UP":
      direction == "DOWN"
    if facing == "LEFT" and direction != "RIGHT":
      direction == "LEFT"
    if facing == "RIGHT" and direction != "LEFT":
      direction == "RIGHT"

    ## Automatic Movement ##
    if direction == "LEFT":
      head = snakeimg
      snake_position[0] -= 25
    if direction == "Right":
      head = pygame.transform.rotate(snakeimg, 180)
      snake_position[0] += 25
    if direction == "UP":
      head = pygame.transform.rotate(snakeimg, 90)
      snake_position[1] -= 25
    if direction == "DOWN":
      head = pygame.transform.rotate(snakeimg, 270)
      snake_position[1] += 25

    ## Snake Growing ##
    snake_body.insert(0, list(snake_position)) # set the snake's body to its current length
    if snake_position[0] == food_position[0] and snake_position[1] == food_position[1]: # snake touching food?
      score += 1 
      food_spawn = False # need to spawn a new food
    else: snake_body.pop()

    ## Draws the Updated Snake ##
    for pos in snake_body: 
      pygame.draw.rect(game_display, green, pygame.Rect(pos[0], pos[1], 25, 25)) # a new segment of the snake

    ## Location for Spawning Food ##
    if not food_spawn:
      food_position = [random.randrange(0, display_width, 25), random.randrange(0, display_height, 25)] # spawns the food at a random location on the screen
    food_spawn = True
    pygame.draw.rect(game_display, red, pygame.Rect(food_position[0], food_position[1], 25, 25)) # draw the food
    
    ## Wall is Hit / Out of Bounds ##
    if snake_position[0] < 0 or snake_position[0] >= display_width:
      print ("Crashed into a wall")
      game_is_over()
      game_over = True

    if snake_position[1] < 0 or snake_position[1] >= display_height:
      print ("Crashed into a wall")      
      game_is_over()
      game_over = True
    
    ## Snake runs into Itself ## 
    for block in snake_body[1:]:
      # snake_position = position of the snake's head, segment = part of the body
        if snake_position[0] == block[0] and snake_position[1] == block[1]: # check if the snake's head is on top of the snake's body (collision)
          print ("Ran into itself")
          print(snake_position)
          print(block)
          print(snake_body)
          game_is_over()
          game_over = True


    display_score(1)

    #game_display.fill(black)
    #pygame.draw.rect(game_display, green,[pos_x,pos_y,snake_square,snake_square]) # Snake! location: pos_x, pos_y; size: 25, 25
    #draw_grid()
    pygame.display.update() # updates the pygame screen
    #clock.tick(speed)

  game_display.fill(black)
  display_score(1)
  msg_screen("Game Over", red)
  pygame.display.update()
  time.sleep(2)
  pygame.quit()

game_loop() # !RUNS THE GAME at start!