#lcc maze 1
import turtle as t
import random as r

def screen() : 
 screen = t.Screen()
 screen.bgcolor("purple")

def column_setup():
 columns = {}
 for x in range(1, 7):
  columns[x] = {}
  for i in range(1, 7):
   columns[x][i] = r.randint(0,1)
 return columns

def row_setup():
 rows = {}
 for x in range(1, 7):
  rows[x] = {}
  for i in range(1, 7):
   rows[x][i] = r.randint(0,1)
 return rows

def square():
 square =t.Turtle()
 square.width(5)
 square.teleport(-300,300)
 for i in range(4):
  square.fd(600)
  square.right(90)

def maze():
 rows = row_setup()
 columns = column_setup()
 t.tracer(0)
 screen()
 square()

def draw_maze(rows,columns):
 for item in rows.values():
  for subitem in item.values():
   if subitem == 1:
    t.pendown()

# for moving the turtle down: t.teleport(-300, t.ycor()-100)

 t.update()
 t.done()

maze()

