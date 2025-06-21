MAP_WIDTH = 0
MAP_HEIGHT = 0
LON_MIN, LON_MAX = -16.659, 53.477 
LAT_MIN, LAT_MAX = 29.696, 70.97

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
ANIMATION_DELAY = 0 #0 si desactivé 4 sinon
NOMBRE_MAXIMUM_ESCALE = 10
HOVER_CHECK_DELAY = 80 # au lieu de faire toutes les X frames, on fait toutes le X ms, c'est un peu mieux en cas de lag etc
MAX_ZOOM = 5
MIN_ZOOM = 1
INIT_ZOOM = 2

SPLASH_SCREEN_DURATION = 0 # init 5
START_ANIMATION = 0 # init 4

SHOWFPS = False # constante pour acceder au debut facilement
FPS = 60
def setMapWidth(width):
    global MAP_WIDTH
    MAP_WIDTH = width

def setMapHeight(height):
    global MAP_HEIGHT
    MAP_HEIGHT = height