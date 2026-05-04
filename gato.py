import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

def draw_cat():
    
    glBegin(GL_POLYGON)
    glColor3f(0.1, 0.1, 0.1)  
    segments = 30
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.28, math.sin(angle) * 0.22)
    glEnd()
   
    glBegin(GL_POLYGON)
    glColor3f(0.1, 0.1, 0.1) 
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.18 + 0.0, math.sin(angle) * 0.18 + 0.38)
    glEnd()
  
    glBegin(GL_POLYGON)
    glColor3f(1.0, 1.0, 1.0)  
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.12, math.sin(angle) * 0.10 - 0.02)
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(0.1, 0.1, 0.1)
    glVertex2f(-0.12, 0.50)
    glVertex2f(-0.18, 0.70)
    glVertex2f(-0.03, 0.58)
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(0.1, 0.1, 0.1)
    glVertex2f(0.12, 0.50)
    glVertex2f(0.18, 0.70)
    glVertex2f(0.03, 0.58)
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(0.9, 0.6, 0.6)
    glVertex2f(-0.12, 0.52)
    glVertex2f(-0.16, 0.66)
    glVertex2f(-0.05, 0.58)
    glEnd()
 
    glBegin(GL_TRIANGLES)
    glColor3f(0.9, 0.6, 0.6)
    glVertex2f(0.12, 0.52)
    glVertex2f(0.16, 0.66)
    glVertex2f(0.05, 0.58)
    glEnd()
  
    glBegin(GL_POLYGON)
    glColor3f(1.0, 1.0, 1.0)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.04 - 0.07, math.sin(angle) * 0.04 + 0.40)
    glEnd()
 
    glBegin(GL_POLYGON)
    glColor3f(1.0, 1.0, 1.0)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.04 + 0.07, math.sin(angle) * 0.04 + 0.40)
    glEnd()
 
    glBegin(GL_POLYGON)
    glColor3f(0.05, 0.05, 0.05)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.02 - 0.07, math.sin(angle) * 0.03 + 0.40)
    glEnd()
   
    glBegin(GL_POLYGON)
    glColor3f(0.05, 0.05, 0.05)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.02 + 0.07, math.sin(angle) * 0.03 + 0.40)
    glEnd()
  
    glBegin(GL_TRIANGLES)
    glColor3f(0.95, 0.5, 0.55)
    glVertex2f(0.0,  0.33)
    glVertex2f(-0.03, 0.30)
    glVertex2f(0.03, 0.30)
    glEnd()
   
    glLineWidth(5)
    glBegin(GL_LINE_STRIP)
    glColor3f(0.1, 0.1, 0.1)
    glVertex2f(0.28, -0.15)
    glVertex2f(0.48, -0.30)
    glVertex2f(0.55, -0.10)
    glVertex2f(0.45,  0.05)
    glEnd()
  
    glBegin(GL_POLYGON)
    glColor3f(0.1, 0.1, 0.1)
    glVertex2f(-0.18, -0.18)
    glVertex2f(-0.22, -0.18)
    glVertex2f(-0.24, -0.42)
    glVertex2f(-0.16, -0.42)
    glEnd()

    glBegin(GL_POLYGON)
    glColor3f(0.1, 0.1, 0.1)
    glVertex2f(0.18, -0.18)
    glVertex2f(0.22, -0.18)
    glVertex2f(0.24, -0.42)
    glVertex2f(0.16, -0.42)
    glEnd()
  
    glBegin(GL_POLYGON)
    glColor3f(1.0, 1.0, 1.0)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.05 - 0.20, math.sin(angle) * 0.03 - 0.42)
    glEnd()
  
    glBegin(GL_POLYGON)
    glColor3f(1.0, 1.0, 1.0)
    for i in range(segments):
        angle = 2 * math.pi * i / segments
        glVertex2f(math.cos(angle) * 0.05 + 0.20, math.sin(angle) * 0.03 - 0.42)
    glEnd()
   
    glLineWidth(1)
    glBegin(GL_LINES)
    glColor3f(0.9, 0.9, 0.9)
    glVertex2f(-0.04, 0.31); glVertex2f(-0.24, 0.34)
    glVertex2f(-0.04, 0.30); glVertex2f(-0.24, 0.28)
    glVertex2f(-0.04, 0.29); glVertex2f(-0.24, 0.22)
    glEnd()
   
    glBegin(GL_LINES)
    glColor3f(0.9, 0.9, 0.9)
    glVertex2f(0.04, 0.31); glVertex2f(0.24, 0.34)
    glVertex2f(0.04, 0.30); glVertex2f(0.24, 0.28)
    glVertex2f(0.04, 0.29); glVertex2f(0.24, 0.22)
    glEnd()
   
    glPointSize(4)
    glBegin(GL_POINTS)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(-0.06, 0.415)
    glVertex2f(0.08,  0.415)
    glEnd()

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Gatito Negro y Blanco - OpenGL")
    gluOrtho2D(-1, 1, -1, 1)

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                return

        glClearColor(0.15, 0.15, 0.20, 1.0)  
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_cat()
        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    main()