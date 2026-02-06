from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random
import sys

WINDOW_W,WINDOW_H=1000,800
GRID_LENGTH=600
rand_var=423
camera_pos=(0,500,500) 
fovY=120 

player_a=0.0
player_b=0.0
player_z=0.0
player_angle=0.0     
player_move_speed=10.0
player_rotate_speed=5.0

bullets=[]
bullet_speed=15.0
bullet_range=500.0

enemy_positions=[]
enemy_radius=30.0
ENEMY_COUNT=5
enemy_speed=1.5

lives=5
points=0
bullet_missed=0
MAX_MISSED=10

cheat_mode=False
camera_follow=False
game_over=False
cheat_vision=False  
quad=None

def draw_text(x,y,text,font=GLUT_BITMAP_HELVETICA_18):
   glColor3f(1,1,1)
   glMatrixMode(GL_PROJECTION)
   glPushMatrix()
   glLoadIdentity()
   gluOrtho2D(0,WINDOW_W,0,WINDOW_H)  
   glMatrixMode(GL_MODELVIEW)
   glPushMatrix()
   glLoadIdentity()
   glRasterPos2f(x,y)
   for ch in text:
      glutBitmapCharacter(font,ord(ch))
   glPopMatrix()
   glMatrixMode(GL_PROJECTION)
   glPopMatrix()
   glMatrixMode(GL_MODELVIEW)


def draw_dynamic_grid():
   cell_size=50  
   for i in range(-GRID_LENGTH,GRID_LENGTH,cell_size):
       for j in range(-GRID_LENGTH,GRID_LENGTH,cell_size):
           glBegin(GL_QUADS)
           
           if (i//cell_size+j//cell_size)%2==0:
               if i<0 and j>=0:
                   glColor3f(1,1,1)  
               elif i>=0 and j<0:
                    glColor3f(1,1,1)  
               else:
                   glColor3f(0.7,0.5,0.95)  
           else:
               if i<0 and j>=0:
                   glColor3f(0.7,0.5,0.95)  
               elif i>=0 and j<=0:
                   glColor3f(0.7,0.5,0.95)  
               else:
                   glColor3f(1,1,1) 
           
           glVertex3f(i,j,0)
           glVertex3f(i+cell_size,j,0)
           glVertex3f(i+cell_size,j+cell_size,0) 
           glVertex3f(i,j+cell_size,0)
           glEnd()

   wall_height=100.0
   CYAN=(0.314,0.871,0.914)  
   GREEN=(0.388,1.000,0.271)  
   BLUE=(0.020,0.094,0.890) 
   WHITE=(1.0,1.0,1.0)       
    
 
   glColor3f(*CYAN)
   glBegin(GL_QUADS)
   glVertex3f(GRID_LENGTH, GRID_LENGTH, 0)
   glVertex3f(GRID_LENGTH, -GRID_LENGTH, 0)
   glVertex3f(GRID_LENGTH, -GRID_LENGTH, wall_height)
   glVertex3f(GRID_LENGTH, GRID_LENGTH, wall_height)
   glEnd()

   glColor3f(*WHITE)
   glBegin(GL_QUADS)
   glVertex3f(-GRID_LENGTH, GRID_LENGTH,0)
   glVertex3f(-GRID_LENGTH, -GRID_LENGTH,0) 
   glVertex3f(-GRID_LENGTH, -GRID_LENGTH,wall_height)
   glVertex3f(-GRID_LENGTH, GRID_LENGTH,wall_height)
   glEnd()
    

   glColor3f(*BLUE)
   glBegin(GL_QUADS) 
   glVertex3f(GRID_LENGTH, GRID_LENGTH,0)
   glVertex3f(-GRID_LENGTH, GRID_LENGTH,0)
   glVertex3f(-GRID_LENGTH, GRID_LENGTH,wall_height)
   glVertex3f(GRID_LENGTH, GRID_LENGTH,wall_height)
   glEnd()
   

   glColor3f(*GREEN)
   glBegin(GL_QUADS)
   glVertex3f(GRID_LENGTH, -GRID_LENGTH,0)
   glVertex3f(-GRID_LENGTH, -GRID_LENGTH,0)
   glVertex3f(-GRID_LENGTH, -GRID_LENGTH,wall_height)
   glVertex3f(GRID_LENGTH, -GRID_LENGTH,wall_height)
   glEnd()


def draw_player():

   glPushMatrix()
   glTranslatef(player_a,player_b,player_z)
    
   glColor3f(0.0,0.0,1.0)  
   glPushMatrix()
   glTranslatef(0,0,15)
   glRotatef(90,1,0,0)  
   gluCylinder(quad,20,20,40,10,10)
   glPopMatrix()
    
   glColor3f(1.0,0.8,0.6)  
   glPushMatrix()
   glTranslatef(0,0,70)
   gluSphere(quad,25,10,10)
   glPopMatrix()
    
   glColor3f(0.3,0.3,0.3)  
   glPushMatrix()
   glRotatef(player_angle,0,0,1)
   glTranslatef(40,0,35)
   glScalef(40,10,10)  
   glutSolidCube(1.0)
   glPopMatrix()
    
   glColor3f(0.5, 0.5, 0.5)  
   glPushMatrix()
   glRotatef(player_angle, 0, 0, 1)
   glTranslatef(70, 0, 35)
   glRotatef(90, 0, 1, 0)  
   gluCylinder(quad, 5, 5, 40, 8, 8)
   glPopMatrix()
 
   glColor3f(0.0, 0.0, 1.0)    
   glPushMatrix()
   glRotatef(30, 0, 0, 1)  
   glTranslatef(25, 0, 35)
   glRotatef(90, 0, 1, 0)
   gluCylinder(quad, 8, 8, 30, 8, 8)
   glPopMatrix()
    

   glPushMatrix()
   glRotatef(-30, 0, 0, 1)  
   glTranslatef(-25, 0, 35)
   glRotatef(90, 0, 1, 0)
   gluCylinder(quad, 8, 8, 30, 8, 8)
   glPopMatrix()
   glColor3f(0.0, 0.0, 0.8)  

   glPushMatrix()
   glTranslatef(12, 0, -20)
   glRotatef(90, 1, 0, 0)
   gluCylinder(quad, 10, 10, 40, 8, 8)
   glPopMatrix()
   
   glPushMatrix()
   glTranslatef(-12, 0, -20)
   glRotatef(90, 1, 0, 0)
   gluCylinder(quad, 10, 10, 40, 8, 8)
   glPopMatrix()
    
   glPopMatrix()


def draw_player_game_over():
   glPushMatrix()
   glTranslatef(player_a, player_b, player_z)
   glRotatef(90, 0, 1, 0)
   
   glColor3f(0.0, 0.0, 1.0)
   glPushMatrix()
   glTranslatef(0, 0, 15)
   glRotatef(90, 0, 1, 0)
   gluCylinder(quad, 20, 20, 40, 10, 10)
   glPopMatrix()
      
   glColor3f(1.0, 0.8, 0.6)
   glPushMatrix()
   glTranslatef(20, 0, 70)
   gluSphere(quad, 25, 10, 10)
   glPopMatrix()

   glColor3f(0.0, 0.0, 0.8)
   glPushMatrix()
   glTranslatef(0, 12, -20)
   glRotatef(90, 0, 1, 0)
   gluCylinder(quad, 10, 10, 40, 8, 8)
   glPopMatrix()
    
   glPopMatrix()


def draw_enemies():
  for enemy in enemy_positions:
      ex, ey, ez, phase, _ = enemy
      pulsate = 1.0 + 0.2 * math.sin(phase)

      glPushMatrix()
      glTranslatef(ex, ey, ez)
      glColor3f(1.0, 0.0, 0.0)  
      glPushMatrix()
      gluSphere(quad, enemy_radius * pulsate, 15, 15)
      glPopMatrix() 
      glColor3f(1.0, 1.0, 0.0)  
      glPushMatrix() 
      glTranslatef(0, 0, enemy_radius + 10)
      gluSphere(quad, (enemy_radius - 10) * (2.0 - pulsate), 12, 12)
      glPopMatrix()        
      glPopMatrix()


def draw_bullets():
   for bullet in bullets:
       bx, by, bz, angle, _ = bullet
       glPushMatrix()
       glTranslatef(bx, by, bz)
       glRotatef(angle, 0, 0, 1)        
       glColor3f(1.0, 1.0, 0.0) 
       glutSolidCube(8.0)        
       glPopMatrix()


def spawn_enemies():
   global enemy_positions
   enemy_positions = []   
   for _ in range(ENEMY_COUNT):
       
       while True:
           x = random.uniform(-GRID_LENGTH + 50, GRID_LENGTH - 50)
           y = random.uniform(-GRID_LENGTH + 50, GRID_LENGTH - 50)
           distance = math.sqrt((x - player_a)**2 + (y - player_b)**2)
           if distance > 100:  
               break
       phase = random.uniform(0, 2 * math.pi)
       enemy_positions.append([x, y, 0.0, phase, 0])


def restart_game():
   global lives,points,bullet_missed,bullets
   global player_a,player_b,player_angle,game_over
   global cheat_mode,camera_follow,cheat_vision
    
   lives=5
   points=0
   bullet_missed=0
   bullets=[]
    
   player_a=0.0
   player_b=0.0
   player_angle=0.0
    
   cheat_mode=False
   camera_follow=False
   cheat_vision=False
   game_over=False   
   spawn_enemies()

def fire_bullet():
   if game_over:
       return

   rad=math.radians(player_angle)
   bullet_x=player_a+110*math.cos(rad)
   bullet_y=player_b+110*math.sin(rad)
   bullet_z=player_z+35  
   bullets.append([bullet_x,bullet_y,bullet_z,player_angle,0.0])

def move_bullets(): 
   global bullets,bullet_missed
   bullets_to_remove=[]
   
   for i, bullet in enumerate(bullets):
       bx,by,bz,angle,distance=bullet

       rad=math.radians(angle)
       bx+=bullet_speed*math.cos(rad)
       by+=bullet_speed*math.sin(rad)
       distance +=bullet_speed
        
       bullets[i]=[bx,by,bz,angle,distance]
       if (distance>bullet_range or 
           abs(bx)>GRID_LENGTH-5 or 
           abs(by)>GRID_LENGTH-5): 
           bullets_to_remove.append(i)
           bullet_missed+=1

   for i in sorted(bullets_to_remove,reverse=True):
       bullets.pop(i)


def move_enemies():
   global enemy_positions,lives
    
   for i, enemy in enumerate(enemy_positions):
       ex,ey,ez,phase,timer=enemy

       phase+=0.05
       if phase>2*math.pi:
           phase-=2*math.pi
    
       dx=player_a-ex
       dy=player_b-ey
       distance=math.sqrt(dx*dx+dy*dy)
        
       if distance>0:
           dx/=distance
           dy/=distance
           ex+=dx*enemy_speed
           ey+=dy*enemy_speed

       enemy_positions[i]=[ex,ey,ez,phase,timer]

       if distance<enemy_radius+25: 
           lives-=1
           while True:
               new_x=random.uniform(-GRID_LENGTH+50,GRID_LENGTH-50)
               new_y=random.uniform(-GRID_LENGTH+50,GRID_LENGTH-50)
               new_dist=math.sqrt((new_x-player_a)**2+(new_y-player_b)**2)
               if new_dist>150:
                   break
           
           enemy_positions[i]=[new_x,new_y,ez,phase, 0]


def check_collisions():
   global points, bullets, enemy_positions    
   bullets_to_remove=[]   
   for i, bullet in enumerate(bullets):
       bx,by,bz, _,_=bullet
       
       for j,enemy in enumerate(enemy_positions):
           ex,ey,ez, _,_=enemy
           dx=bx-ex
           dy=by-ey
           distance=math.sqrt(dx*dx+dy*dy)
           if distance<enemy_radius:
              points+=1
              bullets_to_remove.append(i)
              
              while True:
                   new_x=random.uniform(-GRID_LENGTH+50,GRID_LENGTH-50)
                   new_y=random.uniform(-GRID_LENGTH+50,GRID_LENGTH-50)
                   new_dist=math.sqrt((new_x-player_a)**2+(new_y-player_b)**2)
                   if new_dist>150:
                       break
               
              enemy_positions[j][0]=new_x
              enemy_positions[j][1]=new_y
              enemy_positions[j][3]=random.uniform(0,2*math.pi) 
           break

   for i in sorted(bullets_to_remove,reverse=True):
       if i<len(bullets):
           bullets.pop(i)


def cheat_mode_logic():
    global player_angle,cheat_vision
    
    if not cheat_mode:
        return
    player_angle=(player_angle+2.0)%360.0
    
    rad=math.radians(player_angle)
    gun_dx=math.cos(rad)
    gun_dy=math.sin(rad)
    
    enemy_in_sight=False
    
    for enemy in enemy_positions:
        ex,ey,_,_,_=enemy
 
        dx=ex-player_a
        dy=ey-player_b
        distance=math.sqrt(dx*dx+dy*dy)
        
        if distance>0:
            dx/=distance
            dy/=distance
            
            dot=gun_dx*dx+gun_dy*dy
            angle_diff=math.degrees(math.acos(max(-1,min(1,dot))))

            if angle_diff < 15 and distance<300:
                enemy_in_sight=True
                break
       
    if enemy_in_sight and random.random()<0.3:  
        fire_bullet()

def setupCamera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(fovY,1.25,0.1,1500)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    cx,cy,cz=camera_pos
    
    if camera_follow:
        if cheat_mode and cheat_vision:
            gluLookAt(player_a,player_b,300,  
                      player_a,player_b,0,    
                      1,0,0)                 
        else:
            rad=math.radians(player_angle)
            cam_x=player_a-100*math.cos(rad)
            cam_y=player_b-100*math.sin(rad)
            cam_z=player_z+50
            
            gluLookAt(cam_x,cam_y,cam_z,     
                      player_a,player_b,player_z+20,  
                      0,0,1)                
    else:
        gluLookAt(cx,cy,cz,    
                  0,0,0,       
                  0,0,1)      


def keyboardListener(key,x,y):
   global player_a,player_b,player_angle
   global cheat_mode,camera_follow,cheat_vision,game_over
   
   if game_over and key==b'r':
       restart_game()
       return
   
   if game_over:
       return
   
   rad=math.radians(player_angle)
   
   if key==b'w':  
       player_a+=player_move_speed*math.cos(rad)
       player_b+=player_move_speed*math.sin(rad)
       player_a=max(-GRID_LENGTH+50,min(GRID_LENGTH-50,player_a))  
       player_b=max(-GRID_LENGTH+50,min(GRID_LENGTH-50,player_b))
    
   elif key==b's': 
       player_a-=player_move_speed*math.cos(rad)
       player_b-=player_move_speed*math.sin(rad)
       player_a=max(-GRID_LENGTH+50,min(GRID_LENGTH-50,player_a))
       player_b=max(-GRID_LENGTH+50,min(GRID_LENGTH-50,player_b))
    
   elif key==b'a': 
       player_angle +=player_rotate_speed
   
   elif key==b'd':  
       player_angle -=player_rotate_speed
   elif key==b'c':  
       cheat_mode=not cheat_mode
   
   elif key==b'v':  
       if cheat_mode:
           cheat_vision=not cheat_vision
   
   elif key==b'r':  
       restart_game()


def specialKeyListener(key,x,y):
   global camera_pos   
   cx,cy,cz=camera_pos
   
   if key==GLUT_KEY_UP:    
       cz+=20
   
   elif key==GLUT_KEY_DOWN:  
       cz-=20
   
   elif key==GLUT_KEY_LEFT: 
       angle=math.atan2(cy,cx)
       radius=math.sqrt(cx*cx+cy*cy)
       angle+=0.1  
       cx=radius*math.cos(angle)
       cy=radius*math.sin(angle)
   
   elif key == GLUT_KEY_RIGHT:  
       angle = math.atan2(cy, cx)
       radius = math.sqrt(cx*cx + cy*cy)
       angle -= 0.1  
       cx = radius * math.cos(angle) 
       cy = radius * math.sin(angle)

   cz = max(100, min(1000, cz))
   camera_pos = (cx, cy, cz)


def mouseListener(button, state, x, y):
   if game_over:
       return
   if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
       fire_bullet()
   elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
       global camera_follow
       camera_follow = not camera_follow


def idle():
   global game_over   
   if not game_over:
       cheat_mode_logic()
       move_bullets()
       move_enemies()
       check_collisions()
       if lives <= 0 or bullet_missed >= MAX_MISSED:
           game_over = True
   glutPostRedisplay()


def showScreen():
   glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
   glLoadIdentity()
   glViewport(0, 0, WINDOW_W, WINDOW_H)
   setupCamera()
   glPointSize(20)
   glBegin(GL_POINTS)
   glVertex3f(-GRID_LENGTH, GRID_LENGTH, 0)
   glEnd()
   
   draw_dynamic_grid()
    
   if not game_over:
       draw_player()
   else:
       draw_player_game_over()
   
   draw_enemies()
   draw_bullets()

   draw_text(10, WINDOW_H - 30, f"Player Life Remaining: {lives}")
   draw_text(10, WINDOW_H - 60, f"Game Score: {points}")
   draw_text(10, WINDOW_H - 90, f"Player Bullet Missed: {bullet_missed}")
   draw_text(10, WINDOW_H - 120, f"Cheat Mode (C): {'ON' if cheat_mode else 'OFF'}")
   draw_text(10, WINDOW_H - 150, f"Camera Follow (Right Click): {'ON' if camera_follow else 'OFF'}")
    
   if cheat_mode:
       draw_text(10,WINDOW_H-180, f"Cheat Vision (V): {'ON' if cheat_vision else 'OFF'}")   
   if game_over:
       text_width=len("GAME OVER")*9  
       draw_text(WINDOW_W/2-text_width/2, WINDOW_H/2+30,"GAME OVER")
       draw_text(WINDOW_W/2-150, WINDOW_H/2-10,"Press 'R' to restart")
        
       if lives <= 0:
           draw_text(WINDOW_W/2-120,WINDOW_H/2-40,"You ran out of lives!")
       else:
           draw_text(WINDOW_W/2-120,WINDOW_H/2-40,"You missed too many bullets!")
   glutSwapBuffers()


def main():

   global quad
    
   glutInit(sys.argv)
   glutInitDisplayMode(GLUT_DOUBLE|GLUT_RGB|GLUT_DEPTH)
   glutInitWindowSize(WINDOW_W,WINDOW_H)
   glutInitWindowPosition(0, 0)
   wind=glutCreateWindow(b"Bullet Frenzy-3D OpenGL Game")
   quad=gluNewQuadric()

   glEnable(GL_DEPTH_TEST)
   glClearColor(0.05,0.05,0.08,1.0)
   restart_game()
   
   glutDisplayFunc(showScreen)
   glutKeyboardFunc(keyboardListener)
   glutSpecialFunc(specialKeyListener)
   glutMouseFunc(mouseListener)
   glutIdleFunc(idle)
   glutMainLoop()


if __name__ == "__main__":
    main()