import turtle as t   #turtle是python内置的一个图形库，可简单的绘制一些二维图形

# 设置画笔
t.pensize(4)
t.hideturtle()
t.colormode(255)
t.color((255, 155, 192), "pink")
t.setup(840, 500)
t.speed(10)

# 绘制鼻子
t.pu()
t.goto(-100, 100)
t.pd()
t.seth(-30)
t.begin_fill()
a = 0.4
for i in range(120):
    if 0 <= i < 30 or 60 <= i < 90:
        a += 0.08
        t.lt(3)
        t.fd(a)
    else:
        a -= 0.08
        t.lt(3)
        t.fd(a)
t.end_fill()

# 绘制头部
t.color((255, 155, 192), "pink")
t.pu()
t.seth(90)
t.fd(41)
t.seth(0)
t.fd(0)
t.pd()
t.begin_fill()
t.seth(180)
t.circle(300, -30)
t.circle(100, -60)
t.circle(80, -100)
t.circle(150, -20)
t.circle(60, -95)
t.seth(161)
t.circle(-300, 15)
t.end_fill()

# 绘制耳朵
def draw_ear():
    t.color((255, 155, 192), "pink")
    t.begin_fill()
    t.seth(100)
    t.circle(-50, 50)
    t.circle(-10, 120)
    t.circle(-50, 54)
    t.end_fill()

draw_ear()
t.pu()
t.seth(90)
t.fd(-12)
t.seth(0)
t.fd(30)
draw_ear()

# 绘制眼睛
def draw_eye():
    t.color((255, 155, 192), "white")
    t.begin_fill()
    t.circle(15)
    t.end_fill()
    t.color("black")
    t.begin_fill()
    t.circle(3)
    t.end_fill()

draw_eye()
t.pu()
t.seth(90)
t.fd(-25)
draw_eye()

# 绘制腮红
def draw_cheek():
    t.color((255, 155, 192))
    t.begin_fill()
    t.circle(30)
    t.end_fill()

draw_cheek()

# 绘制嘴巴
def draw_mouth():
    t.color(239, 69, 19)
    t.seth(-80)
    t.circle(30, 40)
    t.circle(40, 80)

draw_mouth()

# 绘制身体
def draw_body():
    t.color("red", (255, 99, 71))
    t.begin_fill()
    t.seth(-130)
    t.circle(100, 10)
    t.circle(300, 30)
    t.seth(0)
    t.fd(230)
    t.seth(90)
    t.circle(300, 30)
    t.circle(100, 3)
    t.color((255, 155, 192), (255, 100, 100))
    t.seth(-135)
    t.circle(-80, 63)
    t.circle(-150, 24)
    t.end_fill()

draw_body()

# 绘制手
def draw_hand():
    t.color((255, 155, 192))
    t.seth(-160)
    t.circle(300, 15)

draw_hand()
t.pu()
t.seth(90)
t.fd(15)
t.seth(0)
t.fd(0)
draw_hand()

# 绘制脚
def draw_foot():
    t.pensize(10)
    t.color((240, 128, 128))
    t.seth(-90)
    t.fd(40)
    t.seth(-180)
    t.color("black")
    t.pensize(15)
    t.fd(20)

draw_foot()
t.pu()
t.seth(90)
t.fd(40)
t.seth(0)
t.fd(90)
draw_foot()

# 绘制尾巴
def draw_tail():
    t.pensize(4)
    t.color((255, 155, 192))
    t.circle(70, 20)
    t.circle(10, 330)
    t.circle(70, 30)

draw_tail()

t.done()
