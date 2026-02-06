""" 
Lane Escape - 3D Endless Runner
A/Left: move left, D/Right: move right, Space/Click: jump
X: switch character, C: cheat mode, R: restart
""" 
from OpenGL.GL import * 
from OpenGL.GLU import * 
from OpenGL.GLUT import * 
import math 
import random 
import time 

# window
W_WIDTH = 1024 
W_HEIGHT = 768 

# game variables
state = "menu"  # menu, playing, game_over
gameOver = False 
score = 0 
lives = 3 
maxLives = 5 

# player variables
lane = 0  # -2 left, 0 middle, 2 right
isMale = True  # character gender
jumping = False 
jumpV = 0  # jump velocity
playerY = 0  # y position when jumping
JUMP = 0.25  # jump power
GRAV = 0.015  # gravity

cheat = False  # cheat mode on/off
anim_t = 0  # animation timer
menu_t = 0  # menu animation timer

# speed
baseSpd = 0.15 
maxSpd = 0.35 
spd = baseSpd 

# camera
camDist = 10 
camH = 5 
camAngle = 30 

btnHover = False  # button hover state

# fps control
lastTime = 0
FPS = 60
frameT = 1.0 / FPS

# pixel font for title - each letter is 5x7 grid
letters = {
    'L': [
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,1,1,1,1],
    ],
    'A': [
        [0,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,1,1,1,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
    ],
    'N': [
        [1,0,0,0,1],
        [1,1,0,0,1],
        [1,0,1,0,1],
        [1,0,0,1,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
    ],
    'E': [
        [1,1,1,1,1],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,1,1,1,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,1,1,1,1],
    ],
    'S': [
        [0,1,1,1,1],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [0,1,1,1,0],
        [0,0,0,0,1],
        [0,0,0,0,1],
        [1,1,1,1,0],
    ],
    'C': [
        [0,1,1,1,1],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [0,1,1,1,1],
    ],
    'P': [
        [1,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,1,1,1,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
        [1,0,0,0,0],
    ],
    'R': [
        [1,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,1,1,1,0],
        [1,0,1,0,0],
        [1,0,0,1,0],
        [1,0,0,0,1],
    ],
    'T': [
        [1,1,1,1,1],
        [0,0,1,0,0],
        [0,0,1,0,0],
        [0,0,1,0,0],
        [0,0,1,0,0],
        [0,0,1,0,0],
        [0,0,1,0,0],
    ],
    'G': [
        [0,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,0],
        [1,0,1,1,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [0,1,1,1,0],
    ],
    'M': [
        [1,0,0,0,1],
        [1,1,0,1,1],
        [1,0,1,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
    ],
    'D': [
        [1,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,1,1,1,0],
    ],
    'O': [
        [0,1,1,1,0],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [0,1,1,1,0],
    ],
    'V': [
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [0,1,0,1,0],
        [0,1,0,1,0],
        [0,0,1,0,0],
    ],
    'U': [
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [1,0,0,0,1],
        [0,1,1,1,0],
    ],
    '3': [
        [1,1,1,1,0],
        [0,0,0,0,1],
        [0,0,0,0,1],
        [0,1,1,1,0],
        [0,0,0,0,1],
        [0,0,0,0,1],
        [1,1,1,1,0],
    ],
    ' ': [
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
    ],
}

# game object classes
class GameObject:  # base class
    def __init__(self, x, y, z, ln): 
        self.x = x 
        self.y = y 
        self.z = z 
        self.lane = ln 
        self.on = True  # is active?
     
    def move(self, s):  # update position
        self.z += s 
        if self.z > 5:  # passed player, reset
            self.respawn() 
     
    def respawn(self):  # reset position
        self.z = -50 - random.uniform(0, 30) 
        self.lane = random.choice([-2, 0, 2]) 
        self.x = self.lane 
        self.on = True 
 
class Diamond(GameObject):  # collectible
    def __init__(self): 
        ln = random.choice([-2, 0, 2]) 
        super().__init__(ln, 0.5, -50 - random.uniform(0, 50), ln) 
        self.rot = 0  # rotation angle
     
    def move(self, s): 
        super().move(s) 
        self.rot += 2  # keep spinning
 
class Obstacle(GameObject):  # obstacle block
    def __init__(self): 
        ln = random.choice([-2, 0, 2]) 
        super().__init__(ln, 0.5, -50 - random.uniform(0, 50), ln) 
 
class PowerUp(GameObject):  # heart powerup
    def __init__(self): 
        ln = random.choice([-2, 0, 2]) 
        super().__init__(ln, 0.5, -50 - random.uniform(0, 50), ln) 
        self.pulse = 0  # for pulsing animation
 
class Tree(GameObject):  # decoration
    def __init__(self, side): 
        self.side = side  # -1 left, 1 right
        xpos = side * 4 
        super().__init__(xpos, 0, -50 - random.uniform(0, 50), 0) 
     
    def respawn(self): 
        self.z = -50 - random.uniform(0, 30) 
        self.x = self.side * 4 
 
# create game objects
diamonds = [Diamond() for i in range(8)] 
obstacles = [Obstacle() for i in range(6)] 
powerups = [PowerUp() for i in range(3)] 
treesL = [Tree(-1) for i in range(10)] 
treesR = [Tree(1) for i in range(10)] 

# drawing helper functions
def drawCubeShaded(sz=1, r=1, g=1, b=1):  # cube with fake lighting
    def clamp(v): return max(0, min(1, v))  # keep between 0-1
    glBegin(GL_QUADS) 
    glColor3f(clamp(r * 1), clamp(g * 1), clamp(b * 1))  # front
    glVertex3f(-sz, -sz, sz) 
    glVertex3f(sz, -sz, sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(-sz, sz, sz) 
    glColor3f(clamp(r * 0.6), clamp(g * 0.6), clamp(b * 0.6))  # back darker
    glVertex3f(-sz, -sz, -sz) 
    glVertex3f(-sz, sz, -sz) 
    glVertex3f(sz, sz, -sz) 
    glVertex3f(sz, -sz, -sz) 
    glColor3f(clamp(r * 1.2), clamp(g * 1.2), clamp(b * 1.2))  # top bright
    glVertex3f(-sz, sz, -sz) 
    glVertex3f(-sz, sz, sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(sz, sz, -sz) 
    glColor3f(clamp(r * 0.5), clamp(g * 0.5), clamp(b * 0.5))  # bottom dark
    glVertex3f(-sz, -sz, -sz) 
    glVertex3f(sz, -sz, -sz) 
    glVertex3f(sz, -sz, sz) 
    glVertex3f(-sz, -sz, sz) 
    glColor3f(clamp(r * 0.8), clamp(g * 0.8), clamp(b * 0.8))  # right
    glVertex3f(sz, -sz, -sz) 
    glVertex3f(sz, sz, -sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(sz, -sz, sz) 
    glColor3f(clamp(r * 0.75), clamp(g * 0.75), clamp(b * 0.75))  # left
    glVertex3f(-sz, -sz, -sz) 
    glVertex3f(-sz, -sz, sz) 
    glVertex3f(-sz, sz, sz) 
    glVertex3f(-sz, sz, -sz) 
    glEnd()

def drawCube(sz=1):  # simple cube no shading
    glBegin(GL_QUADS) 
    glVertex3f(-sz, -sz, sz)  # front
    glVertex3f(sz, -sz, sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(-sz, sz, sz) 
    glVertex3f(-sz, -sz, -sz)  # back
    glVertex3f(-sz, sz, -sz) 
    glVertex3f(sz, sz, -sz) 
    glVertex3f(sz, -sz, -sz) 
    glVertex3f(-sz, sz, -sz)  # top
    glVertex3f(-sz, sz, sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(sz, sz, -sz) 
    glVertex3f(-sz, -sz, -sz)  # bottom
    glVertex3f(sz, -sz, -sz) 
    glVertex3f(sz, -sz, sz) 
    glVertex3f(-sz, -sz, sz) 
    glVertex3f(sz, -sz, -sz)  # right
    glVertex3f(sz, sz, -sz) 
    glVertex3f(sz, sz, sz) 
    glVertex3f(sz, -sz, sz) 
    glVertex3f(-sz, -sz, -sz)  # left
    glVertex3f(-sz, -sz, sz) 
    glVertex3f(-sz, sz, sz) 
    glVertex3f(-sz, sz, -sz) 
    glEnd() 
 
def drawSphere(r=1, sl=20, st=20):  # sphere using glu
    q = gluNewQuadric() 
    gluSphere(q, r, sl, st) 
 
def drawCyl(br=1, tr=1, h=1, sl=20):  # cylinder using glu
    q = gluNewQuadric() 
    gluCylinder(q, br, tr, h, sl, 1) 

# 2d drawing for menus
def rect2d(x, y, w, h):  # simple rectangle
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + w, y)
    glVertex2f(x + w, y + h)
    glVertex2f(x, y + h)
    glEnd()

def rectOutline(x, y, w, h, t=2):  # rectangle outline made of 4 rects
    rect2d(x, y + h - t, w, t)  # top
    rect2d(x, y, w, t)  # bottom
    rect2d(x, y, t, h)  # left
    rect2d(x + w - t, y, t, h)  # right

def drawLetter(x, y, char, pxSize, col, outline=None):  # pixel art letter
    if char.upper() not in letters: return 0
    grid = letters[char.upper()]
    if outline:  # draw outline first
        glColor3f(*outline)
        for ri, row in enumerate(grid):
            for ci, px in enumerate(row):
                if px:
                    xx = x + ci * pxSize
                    yy = y - ri * pxSize
                    rect2d(xx - 2, yy - 2, pxSize + 4, pxSize + 4)  # bigger for outline
    glColor3f(*col)  # main letter
    for ri, row in enumerate(grid):
        for ci, px in enumerate(row):
            if px:
                xx = x + ci * pxSize
                yy = y - ri * pxSize
                rect2d(xx, yy, pxSize, pxSize)
    return len(grid[0]) * pxSize

def drawText(x, y, txt, pxSize, col, outline=None, gap=2):  # draw word
    curX = x
    for c in txt:
        if c.upper() in letters:
            w = drawLetter(curX, y, c, pxSize, col, outline)
            curX += w + gap * pxSize
        else:
            curX += 3 * pxSize  # space

def getTextW(txt, pxSize, gap=2):  # calculate text width
    w = 0
    for i, c in enumerate(txt):
        if c.upper() in letters:
            w += len(letters[c.upper()][0]) * pxSize
            if i < len(txt) - 1: w += gap * pxSize
        else:
            w += 3 * pxSize
    return w

def drawBuilding(x, y, w, h, col, winCol=(1, 0.85, 0.4)):  # building with windows
    glColor3f(*col)
    rect2d(x, y, w, h)
    winW = w * 0.15  # window sizes
    winH = h * 0.04
    gapX = w * 0.25
    gapY = h * 0.08
    mX = (w - 3 * winW - 2 * (gapX - winW)) / 2
    mY = h * 0.05
    glColor3f(*winCol)
    for row in range(int(h / (winH + gapY))):
        for col in range(3):
            wx = x + mX + col * gapX
            wy = y + mY + row * gapY
            if wy + winH < y + h - mY: rect2d(wx, wy, winW, winH)

def drawCity():  # city background
    skyCol = [(0.45, 0.55, 0.75), (0.50, 0.60, 0.80), (0.55, 0.65, 0.85), (0.60, 0.70, 0.90)]
    bandH = W_HEIGHT / len(skyCol)
    for i, c in enumerate(skyCol):  # gradient sky
        glColor3f(*c)
        rect2d(0, W_HEIGHT - (i + 1) * bandH, W_WIDTH, bandH)
    glColor3f(0.35, 0.35, 0.35)  # ground
    rect2d(0, 0, W_WIDTH, W_HEIGHT * 0.15)
    # back buildings
    bldgBack = [(0.0, 0.08, 0.55, (0.25, 0.25, 0.28)), (0.07, 0.06, 0.70, (0.30, 0.30, 0.33)),
                (0.12, 0.10, 0.60, (0.28, 0.28, 0.31)), (0.20, 0.07, 0.80, (0.22, 0.22, 0.25)),
                (0.26, 0.09, 0.55, (0.32, 0.32, 0.35)), (0.65, 0.09, 0.55, (0.32, 0.32, 0.35)),
                (0.73, 0.07, 0.80, (0.22, 0.22, 0.25)), (0.79, 0.10, 0.60, (0.28, 0.28, 0.31)),
                (0.88, 0.06, 0.70, (0.30, 0.30, 0.33)), (0.93, 0.08, 0.55, (0.25, 0.25, 0.28))]
    for bx, bw, bh, bc in bldgBack:
        drawBuilding(bx * W_WIDTH, W_HEIGHT * 0.15, bw * W_WIDTH, bh * W_HEIGHT * 0.7, bc, (0.8, 0.7, 0.4))
    # front buildings
    bldgFront = [(0.0, 0.12, 0.50, (0.20, 0.25, 0.35)), (0.10, 0.08, 0.65, (0.35, 0.35, 0.38)),
                 (0.17, 0.11, 0.45, (0.75, 0.55, 0.25)), (0.27, 0.06, 0.75, (0.25, 0.30, 0.40)),
                 (0.60, 0.11, 0.55, (0.25, 0.30, 0.45)), (0.70, 0.08, 0.70, (0.35, 0.35, 0.38)),
                 (0.77, 0.12, 0.50, (0.80, 0.60, 0.25)), (0.88, 0.13, 0.60, (0.20, 0.25, 0.40))]
    for bx, bw, bh, bc in bldgFront:
        drawBuilding(bx * W_WIDTH, W_HEIGHT * 0.15, bw * W_WIDTH, bh * W_HEIGHT * 0.7, bc, (0.95, 0.85, 0.45))
    # center buildings
    bldgCenter = [(0.32, 0.10, 0.70, (0.18, 0.22, 0.35)), (0.40, 0.08, 0.55, (0.70, 0.50, 0.20)),
                  (0.47, 0.08, 0.65, (0.22, 0.27, 0.40)), (0.54, 0.10, 0.55, (0.35, 0.35, 0.38))]
    for bx, bw, bh, bc in bldgCenter:
        drawBuilding(bx * W_WIDTH, W_HEIGHT * 0.15, bw * W_WIDTH, bh * W_HEIGHT * 0.6, bc)

def drawBtn(x, y, w, h, hover=False):  # start button
    glColor3f(0.45, 0.45, 0.48)
    rect2d(x, y, w, h)
    txt = "START GAME"
    tx = x + w / 2 - 55  # approx center
    ty = y + h / 2 - 6
    glColor3f(0.15, 0.15, 0.18)  # shadow
    glRasterPos2f(tx + 2, ty - 2)
    for c in txt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))
    glColor3f(1, 1, 1)  # main text
    glRasterPos2f(tx, ty)
    for c in txt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))

def showMenu():  # main menu screen
    global menu_t
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, W_WIDTH, 0, W_HEIGHT, -1.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    drawCity()
    # title
    title = "LANE ESCAPE"
    pxSz = 8
    titleW = getTextW(title, pxSz)
    titleX = (W_WIDTH - titleW) / 2
    titleY = W_HEIGHT * 0.68
    drawText(titleX, titleY, title, pxSz, (0.35, 0.55, 0.85), (0.15, 0.20, 0.35))
    # subtitle
    sub = "3D ENDLESS RUNNER"
    subSz = 4
    subW = getTextW(sub, subSz)
    subX = (W_WIDTH - subW) / 2
    subY = W_HEIGHT * 0.58
    drawText(subX, subY, sub, subSz, (0.7, 0.7, 0.75), (0.20, 0.25, 0.35))
    # button
    btnW, btnH = 220, 55
    btnX = (W_WIDTH - btnW) / 2
    btnY = W_HEIGHT * 0.40
    drawBtn(btnX, btnY, btnW, btnH, btnHover)
    # blinking text
    if int(menu_t * 2) % 2 == 0:
        txt = "PRESS SPACE TO START"
        glColor3f(0.8, 0.8, 0.6)
        tw = len(txt) * 10
        glRasterPos2f(W_WIDTH / 2 - tw / 2, W_HEIGHT * 0.12)
        for c in txt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def showGameOver():  # game over screen
    global menu_t
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, W_WIDTH, 0, W_HEIGHT, -1.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    drawCity()
    glColor4f(0, 0, 0, 0.5)  # dark overlay
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    rect2d(0, 0, W_WIDTH, W_HEIGHT)
    glDisable(GL_BLEND)
    # game text
    pxSz = 10
    gameW = getTextW("GAME", pxSz)
    gameX = (W_WIDTH - gameW) / 2
    gameY = W_HEIGHT * 0.65
    drawText(gameX, gameY, "GAME", pxSz, (0.9, 0.2, 0.2), (0.3, 0.05, 0.05))
    # over text
    overW = getTextW("OVER", pxSz)
    overX = (W_WIDTH - overW) / 2
    overY = W_HEIGHT * 0.52
    drawText(overX, overY, "OVER", pxSz, (0.9, 0.2, 0.2), (0.3, 0.05, 0.05))
    # score
    scoreTxt = f"SCORE: {score}"
    glColor3f(1, 1, 1)
    tw = len(scoreTxt) * 10
    glRasterPos2f(W_WIDTH / 2 - tw / 2, W_HEIGHT * 0.40)
    for c in scoreTxt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))
    # restart text
    if int(menu_t * 2) % 2 == 0:
        restartTxt = "PRESS R TO RESTART"
        glColor3f(0.9, 0.9, 0.6)
        tw = len(restartTxt) * 10
        glRasterPos2f(W_WIDTH / 2 - tw / 2, W_HEIGHT * 0.25)
        for c in restartTxt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

# character drawing
def drawMale():  # male character
    global anim_t
    glPushMatrix()  # body
    glScalef(0.45, 0.5, 0.3)
    drawCubeShaded(1, 0.2, 0.4, 0.8)
    glPopMatrix()
    glPushMatrix()  # head
    glTranslatef(0, 0.8, 0)
    glColor3f(0.9, 0.7, 0.6)
    drawSphere(0.3)
    glPopMatrix()
    legAng = math.sin(anim_t * 5) * 30  # leg animation
    glPushMatrix()  # left leg
    glTranslatef(-0.15, -1.2, 0)
    glRotatef(legAng, 1, 0, 0)
    glColor3f(0.1, 0.1, 0.3)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.1, 0.1, 0.6)
    glPopMatrix()
    glPushMatrix()  # right leg
    glTranslatef(0.15, -1.2, 0)
    glRotatef(-legAng, 1, 0, 0)
    glColor3f(0.1, 0.1, 0.3)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.1, 0.1, 0.6)
    glPopMatrix()
    armAng = math.sin(anim_t * 5 + math.pi) * 30  # arm animation
    glPushMatrix()  # left arm
    glTranslatef(-0.5, 0.2, 0)
    glRotatef(armAng, 1, 0, 0)
    glColor3f(0.9, 0.7, 0.6)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.08, 0.08, 0.5)
    glPopMatrix()
    glPushMatrix()  # right arm
    glTranslatef(0.5, 0.2, 0)
    glRotatef(-armAng, 1, 0, 0)
    glColor3f(0.9, 0.7, 0.6)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.08, 0.08, 0.5)
    glPopMatrix()

def drawFemale():  # female character
    global anim_t
    glPushMatrix()  # body
    glScalef(0.4, 0.55, 0.3)
    drawCubeShaded(1, 0.8, 0.2, 0.4)
    glPopMatrix()
    glPushMatrix()  # head
    glTranslatef(0, 0.85, 0)
    glColor3f(0.95, 0.75, 0.65)
    drawSphere(0.28)
    glPopMatrix()
    glPushMatrix()  # hair
    glTranslatef(0, 1.05, 0)
    glColor3f(0.2, 0.1, 0.05)
    drawSphere(0.25)
    glPopMatrix()
    legAng = math.sin(anim_t * 5) * 30
    glPushMatrix()  # left leg
    glTranslatef(-0.12, -1.25, 0)
    glRotatef(legAng, 1, 0, 0)
    glColor3f(0.9, 0.7, 0.6)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.09, 0.09, 0.6)
    glPopMatrix()
    glPushMatrix()  # right leg
    glTranslatef(0.12, -1.25, 0)
    glRotatef(-legAng, 1, 0, 0)
    glColor3f(0.9, 0.7, 0.6)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.09, 0.09, 0.6)
    glPopMatrix()
    armAng = math.sin(anim_t * 5 + math.pi) * 30
    glPushMatrix()  # left arm
    glTranslatef(-0.45, 0.25, 0)
    glRotatef(armAng, 1, 0, 0)
    glColor3f(0.95, 0.75, 0.65)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.07, 0.07, 0.5)
    glPopMatrix()
    glPushMatrix()  # right arm
    glTranslatef(0.45, 0.25, 0)
    glRotatef(-armAng, 1, 0, 0)
    glColor3f(0.95, 0.75, 0.65)
    glRotatef(-90, 1, 0, 0)
    drawCyl(0.07, 0.07, 0.5)
    glPopMatrix()

def drawPlayer():  # draw current character
    glPushMatrix() 
    glTranslatef(lane, playerY, 0) 
    if isMale: drawMale()
    else: drawFemale()
    glPopMatrix() 
 
def drawRoad():  # the 3 lane road
    roadLen = 100
    glPushMatrix()
    glColor3f(0.3, 0.3, 0.3)
    glBegin(GL_QUADS)  # road surface
    glVertex3f(-3, -1, -roadLen)
    glVertex3f(3, -1, -roadLen)
    glVertex3f(3, -1, roadLen)
    glVertex3f(-3, -1, roadLen)
    glEnd()
    glPopMatrix()
    hlL = (lane == -2)  # highlight current lane
    hlC = (lane == 0)
    hlR = (lane == 2)
    for i in range(-50, 50, 3):  # lane dividers
        if hlL: glColor3f(1, 1, 0)
        else: glColor3f(1, 1, 1)
        glPushMatrix()
        glTranslatef(-1, -0.99, i)
        glScalef(0.05, 0.01, 0.5)
        drawCube()
        glPopMatrix()
        if hlR: glColor3f(1, 1, 0)
        else: glColor3f(1, 1, 1)
        glPushMatrix()
        glTranslatef(1, -0.99, i)
        glScalef(0.05, 0.01, 0.5)
        drawCube()
        glPopMatrix()
    for i in range(-50, 50, 3):  # center line
        if hlC: glColor3f(1, 1, 0)
        else: glColor3f(1, 1, 1)
        glPushMatrix()
        glTranslatef(0, -0.98, i)
        glScalef(0.08, 0.01, 0.5)
        drawCube()
        glPopMatrix()
    glPushMatrix()  # left sidewalk
    glTranslatef(-3.5, -0.8, 0)
    glScalef(0.5, 0.2, roadLen)
    drawCubeShaded(1.0, 0.6, 0.6, 0.6)
    glPopMatrix()
    glPushMatrix()  # right sidewalk
    glTranslatef(3.5, -0.8, 0)
    glScalef(0.5, 0.2, roadLen)
    drawCubeShaded(1, 0.6, 0.6, 0.6)
    glPopMatrix()
 
def drawDiamond(diamond):  # collectible diamond
    if not diamond.on: return
    glPushMatrix() 
    glTranslatef(diamond.x, diamond.y, diamond.z) 
    glRotatef(diamond.rot, 0, 1, 0) 
    glRotatef(45, 1, 0, 1) 
    glScalef(0.3, 0.3, 0.3) 
    drawCubeShaded(1, 0.0, 1.0, 1.0)  # cyan color
    glPopMatrix() 
 
def drawObstacle(obs):  # obstacle block
    if not obs.on: return
    glPushMatrix() 
    glTranslatef(obs.x, obs.y, obs.z) 
    glScalef(0.5, 0.5, 0.5) 
    drawCubeShaded(1, 0.8, 0.6, 0.2)  # golden brown
    glPopMatrix() 
 
def drawPowerUp(heart):  # heart powerup
    if not heart.on: return
    scale = 1.0 + math.sin(heart.pulse) * 0.1  # pulsing
    glPushMatrix() 
    glTranslatef(heart.x, heart.y, heart.z) 
    glScalef(scale, scale, scale) 
    glColor3f(1, 0, 0)  # red
    glPushMatrix()  # left half
    glTranslatef(-0.15, 0.1, 0) 
    drawSphere(0.2) 
    glPopMatrix() 
    glPushMatrix()  # right half
    glTranslatef(0.15, 0.1, 0) 
    drawSphere(0.2) 
    glPopMatrix() 
    glPushMatrix()  # bottom
    glTranslatef(0, -0.1, 0) 
    glRotatef(45, 0, 0, 1) 
    glScalef(0.2, 0.2, 0.2) 
    drawCubeShaded(1, 1, 0, 0)
    glPopMatrix() 
    glPopMatrix() 
    heart.pulse += 0.1 
 
def drawTree(tree):  # tree decoration
    glPushMatrix() 
    glTranslatef(tree.x, 0, tree.z) 
    glColor3f(0.4, 0.2, 0.1)  # trunk
    glPushMatrix() 
    glRotatef(-90, 1, 0, 0) 
    drawCyl(0.2, 0.2, 1.5) 
    glPopMatrix() 
    glPushMatrix()  # leaves
    glTranslatef(0, 2, 0) 
    glColor3f(0.1, 0.6, 0.1) 
    drawSphere(0.8) 
    glPopMatrix() 
    glPopMatrix() 

# collision check
def checkHit(obj):  # simple distance check
    dist = math.sqrt((lane - obj.x)**2 + (playerY - obj.y)**2 + (0 - obj.z)**2) 
    return dist < 0.7 
 
def update():  # main game loop
    global anim_t, spd, score, lives, gameOver, cheat 
    global jumping, jumpV, playerY, lane, menu_t, lastTime
    
    now = time.time()
    dt = now - lastTime
    if dt < frameT: return  # fps limit
    lastTime = now
    delta = min(dt, 0.05)  # cap delta
    
    menu_t += delta  # update menu timer
    if state == "menu":
        glutPostRedisplay()
        return
    if gameOver: 
        glutPostRedisplay()
        return 
    
    anim_t += delta 
    spd = min(baseSpd + (score / 2000.0), maxSpd)  # increase speed
    curSpd = spd * 2 if cheat else spd  # cheat mode faster
    
    if jumping:  # jump physics
        playerY += jumpV 
        jumpV -= GRAV 
        if playerY <= 0: 
            playerY = 0 
            jumping = False 
            jumpV = 0 
    
    for diamond in diamonds:  # update diamonds
        diamond.move(curSpd) 
        if diamond.on and checkHit(diamond): 
            diamond.on = False 
            score += 10 
            diamond.respawn() 
    
    for obs in obstacles:  # update obstacles
        obs.move(curSpd) 
        if cheat and obs.on:  # auto dodge in cheat mode
            if -5 < obs.z < 2 and obs.lane == lane:
                if lane == 0: lane = -2
                elif lane == -2:
                    if not jumping:
                        ok = True
                        for ob in obstacles:
                            if ob.on and ob.lane == 0 and -3 < ob.z < 2:
                                ok = False
                                break
                        if ok: lane = 0
                        else:
                            jumping = True
                            jumpV = JUMP
                elif lane == 2:
                    if not jumping:
                        ok = True
                        for ob in obstacles:
                            if ob.on and ob.lane == 0 and -3 < ob.z < 2:
                                ok = False
                                break
                        if ok: lane = 0
                        else:
                            jumping = True
                            jumpV = JUMP
        if not cheat and obs.on and checkHit(obs): 
            obs.on = False 
            lives -= 1 
            obs.respawn() 
            if lives <= 0: gameOver = True
    
    for heart in powerups:  # update powerups
        heart.move(curSpd) 
        if heart.on and checkHit(heart): 
            heart.on = False 
            if lives < maxLives: lives += 1 
            heart.respawn() 
    
    for tree in treesL + treesR:  # update trees
        tree.move(curSpd) 
    
    glutPostRedisplay()
 
def restart():  # reset game
    global gameOver, score, lives, lane, jumping, playerY, jumpV, spd, anim_t, state
    gameOver = False 
    score = 0 
    lives = 3 
    lane = 0 
    jumping = False 
    playerY = 0 
    jumpV = 0 
    spd = baseSpd 
    anim_t = 0 
    state = "playing"
    for diamond in diamonds: diamond.respawn()
    for obs in obstacles: obs.respawn()
    for heart in powerups: heart.respawn()
    for tree in treesL + treesR: tree.respawn()

# input handlers
def keyboard(key, x, y): 
    global lane, jumping, jumpV, isMale, cheat, state
    if state == "menu":
        if key == b' ' or key == b'\r': restart()  # start game
        return
    if key == b'a' and lane > -2: lane -= 2  # move left
    elif key == b'd' and lane < 2: lane += 2  # move right
    elif key == b' ' and not jumping:  # jump
        jumping = True 
        jumpV = JUMP 
    elif key == b'x': isMale = not isMale  # switch char
    elif key == b'c': cheat = not cheat  # toggle cheat
    elif key == b'r' and gameOver: restart()  # restart
 
def specialKeys(key, x, y): 
    global lane 
    if state == "menu": return
    if key == GLUT_KEY_LEFT and lane > -2: lane -= 2
    elif key == GLUT_KEY_RIGHT and lane < 2: lane += 2
 
def mouse(btn, st, x, y): 
    global jumping, jumpV, state, btnHover
    if state == "menu":
        if btn == GLUT_LEFT_BUTTON and st == GLUT_DOWN:
            btnW, btnH = 220, 55  # check button click
            btnX = (W_WIDTH - btnW) / 2
            btnY = W_HEIGHT * 0.40
            glY = W_HEIGHT - y  # flip y
            if btnX <= x <= btnX + btnW and btnY <= glY <= btnY + btnH:
                restart()
        return
    if btn == GLUT_LEFT_BUTTON and st == GLUT_DOWN and not jumping:  # jump on click
        jumping = True 
        jumpV = JUMP

def showText(x, y, txt):  # HUD text
    glMatrixMode(GL_PROJECTION) 
    glPushMatrix() 
    glLoadIdentity() 
    glOrtho(0, W_WIDTH, 0, W_HEIGHT, -1.0, 1.0) 
    glMatrixMode(GL_MODELVIEW) 
    glPushMatrix() 
    glLoadIdentity() 
    glColor3f(1, 1, 1) 
    glRasterPos2f(x, y) 
    for c in txt: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c)) 
    glPopMatrix() 
    glMatrixMode(GL_PROJECTION) 
    glPopMatrix() 
    glMatrixMode(GL_MODELVIEW) 
 
def display():  # main render
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT) 
    glLoadIdentity() 
    if state == "menu":
        showMenu()
        glutSwapBuffers()
        return
    gluLookAt(0, camH, camDist, 0, 0, 0, 0, 1, 0)  # camera
    drawRoad() 
    # sort objects by z for proper draw order
    objs = []
    for diamond in diamonds:
        if diamond.on: objs.append((diamond.z, 'diamond', diamond))
    for obs in obstacles:
        if obs.on: objs.append((obs.z, 'obstacle', obs))
    for heart in powerups:
        if heart.on: objs.append((heart.z, 'powerup', heart))
    for tree in treesL + treesR:
        objs.append((tree.z, 'tree', tree))
    objs.append((0, 'player', None))
    objs.sort(key=lambda x: x[0])
    for z, typ, obj in objs:
        if typ == 'diamond': drawDiamond(obj)
        elif typ == 'obstacle': drawObstacle(obj)
        elif typ == 'powerup': drawPowerUp(obj)
        elif typ == 'tree': drawTree(obj)
        elif typ == 'player': drawPlayer()
    # HUD
    showText(10, W_HEIGHT - 30, f"Score: {score}") 
    showText(10, W_HEIGHT - 60, f"Lives: {lives}") 
    showText(10, W_HEIGHT - 90, f"Character: {'Male' if isMale else 'Female'}") 
    if cheat: showText(10, W_HEIGHT - 120, "CHEAT MODE ACTIVE") 
    if gameOver: showGameOver()
    glutSwapBuffers() 
 
def init():  # setup opengl
    glClearColor(0.5, 0.7, 1.0, 1.0)
    glViewport(0, 0, W_WIDTH, W_HEIGHT) 
    glMatrixMode(GL_PROJECTION) 
    glLoadIdentity() 
    gluPerspective(45, W_WIDTH / W_HEIGHT, 0.1, 100.0) 
    glMatrixMode(GL_MODELVIEW)

def main():  # entry point
    glutInit() 
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH) 
    glutInitWindowSize(W_WIDTH, W_HEIGHT) 
    glutCreateWindow(b"Lane Escape - 3D Endless Runner") 
    init() 
    glutDisplayFunc(display) 
    glutKeyboardFunc(keyboard) 
    glutSpecialFunc(specialKeys) 
    glutMouseFunc(mouse) 
    glutIdleFunc(update) 
    glutMainLoop() 
 
if __name__ == "__main__": 
    main()