#lcc maze 1
import turtle as t
import random as r

def screen() : 
 screen = t.Screen()
 screen.bgcolor("purple")


colums = []

def row():
 rows = {}
 for x in range(6):
  rows[x] = {}
  for i in range(6):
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
 screen()
 square()

print(setup_lists())