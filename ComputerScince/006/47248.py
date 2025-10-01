import turtle as t
t.tracer(0)
scale = 30
for k in range(7):
    t.forward(10*scale)
    t.rt(90)
t.up()
for x in range(-15, 15):
    for y in range(-15, 15):
        t.setposition(x*scale, y*scale)
        t.dot(4, 'red')
t.done()