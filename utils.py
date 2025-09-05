import random
import string

SCREEN_WIDTH = 800
SCREE_HEIGHT = 800
LETTERS = list(string.ascii_uppercase)

# Word lists for basic and intermediate game
WORDS = {
    "basic": [
        "CAT",
        "SUN",
        "CUP",
        "BALL",
        "TREE",
        "FISH",
        "BOOK",
        "DUCK",
        "STAR",
        "CAKE",
        "APPLE",
        "SMILE",
        "HAPPY",
        "EARTH",
        "WATER",
        "HEART",
        "HOUSE",
        "MOUSE",
        "BIRD",
        "LIGHT" "ORANGE",
        "BANANA",
        "GUITAR",
        "PURPLE",
        "YELLOW",
        "CIRCLE",
        "WINDOW",
        "CAMERA",
        "CHOICE",
        "DOCTOR",
        "FAMILY",
        "GARDEN",
        "ISLAND",
        "JUNGLE",
        "KITCHEN",
        "PENCIL",
        "RABBIT",
        "SUMMER",
        "WINTER",
        "BICYCLE",
        "BUTTER",
        "COMPUTER",
        "DIAMOND",
        "ELEPHANT",
        "ZEBRA",
    ],
    "intermediate": [
        "JOURNEY",
        "MYSTERY",
        "LIBRARY",
        "VICTORY",
        "DIAMOND",
        "BICYCLE",
        "CHOCOLATE",
        "KNOWLEDGE",
        "LANGUAGE",
        "TREASURE",
        "CASTLE",
        "FOREST",
        "GUITAR",
        "CAMERA",
        "ENGINE",
        "PUZZLE",
        "SHADOW",
        "SILENCE",
        "VILLAGE",
        "WIZARD",
        "YESTERDAY",
        "BLANKET",
        "FEATHER",
        "HARMONY",
        "ZODIAC",
        "BACKPACK",
        "BOTTLE",
        "CELEBRATE",
        "COURAGE",
        "CURIOUS",
        "EXPLORE",
        "GALAXY",
        "HIGHWAY",
        "HORIZON",
        "JIGSAW",
        "MEADOW",
        "MEMORY",
        "MUSEUM",
        "OXYGEN",
        "PANCAKE",
        "POCKET",
        "PROMISE",
        "QUARTZ",
        "RHYTHM",
        "SCISSORS",
        "SPAGHETTI",
        "STADIUM",
        "VOLCANO",
        "WHISPER",
        "WONDER",
    ],
}


def getScreenCenter(screenWidth):
    return screenWidth / 2


def getSecretWord(difficulty):
    return random.choice(WORDS[difficulty])


def isLetterInSecretWord(letter, SECRET_WORD):
    return letter not in SECRET_WORD
