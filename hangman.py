import pygame
import sys
import string

from utils import getSecretWord, isLetterInSecretWord

pygame.init()

SCREEN_WIDTH = 800
SCREE_HEIGHT = 800
SCREEN_CENTER = SCREEN_WIDTH // 2
GAME_FPS = 60
EXIT_GAME = False
CLOCK = pygame.time.Clock()

# Colors
WHITE_COLOR = (255, 255, 255)
BLACK_COLOR = (0, 0, 0)
GREEN_COLOR = (0, 150, 0)
RED_COLOR = (200, 0, 0)

# Fonts
FONT_SIZE_L = pygame.font.SysFont("Arial", 40)
FONT_SIZE_M = pygame.font.SysFont("Arial", 30)
FONT_SIZE_S = pygame.font.SysFont("Arial", 20)

GAME_STATE = "MENU" 
HANGMAN_STATUS = 0 
SECRET_WORD = ""
COUNTDOWN_TIME = 15000;
COUNTDOWN_END = 0

images = []
for i in range(7):
        img = pygame.image.load(f"./assets/hangman_{str(i+1)}.png")
        images.append(img)

BUTTON_GAP = 10
BUTTON_SIZE = 40
LETTERS_PER_ROW = 13
LETTERS = list(string.ascii_uppercase)
KEYBOARD_BUTTONS = []

# Keyboard layout
for i in range(26):
    row = i // LETTERS_PER_ROW
    col = i % LETTERS_PER_ROW
    x = 100 + col * (BUTTON_SIZE + BUTTON_GAP)
    y = SCREE_HEIGHT - 200 + row * (BUTTON_SIZE + BUTTON_GAP)
    key_rect = pygame.Rect(x, y, BUTTON_SIZE, BUTTON_SIZE)
    KEYBOARD_BUTTONS.append({'rect': key_rect, 'letter': LETTERS[i]})

# home meun buttons
basicButtonText = FONT_SIZE_M.render(" Basic ", True, BLACK_COLOR)
basicButtonOutline = basicButtonText.get_rect(center=(SCREEN_CENTER, 400))

intermediateButtonText = FONT_SIZE_M.render(" Intermediate ", True, BLACK_COLOR)
intermediateButtonOutline = intermediateButtonText.get_rect(center=(SCREEN_CENTER, 450))

restartButtonText = FONT_SIZE_M.render(" Play Again ", True, BLACK_COLOR)
restartButtonOutline = restartButtonText.get_rect(center=(SCREEN_CENTER, 550))


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREE_HEIGHT))
pygame.display.set_caption("Hangman")

# init
def init(difficulty):
    global GAME_STATE, SECRET_WORD, GUESSED_LETTERS, HANGMAN_STATUS, COUNTDOWN_END
    GAME_STATE = "PLAYING"
    SECRET_WORD = getSecretWord(difficulty)
    GUESSED_LETTERS = []
    HANGMAN_STATUS = 0
    COUNTDOWN_END = pygame.time.get_ticks() + COUNTDOWN_TIME

def homeMenu():
    screen.fill(WHITE_COLOR)
    title_text = FONT_SIZE_L.render("Hangman", True, BLACK_COLOR)
    title_rect = title_text.get_rect(center=(SCREEN_CENTER, 100))
    screen.blit(title_text, title_rect)
    
    img = images[3]
    rect = img.get_rect()
    rect.center = SCREEN_CENTER, 250
    screen.blit(img, rect)
    
    screen.blit(basicButtonText, basicButtonOutline)
    pygame.draw.rect(screen, BLACK_COLOR, basicButtonOutline.inflate(5, 5), 2, 3)

    screen.blit(intermediateButtonText, intermediateButtonOutline)
    pygame.draw.rect(screen, BLACK_COLOR, intermediateButtonOutline.inflate(5, 5), 2, 3)

def gameScreen():
    screen.fill(WHITE_COLOR)
    
    # Draw hangman image
    img = images[HANGMAN_STATUS]
    rect = img.get_rect()
    rect.center = SCREEN_CENTER, 150
    screen.blit(img, rect)

    # Draw the timer
    current_time = pygame.time.get_ticks()
    remaining_time = max(0, (COUNTDOWN_END - current_time) // 1000)
    timer_text = FONT_SIZE_M.render(str(remaining_time), True, BLACK_COLOR)
    timer_rect = timer_text.get_rect(center=(SCREEN_WIDTH - 50, 50))
    screen.blit(timer_text, timer_rect)
    
    # Draw word to guess
    display_word = ""
    for letter in SECRET_WORD:
        if letter in GUESSED_LETTERS:
            display_word += letter + " "
        else:
            display_word += "_ "
            
    word_text = FONT_SIZE_L.render(display_word, True, BLACK_COLOR)
    word_rect = word_text.get_rect(center=(SCREEN_CENTER, 350))
    screen.blit(word_text, word_rect)
    
    # Draw keyboard
    for button in KEYBOARD_BUTTONS:
        letter = button['letter']
        if letter in GUESSED_LETTERS:
            color = GREEN_COLOR if letter in SECRET_WORD else RED_COLOR
            pygame.draw.rect(screen, color, button['rect'], 3, 3)
            
            letter_text = FONT_SIZE_S.render(letter, True, color)
            letter_rect = letter_text.get_rect(center=button['rect'].center)
            screen.blit(letter_text, letter_rect)
        else:
            pygame.draw.rect(screen, BLACK_COLOR, button['rect'], 3, 3)
            letter_text = FONT_SIZE_S.render(letter, True, BLACK_COLOR)
            letter_rect = letter_text.get_rect(center=button['rect'].center)
            screen.blit(letter_text, letter_rect)

def endScreen(message):
    screen.fill(WHITE_COLOR)
    msg_text = FONT_SIZE_L.render(message, True, BLACK_COLOR)
    msg_rect = msg_text.get_rect(center=(SCREEN_CENTER, 250))
    screen.blit(msg_text, msg_rect)
    
    word_text = FONT_SIZE_M.render(f"The secre word was: {SECRET_WORD}", True, BLACK_COLOR)
    word_rect = word_text.get_rect(center=(SCREEN_CENTER, 350))
    screen.blit(word_text, word_rect)
    
    screen.blit(restartButtonText, restartButtonOutline)
    pygame.draw.rect(screen, BLACK_COLOR, restartButtonOutline.inflate(5, 5), 2, 3)

# Game Loop
while not EXIT_GAME:
    MOUSE_POS = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            EXIT_GAME = True
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if GAME_STATE == "MENU":
                if basicButtonOutline.collidepoint(MOUSE_POS):
                    init("basic")
                elif intermediateButtonOutline.collidepoint(MOUSE_POS):
                    init("intermediate")
            
            elif GAME_STATE == "PLAYING":
                for button in KEYBOARD_BUTTONS:
                    if button['rect'].collidepoint(MOUSE_POS) and button['letter'] not in GUESSED_LETTERS:
                        letter = button['letter']
                        GUESSED_LETTERS.append(letter)
                        
                        COUNTDOWN_END = pygame.time.get_ticks() + COUNTDOWN_TIME
                        
                        if isLetterInSecretWord(letter, SECRET_WORD):
                            HANGMAN_STATUS += 1
            
            elif GAME_STATE in ["WIN", "LOSS"]:
                if restartButtonOutline.collidepoint(MOUSE_POS):
                    GAME_STATE = "MENU"
    
    # Check Win/Loss conditions
    if GAME_STATE == "PLAYING":
        current_time = pygame.time.get_ticks()
        if current_time >= COUNTDOWN_END:
            HANGMAN_STATUS += 1
            COUNTDOWN_END = current_time + COUNTDOWN_TIME

        if all(char in GUESSED_LETTERS for char in SECRET_WORD):
            GAME_STATE = "WIN"
        elif HANGMAN_STATUS >= 7: 
            GAME_STATE = "LOSS"

    if GAME_STATE == "MENU":
        homeMenu()
    elif GAME_STATE == "PLAYING":
        gameScreen()
    elif GAME_STATE == "WIN":
        endScreen("You Win!")
    elif GAME_STATE == "LOSS":
        endScreen("Game Over!")

    pygame.display.update()
    CLOCK.tick(GAME_FPS)

pygame.quit()
sys.exit()
