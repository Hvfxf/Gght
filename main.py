import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# --- Constants and Setup ---
# Screen dimensions
screen_width = 800
screen_height = 600

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (50, 153, 213)

# Snake properties
snake_block = 20
snake_speed = 15

# Setup the display
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Snake Game by Jules')

# Clock for controlling the frame rate
clock = pygame.time.Clock()

# Font for displaying text
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# --- Functions ---
def Your_score(score):
    """Displays the current score on the screen."""
    value = score_font.render("Your Score: " + str(score), True, blue)
    screen.blit(value, [0, 0])

def message(msg, color):
    """Displays a message on the screen."""
    mesg = font_style.render(msg, True, color)
    screen.blit(mesg, [screen_width / 6, screen_height / 3])

# --- Classes ---
class Snake:
    """Represents the snake in the game."""
    def __init__(self):
        """Initializes the snake."""
        self.body = [[screen_width / 2, screen_height / 2]]
        self.direction = "RIGHT"

    def change_direction(self, new_direction):
        """Changes the snake's direction based on user input."""
        if new_direction == "LEFT" and self.direction != "RIGHT":
            self.direction = "LEFT"
        elif new_direction == "RIGHT" and self.direction != "LEFT":
            self.direction = "RIGHT"
        elif new_direction == "UP" and self.direction != "DOWN":
            self.direction = "UP"
        elif new_direction == "DOWN" and self.direction != "UP":
            self.direction = "DOWN"

    def move(self, food_pos):
        """Moves the snake and checks for eating food."""
        head = list(self.body[0])
        if self.direction == "UP":
            head[1] -= snake_block
        elif self.direction == "DOWN":
            head[1] += snake_block
        elif self.direction == "LEFT":
            head[0] -= snake_block
        elif self.direction == "RIGHT":
            head[0] += snake_block

        self.body.insert(0, head)

        # Check if the snake has eaten the food
        if abs(head[0] - food_pos[0]) < snake_block and abs(head[1] - food_pos[1]) < snake_block:
            return True  # Ate food
        else:
            self.body.pop()  # Remove the tail segment if no food was eaten
            return False

    def draw(self):
        """Draws the snake on the screen."""
        for segment in self.body:
            pygame.draw.rect(screen, green, [segment[0], segment[1], snake_block, snake_block])

    def check_collision(self):
        """Checks if the snake has collided with the wall or itself."""
        head = self.body[0]
        # Wall collision
        if head[0] >= screen_width or head[0] < 0 or head[1] >= screen_height or head[1] < 0:
            return True
        # Self collision
        for segment in self.body[1:]:
            if head == segment:
                return True
        return False

class Food:
    """Represents the food in the game."""
    def __init__(self):
        """Initializes the food."""
        self.position = self.spawn()

    def draw(self):
        """Draws the food on the screen."""
        pygame.draw.rect(screen, red, [self.position[0], self.position[1], snake_block, snake_block])

    def spawn(self):
        """Spawns food at a random position."""
        return [random.randrange(1, (screen_width//snake_block)) * snake_block,
                random.randrange(1, (screen_height//snake_block)) * snake_block]

# --- Main Game Loop ---
def game_loop():
    """The main loop of the game."""
    game_over = False
    game_close = False

    snake = Snake()
    food = Food()

    score = 0

    while not game_over:

        # Game over screen
        while game_close:
            screen.fill(black)
            message("You Lost! Press Q-Quit or C-Play Again", red)
            Your_score(score)
            pygame.display.update()

            # Event handling for the game over screen
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()  # Restart the game
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False

        # Event handling for the main game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    snake.change_direction("LEFT")
                elif event.key == pygame.K_RIGHT:
                    snake.change_direction("RIGHT")
                elif event.key == pygame.K_UP:
                    snake.change_direction("UP")
                elif event.key == pygame.K_DOWN:
                    snake.change_direction("DOWN")

        # Game logic updates
        ate_food = snake.move(food.position)
        if ate_food:
            food.position = food.spawn()
            score += 10

        if snake.check_collision():
            game_close = True

        # Drawing
        screen.fill(black)
        snake.draw()
        food.draw()
        Your_score(score)
        pygame.display.update()

        # Control the frame rate
        clock.tick(snake_speed)

    # Quit Pygame and exit the program
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    game_loop()
