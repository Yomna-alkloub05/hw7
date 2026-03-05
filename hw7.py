from graphics import *

win = GraphWin('Face', 300, 250)
head = Circle(Point(150,130), 80)
head.setFill("lightblue")
head.draw(win)
eye1 = Circle(Point(120,90), 10)
eye1.setFill("pink")
eye1.draw(win)

eye2 = Circle(Point(180,90), 10)
eye2.setFill("pink")
eye2.draw(win)

mouth = Circle(Point(150,150), 40) 
mouth.setOutline("black")
mouth.setWidth(4)
mouth.draw(win)

rec = Rectangle(Point(90,100), Point(200,160)) 
rec.setFill("lightblue")
rec.setOutline("lightblue")
rec.draw(win)



win.getMouse()
win.close()