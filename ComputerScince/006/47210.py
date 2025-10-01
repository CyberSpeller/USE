import turtle as t
scale = 30
t.tracer(0)
for k in range(6):
    t.forward(10*scale)
    t.lt(120)
t.up()
for x in range(-5, 15):
    for y in range(-5, 15):
        t.setposition(x*scale, y*scale)
        t.dot(4, 'red')
t.done()