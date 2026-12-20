"""A six-block municipal race to the last portable bathroom in town."""

# Left edge and lane. Hurdles span both lanes.
route = (
    ((88,'near'),(184,'jump'),(304,'far'),(416,'jump')),
    ((104,'jump'),(224,'far'),(328,'near'),(424,'jump')),
    ((80,'far'),(192,'near'),(288,'jump'),(400,'far')),
    ((96,'jump'),(200,'near'),(312,'jump'),(408,'far')),
    ((88,'near'),(192,'far'),(296,'jump'),(408,'near')),
    ((88,'jump'),(208,'near'),(312,'far'),(400,'jump')),
)

def street(n,canvas,rect,ellipse,polygon):
    p=canvas(512,256)
    def b(x,y,w,h,c): rect(p,x,y,w,h,c)
    def e(x,y,w,h,c): ellipse(p,x,y,w,h,c)
    def poly(points,c): polygon(p,points,c)
    b(0,0,512,256,1)
    b(0,44,512,72,6)
    b(0,72,512,40,7)
    for x in range(24,500,128):
        e(x,60,19,3,8)
        e(x+5,57,9,5,8)
    for x in range(0,512,16):
        y=80-((x//16*7+n*5)%4)*5
        b(x,y,16,38,5)
        for dx in (3,9): b(x+dx,y+4,3,4,7)
    b(0,104,512,9,9)
    def tree(x):
        b(x-3,78,6,34,2)
        for dx,dy,r in ((-10,85,12),(10,85,12),(0,74,16)):
            e(x+dx,dy,r,r,9)
            e(x+dx-2,dy-4,r-3,r-4,10)
            e(x+dx-5,dy-7,5,3,11)
    for x in range(0,512,128):
        if n==0:
            b(x+16,75,72,37,12)
            b(x+21,65,8,16,3)
            poly([(x+9,79),(x+52,55),(x+95,79)],2)
            poly([(x+16,76),(x+52,57),(x+88,76)],13)
            for dx in (23,60):
                b(x+dx,84,18,16,8)
                b(x+dx+2,86,14,12,4)
                b(x+dx+8,86,2,12,8)
            b(x+44,89,12,23,2)
            b(x+46,92,8,8,7)
            tree(x+105)
        elif n==1:
            tree(x+24)
            tree(x+52)
            for dx in (80,112): b(x+dx,97,4,15,2)
            for y in (90,96,102):
                b(x+76,y,44,5,2)
                b(x+76,y,44,2,12)
        elif n==2:
            b(x+8,64,112,48,3)
            b(x+6,62,116,5,2)
            for dx in (16,56,88):
                b(x+dx,80,24,32,2)
                b(x+dx+2,82,20,28,5)
                b(x+dx+3,85,4,18,7)
            for dx in range(8,120,8):
                c=8 if dx%16 else 14
                b(x+dx,68,8,10,c)
                e(x+dx+4,78,4,3,c)
        elif n==3:
            b(x+12,58,12,40,3)
            b(x+10,56,16,5,2)
            for dx in (0,64):
                poly([(x+dx,84),(x+dx+63,60),(x+dx+63,84)],2)
                b(x+dx,84,64,28,3)
                for j in range(4): b(x+dx+5+j*14,88,10,12,12)
        elif n==4:
            b(x+8,60,6,54,2)
            b(x+6,60,10,3,8)
            b(x+14,63,26,16,14)
            b(x+14,69,26,4,8)
            for j in range(3):
                b(x+24,84+j*10,96,6,3)
                for k in range(6):
                    xx=x+32+k*15
                    b(xx-5,78+j*10,10,8,(10,14,12,5)[(j+k)%4])
                    e(xx,75+j*10,4,4,12)
                    b(xx-4,71+j*10,8,3,2)
        else:
            for dx in range(0,128,16):
                b(x+dx,48,16,2,2)
                poly([(x+dx,50),(x+dx+14,50),(x+dx+7,61)],14 if dx%32 else 12)
            if x<384: tree(x+24)
            # Portable toilets with a crescent cutout and an occupancy latch.
            for dx in (56,96):
                b(x+dx-2,65,34,48,2)
                b(x+dx-3,63,36,5,8)
                b(x+dx,69,30,42,5)
                b(x+dx+4,72,22,38,4)
                e(x+dx+15,80,6,6,8)
                e(x+dx+18,78,5,5,4)
                b(x+dx+20,92,5,3,11 if x==384 and dx==96 else 14)
    for y,h,c in ((112,3,8),(115,3,4),(118,54,3),(172,3,4),(175,1,8)):
        b(0,y,512,h,c)
    for x in range(0,512,64):
        b(x,142,28,2,4)
        b(x,116,1,2,2)
    if n==5:
        for j in range(14):
            for i in range(3): b(492+i*4,118+j*4,4,4,8 if (i+j)%2 else 2)
    barriers=[]
    for x,lane in route[n]:
        if lane=='jump':
            barriers.append((x,x+23,118,166,18))
            for y in (120,140,160):
                b(x-2,y-10,28,12,2)
                b(x,y-8,24,7,8)
                for dx in (1,9,17):
                    for j in range(7): b(x+dx+3-j//2,y-8+j,4,1,13)
                for dx in (1,19): b(x+dx,y+2,4,6,2)
        else:
            back,front=(118,143) if lane=='far' else (143,166)
            barriers.append((x,x+39,back,front,24))
            y=front-30
            b(x,y,40,29,2)
            b(x+2,y+4,36,22,9)
            for dx in (4,12,20,28): b(x+dx,y+8,4,15,10)
            b(x-2,y,44,5,2)
            b(x,y,40,2,11)
            for dx in (4,30):
                e(x+dx,front-1,4,4,2)
                e(x+dx,front-1,2,2,4)
            b(x+12,y+10,16,8,12)
            b(x+15,y+13,10,2,2)
    return p,barriers

def sky(palette):
    colors=[]
    for n in range(6):
        row="000000 111329 231f36 58516a 887e8d 537a98 65c7ee ffdfaa fff8dc 215255 34916c 9edb69 ffcd54 ff772e d9394d f1947a".split()
        row[6:8]=[('65c7ee','b6e7ec'),('70bce6','c7ebe9'),('89b2d8','ffe3b5'),('be91b8','ffc18e'),('b97399','ff9662'),('755798','f48870')][n]
        colors.extend(tuple(bytes.fromhex(c)) for c in row)
    return palette(colors)
