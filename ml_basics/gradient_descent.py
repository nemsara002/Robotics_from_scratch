w=0.0
lr=0.1

for step in range(50):
    slope=2*(w-3)
    w=w-lr*slope
    print(step+1,w)