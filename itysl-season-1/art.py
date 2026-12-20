"""Build the original living-room tilemap and runner animation for the SNES."""
from math import cos, pi, sin
from pathlib import Path
from struct import pack


def canvas(width, height):
    return [bytearray(width) for _ in range(height)]


def rect(pixels, x, y, w, h, color):
    for row in pixels[y:y + h]:
        row[x:x + w] = bytes([color]) * w


def tiles_4bpp(tile):
    data = bytearray()
    for first_plane in (0, 2):
        for row in tile:
            for plane in (first_plane, first_plane + 1):
                data.append(sum(((color >> plane) & 1) << (7 - x)
                                for x, color in enumerate(row)))
    return data


def palette(colors):
    return b"".join(pack("<H", (r >> 3) | (g >> 3) << 5 | (b >> 3) << 10)
                    for r, g, b in colors)


def tile_at(pixels, x, y):
    return tuple(bytes(row[x:x + 8]) for row in pixels[y:y + 8])


room = canvas(256, 256)
rect(room, 0, 0, 256, 256, 1)
rect(room, 8, 44, 240, 116, 2)
for x in range(10, 248, 12):
    rect(room, x, 46, 2, 76, 3)
rect(room, 8, 122, 240, 5, 4)
rect(room, 8, 127, 240, 3, 5)
rect(room, 8, 130, 240, 32, 5)
for y in range(137, 163, 8):
    rect(room, 8, y, 240, 1, 4)
    for x in range(24 + (y % 16), 247, 32):
        rect(room, x, y, 1, 7, 4)

# Window, art prints, lamp, and a low couch.
rect(room, 24, 55, 56, 49, 4)
rect(room, 28, 59, 48, 40, 6)
rect(room, 29, 60, 46, 24, 7)
rect(room, 40, 65, 13, 4, 8)
rect(room, 58, 73, 10, 3, 8)
rect(room, 51, 59, 3, 40, 4)
rect(room, 28, 77, 48, 3, 4)
rect(room, 21, 98, 62, 4, 12)
for x, y in ((104, 63), (135, 71)):
    rect(room, x, y, 23, 24, 4)
    rect(room, x + 3, y + 3, 17, 18, 8)
    rect(room, x + 6, y + 7, 11, 10, 11)
    rect(room, x + 8, y + 6, 6, 5, 13)
rect(room, 197, 70, 3, 63, 4)
rect(room, 188, 65, 21, 16, 13)
rect(room, 185, 78, 27, 4, 12)
rect(room, 191, 130, 16, 3, 4)
rect(room, 222, 58, 21, 73, 4)
rect(room, 225, 61, 15, 69, 5)
rect(room, 227, 95, 3, 3, 13)
rect(room, 148, 145, 43, 12, 4)
rect(room, 151, 147, 37, 8, 11)
rect(room, 156, 149, 27, 4, 13)
rect(room, 104, 119, 43, 33, 4)
rect(room, 108, 121, 35, 20, 9)
rect(room, 109, 123, 16, 12, 10)
rect(room, 127, 123, 15, 12, 10)
rect(room, 101, 135, 49, 13, 9)
rect(room, 103, 136, 45, 3, 10)
rect(room, 106, 149, 3, 5, 4)
rect(room, 142, 149, 3, 5, 4)
for y in (39, 167, 215):
    rect(room, 8, y, 240, 1, 12)

# A local-TV legal ad portrait for the abrupt stage-clear cut.
office = canvas(256, 256)
rect(office, 0, 0, 256, 256, 1)
rect(office, 8, 44, 240, 116, 13)
rect(office, 14, 48, 228, 108, 7)
rect(office, 14, 116, 228, 40, 6)
rect(office, 97, 110, 62, 46, 4)
rect(office, 91, 130, 74, 26, 4)
rect(office, 112, 105, 32, 19, 12)
rect(office, 109, 63, 37, 46, 4)
rect(office, 112, 72, 31, 35, 12)
rect(office, 113, 73, 28, 29, 2)
rect(office, 114, 83, 8, 3, 4)
rect(office, 132, 83, 8, 3, 4)
rect(office, 122, 96, 11, 3, 4)
rect(office, 118, 118, 20, 31, 8)
rect(office, 125, 120, 6, 29, 10)
rect(office, 8, 153, 240, 7, 5)
for x in (22, 190):
    rect(office,x,55,42,82,4)
    for y in (60,84,108):
        for k in range(5):
            rect(office,x+3+7*k,y,5,18,(11,9,5,6,11)[k])
            rect(office,x+3+7*k,y+3,5,2,12)
        rect(office,x,y+19,42,3,12)
for y in (39, 167, 215):
    rect(office, 8, y, 240, 1, 12)

def draw_furniture(pixels, x, back, front, width, kind):
    # The top recedes into the lane. Open space below seats and tables
    # lets their feet read against the floor at native SNES resolution.
    def box(left, top, w, h, color):
        rect(pixels, x + left, top, w, h, color)

    dark, wood, oak, cream = 4, 5, 12, 8
    box(2, front - 1, width - 3, 2, dark)
    if kind == "table":
        for leg in (2, width - 5):
            for foot in (back + 2, front):
                box(leg, foot - 17, 3, 17, dark)
                box(leg, foot - 14, 1, 12, oak)
        top = back - 15
        box(0, top, width, front - back + 4, dark)
        box(1, top + 1, width - 2, front - back, oak)
        box(8, top + 1, 8, front - back + 1, 11)
        for y in (top + 9, front - 22):
            box(6, y, 12, 4, cream)
            box(8, y - 1, 8, 6, cream)
            box(9, y + 1, 6, 2, 3)
    elif kind == "chair":
        for leg in (6, width - 9):
            box(leg, front - 11, 3, 11, dark)
            box(leg, front - 8, 1, 7, oak)
        box(5, back - 13, width - 10, 25, dark)
        box(7, back - 11, width - 14, 3, oak)
        for spindle in (10, 17, 24):
            box(spindle, back - 7, 3, 17, oak)
            box(spindle + 3, back - 7, 3, 17, 3)
        box(3, front - 17, width - 6, 9, dark)
        box(5, front - 16, width - 10, 5, 11)
        box(6, front - 16, width - 12, 1, 7)
    elif kind == "sofa":
        for foot in (4, width - 7):
            box(foot, front - 5, 3, 5, dark)
        box(3, back - 7, width - 6, front - back + 4, dark)
        for left in (5, width // 2):
            box(left, back - 5, width // 2 - 6, 12, 10)
            box(left + 1, back - 4, width // 2 - 8, 2, 12)
            box(left, back + 9, width // 2 - 6, 7, 10)
        for arm in (0, width - 6):
            box(arm, back + 3, 6, front - back - 7, dark)
            box(arm + 1, back + 4, 4, front - back - 10, 9)
            box(arm + 1, back + 4, 4, 3, 10)
    else:  # Two-tier tea trolley, with wheels, raised handle and cups.
        for wheel in (4, width - 9):
            box(wheel, front - 5, 5, 5, dark)
            box(wheel + 2, front - 3, 1, 1, cream)
            box(wheel + 1, back, 2, front - back - 5, oak)
        for shelf in (back + 3, front - 9):
            box(1, shelf, width - 2, 5, dark)
            box(2, shelf, width - 4, 2, oak)
        box(width - 5, back - 7, 2, 11, dark)
        box(width - 8, back - 7, 6, 2, oak)
        for cup in (5, 17):
            box(cup + 5, back - 2, 3, 4, cream)
            box(cup, back - 3, 6, 6, cream)
            box(cup + 1, back - 3, 4, 1, wood)


# Two rooms share a scrolling tilemap. The same footprints drive collision.
courses = []
obstacles = []
for wing in range(6):
    course = canvas(512, 256)
    rect(course, 0, 0, 512, 256, 1)
    furniture = []
    for side in range(2):
        base = side * 256
        decor = (0,1,2,3,4,3)[wing]
        rect(course, base, 44, 256, 77, (2, 7, 3, 2, 7)[decor])
        rect(course, base, 116, 256, 5, 4)
        rect(course, base, 121, 256, 54, 5)
        for y in range(128, 175, 8):
            rect(course, base, y, 256, 1, 4)
            for x in range(base + (16 if y % 16 else 32), base + 255, 48):
                rect(course, x, y-7, 1, 7, 4)
        # Cove moulding, inlaid floorboards and a dado running behind the fixtures.
        for y,h,c in ((44,3,4),(47,1,13),(48,2,5),(50,1,12),(113,2,5),(115,1,12),(121,2,4)):
            rect(course,base,y,256,h,c)
        for y in range(129,173,8):
            for x in range(base,base+256,32):
                rect(course,x+4,y,7,1,12)
                rect(course,x+12,y,2,1,12)
        for x in (base+32, base+144):
            if decor == 0:  # Kitchen cabinets, brass pulls, stone worktop
                rect(course,x,60,72,37,4)
                for dx in (2,26,50):
                    rect(course,x+dx,62,20,32,8)
                    rect(course,x+dx+2,65,16,25,3)
                    rect(course,x+dx+3,67,14,23,2)
                    rect(course,x+dx+14,83,3,4,5)
                    rect(course,x+dx+14,83,3,2,13)
                for dx,c in ((8,6),(40,10)):
                    rect(course,x+dx+8,99,5,5,c)
                    rect(course,x+dx+9,100,3,3,2)
                    rect(course,x+dx,98,10,7,c)
                    rect(course,x+dx+1,98,8,1,4)
                    rect(course,x+dx+1,99,1,4,8)
                rect(course,x,105,80,5,8)
            elif decor == 1:  # Tall sash windows
                rect(course,x,56,64,52,4)
                rect(course,x+3,59,58,45,7)
                for k in range(58):
                    skyline = 94-abs(k%16-8)
                    rect(course,x+3+k,skyline,1,104-skyline,11)
                    rect(course,x+3+k,98,1,6,6)
                for dx in (8,40):
                    rect(course,x+dx,70,16,3,8)
                    rect(course,x+dx+4,67,8,4,8)
                rect(course,x+30,59,4,45,8)
                rect(course,x+3,82,58,3,8)
                rect(course,x-3,105,70,4,12)
            elif decor == 2:  # Shelves of mismatched art books
                rect(course,x,56,72,56,4)
                for y in (60,84):
                    for k in range(8):
                        rect(course,x+4+8*k,y+k%3,6,19-k%3,(6,9,11,5)[k%4])
                        rect(course,x+4+8*k,y+5,6,2,13)
                    rect(course,x,y+20,72,3,12)
            elif decor == 3:  # Bathroom mirror and wall sconces
                rect(course,x,60,56,40,12)
                rect(course,x+3,63,50,34,6)
                rect(course,x+10,67,6,22,7)
                for k in range(24):
                    rect(course,x+36-k,65+k,4,1,7)
                    rect(course,x+43-k,65+k,1,1,8)
                rect(course,x+64,72,8,10,8)
                rect(course,x+65,73,6,6,14)
                rect(course,x+61,81,14,2,12)
                rect(course,x+66,82,4,9,4)
            else:
                rect(course,x,64,48,36,4)
                rect(course,x+3,67,42,30,8)
                rect(course,x+10,74,28,16,11)
                rect(course,x+20,70,8,20,12)
        rect(course,base+237,52,19,68,4)
        rect(course,base+240,55,14,65,3)
        rect(course,base+242,88,3,3,13)
    if wing in (3,4):
        # Two service corridors. Repeat fixtures on tile boundaries to fit the course bank.
        for x in range(0,512,64):
            rect(course,x,44,64,72,7 if wing==3 else 4)
            if wing==3:
                rect(course,x,53,64,3,8)
                for dx,color in ((5,10),(25,13),(43,11)):
                    rect(course,x+dx,53,14,14,color)
                    rect(course,x+dx+1,53,2,3,8)
                rect(course,x+5,70,53,46,4)
                rect(course,x+7,72,49,42,8)
                rect(course,x+8,73,46,6,6)
                rect(course,x+12,75,14,2,13)
                rect(course,x+48,74,4,4,14)
                for r,c in ((15,4),(13,6),(10,1)):
                    for dy in range(-r,r+1):
                        half=int((r*r-dy*dy)**0.5)
                        rect(course,x+32-half,96+dy,2*half+1,1,c)
                rect(course,x+25,95,11,5,7)
                rect(course,x+32,99,8,3,10)
                rect(course,x+29,88,6,2,14)
            else:
                for y in range(48,116,12):
                    rect(course,x,y,64,1,1)
                    rect(course,x+(y%24),y,1,12,1)
                rect(course,x,63,64,11,6)
                rect(course,x,64,64,3,7)
                rect(course,x+18,58,12,58,6)
                rect(course,x+20,60,3,56,7)
                rect(course,x+14,63,20,10,8)
                rect(course,x+17,78,14,14,10)
                rect(course,x+19,80,10,10,4)
                rect(course,x+23,78,2,14,12)
                rect(course,x+17,84,14,2,12)
                rect(course,x+47,73,3,9,7)
                rect(course,x+45,79,7,3,8)
                rect(course,x+37,113,22,3,6)
    if wing == 5:
        # An open tiled bathroom with a porcelain tank, bowl and pedestal.
        rect(course, 446, 45, 66, 76, 4)
        rect(course, 450, 49, 62, 69, 7)
        for y in range(49, 118, 12):
            rect(course, 450, y, 62, 1, 6)
            for x in range(454 + (y % 8), 511, 16):
                rect(course, x, y, 1, 12, 6)
        rect(course, 482, 75, 17, 21, 8)
        rect(course, 480, 73, 20, 4, 14)
        rect(course, 485, 80, 5, 2, 4)
        rect(course, 468, 94, 30, 4, 14)
        rect(course, 471, 98, 26, 5, 8)
        rect(course, 476, 103, 17, 4, 8)
        rect(course, 482, 107, 9, 7, 8)
        rect(course, 478, 114, 17, 3, 14)
        for y in range(121, 174, 5):
            rect(course, 494, y, 5, 5, 8 if y % 2 else 4)
            rect(course, 499, y, 5, 5, 4 if y % 2 else 8)
    for k in range(4):
        x = 84 + k*102 + ((wing*13 + k*7)%34)
        middle = k == (wing % 4)
        back, front = (118,166) if middle else ((118,143) if (wing+k)%2 else (143,166))
        h = 17 if middle else 20
        w = 25 if middle else 38
        furniture.append((x,x+w-1,back,front,h))
        kind = "table" if middle else ("chair", "sofa", "cart")[(wing + k) % 3]
        draw_furniture(course, x, back, front, w, kind)
    courses.append(course)
    obstacles.append(furniture)

bedroom = canvas(256, 256)
rect(bedroom, 0, 0, 256, 256, 1)
rect(bedroom, 8, 44, 240, 116, 2)
rect(bedroom, 8, 125, 240, 35, 5)
rect(bedroom, 33, 57, 44, 58, 4)
for x in range(37, 72, 6):
    rect(bedroom, x, 63, 4, 18, 9 + (x % 4))
    rect(bedroom, x, 87, 4, 21, 9 + ((x + 1) % 4))
rect(bedroom, 95, 109, 115, 45, 4)
rect(bedroom, 99, 113, 106, 32, 6)
rect(bedroom, 102, 115, 35, 23, 8)
rect(bedroom, 137, 120, 65, 22, 7)
rect(bedroom, 138, 121, 62, 3, 11)
rect(bedroom, 122, 115, 20, 6, 4)
rect(bedroom, 125, 112, 14, 6, 8)
rect(bedroom, 131, 112, 2, 6, 12)
for x in (94,207):
    rect(bedroom,x,88,3,65,4)
    rect(bedroom,x-1,86,5,4,12)
for x in range(145,198,8):
    for y in (127,135):
        rect(bedroom,x,y,3,2,8)
        rect(bedroom,x+1,y-1,1,4,12)
for y in (39, 167, 215):
    rect(bedroom, 8, y, 240, 1, 12)

# Oversized hand-lettered face with offset television-print shadows.
menu = canvas(256, 256)
rect(menu, 0, 0, 256, 256, 1)
glyphs = dict(zip("ITHNKYOUSLD EAV".replace(" ", ""), (
    "111/010/010/010/111","11111/00100/00100/00100/00100","1001/1001/1111/1001/1001",
    "1001/1101/1011/1001/1001","1001/1010/1100/1010/1001","10001/01010/00100/00100/00100",
    "0110/1001/1001/1001/0110","1001/1001/1001/1001/0110","0111/1000/0110/0001/1110",
    "1000/1000/1000/1000/1111","1110/1001/1001/1001/1110","1111/1000/1110/1000/1111",
    "0110/1001/1111/1001/1001","10001/10001/01010/01010/00100")))
for label, top in (("I THINK YOU",64),("SHOULD LEAVE",92)):
    width = sum((len(glyphs[c].split("/")[0])+1 if c!=" " else 2)*4 for c in label)-4
    for dx,dy,color in ((2,2,4),(-1,0,3),(0,0,2)):
        x=(256-width)//2+dx
        for c in label:
            if c==" ":
                x+=8
                continue
            rows=glyphs[c].split("/")
            for j,row in enumerate(rows):
                for i,v in enumerate(row):
                    if v=="1":
                        rect(menu,x+i*4,top+j*4+dy,4,4,color)
            x+=(len(rows[0])+1)*4
rect(menu,72,130,112,2,3)
rect(menu,80,134,96,1,4)

def ellipse(pixels, cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                pixels[y][x] = color


def polygon(pixels, points, color):
    """Fill a small pixel-art polygon by pairing scanline intersections."""
    edges = list(zip(points, points[1:] + points[:1]))
    for y in range(min(y for _, y in points), max(y for _, y in points)):
        scan_y = y + 0.5
        crossings = sorted(
            x1 + (scan_y - y1) * (x2 - x1) / (y2 - y1)
            for (x1, y1), (x2, y2) in edges
            if min(y1, y2) <= scan_y < max(y1, y2)
        )
        for left, right in zip(crossings[::2], crossings[1::2]):
            start, stop = int(left + 0.5), int(right + 0.5)
            rect(pixels, start, y, stop - start, 1, color)


def pull_sheet():
    # Four frames, each built from a hip, knee and elbow rig. Both hands
    # remain fixed on the handle while the shoes slide across the boards.
    sheet = canvas(128,128)
    for n in range(4):
        p = canvas(64,64)
        hip = (35,30,25,18)[n]
        waist = (35,36,38,42)[n]
        sx,sy = ((40,17),(32,18),(23,22),(15,27))[n]
        def limb(a,b,r,color):
            x,y=a
            dx,dy=b[0]-x,b[1]-y
            count=max(abs(dx),abs(dy),1)
            for i in range(count+1):
                ellipse(p,x+dx*i//count,y+dy*i//count,r,r,color)
        ellipse(p,32,61,27,2,4)
        for foot,knee,ink in [(48,(hip+13,waist+10),10),(17,(hip-2,waist+9),6)]:
            limb((hip,waist),knee,5,1)
            limb(knee,(foot,57),4,1)
            limb((hip,waist),knee,4,ink)
            limb(knee,(foot,57),3,ink)
            limb((knee[0]-2,knee[1]),(foot-2,57),1,10)
            ellipse(p,foot+2,59,7,3,1)
            rect(p,foot,58,6,1,3)
        limb((sx,sy),(hip,waist),8,4)
        limb((sx,sy),(hip,waist),7,2)
        for y in range(sy,waist,4):
            x=sx+(hip-sx)*(y-sy)//(waist-sy)
            rect(p,x-6,y,13,1,12)
        for k in (-5,-1,3):
            for y in range(sy,waist):
                x=sx+(hip-sx)*(y-sy)//(waist-sy)
                p[y][x+k]=12
                p[y][x+5]=8
        rect(p,hip-7,waist,15,3,4)
        rect(p,hip+3,waist,4,2,13)
        cx,cy=sx+1,sy-9
        ellipse(p,cx,cy,7,8,4)
        ellipse(p,cx+2,cy+1,5,6,12)
        ellipse(p,cx+3,cy+1,4,5,8)
        rect(p,cx+6,cy+1,3,2,2)
        rect(p,cx+4,cy-1,3,1,1)
        rect(p,cx+4,cy+4,3,1,4)
        if n>1:rect(p,cx+4,cy+4,3,1,14)
        ellipse(p,cx-2,cy-4,6,4,4)
        ellipse(p,cx+2,cy-5,5,2,5)
        ellipse(p,cx-1,cy+1,2,2,2)
        rect(p,sx-6,sy-3,11,3,14)
        elbow=((44,26),(41,28),(39,26),(36,23))[n]
        for ink,r in [(4,5),(12,4),(8,3)]:
            limb((sx,sy+2),elbow,r,ink)
            limb(elbow,(56,19),r-1,ink)
        for x in range(elbow[0]+3,55,4):
            y=elbow[1]+(19-elbow[1])*(x-elbow[0])//(56-elbow[0])
            rect(p,x,y-2,1,5,2)
        rect(p,54,16,4,7,14)
        ellipse(p,60,18,3,4,9)
        ellipse(p,60,17,3,3,2)
        for y in (15,17,19):rect(p,60,y,3,1,8)
        for y,row in enumerate(p):
            x=(n%2)*64
            sheet[y+64*(n//2)][x:x+64]=row
    return b"".join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))


def street(p,x,y,w,h,door=False):
    # Reflective glass, sunlit awning, distant bricks, pavement and foliage.
    pale=15 if door else 8
    rect(p,x,y,w,h,7)
    for i in range(x+1,x+w-7,9):
        rect(p,i,y+9,7,h-17,6)
        for j in range(y+13,y+h-10,7):
            rect(p,i+2,j,3,4,7)
    rect(p,x,y+h-10,w,8,pale)
    rect(p,x,y+h-4,w,4,11)
    for i in range(x+7,x+w-4,16):
        rect(p,i,y+8,2,h-11,5)
        ellipse(p,i,y+9,7,9,10 if door else 11)
        ellipse(p,i-2,y+7,5,6,6 if door else 7)
    for i in range(0,w,6):
        rect(p,x+i,y,min(6,w-i),5,12 if i%12 else 14)
    for start in (5,9,22):
        for j in range(h-3):
            i=start+(h-j)//3
            if i<w:p[y+j][x+i]=pale


def portrait(pixels, left, top, interviewer, expression):
    rect(pixels, left, top, 58, 62, 4)
    rect(pixels, left + 2, top + 2, 54, 58, 12)
    rect(pixels, left + 4, top + 4, 50, 54, 6 if interviewer else 9)
    for d in (0,1):
        rect(pixels,left+2,top+2+d,54,1,13 if d else 14)
        rect(pixels,left+3,top+58+d,52,1,5)
    for x in (left+3,left+52):
        for y in (top+3,top+56):
            rect(pixels,x,y,3,3,4)
            rect(pixels,x,y,2,2,13)
    cx = left + (28 if interviewer else 31)
    cy = top + 27
    rect(pixels, cx - 8, cy + 12, 16, 13, 9)
    for y in range(cy + 21, top + 58):
        shoulder = min(24, 13 + (y - cy - 21) * 2)
        rect(pixels, cx - shoulder, y, shoulder * 2, 1, 1 if interviewer else 3)
    rect(pixels, cx - 4, cy + 23, 8, 8, 14)
    rect(pixels, cx - 1, cy + 25, 3, 6, 11 if interviewer else 10)
    ellipse(pixels, cx - 14, cy + 1, 4, 6, 9)
    ellipse(pixels, cx + 14, cy + 1, 4, 6, 9)
    # Four skin tones with a stippled transition, like a digitized portrait.
    for dy in range(-21, 21):
        for dx in range(-16, 17):
            jaw = 16 - max(0, dy - 7) * 0.32
            radius = (dx / jaw) ** 2 + (dy / 21) ** 2
            if radius <= 1:
                noise = ((dx * 17 + dy * 31 + dx * dy) & 7) * 0.033
                light = 1.0 - radius * 0.81 - dx / 47 + noise
                tone = 9 if light < 0.38 else 12 if light < 0.63 else 2 if light < 0.92 else 8
                pixels[cy + dy][cx + dx] = tone
    for dy in range(-21, -8):
        for dx in range(-18 if interviewer else -16, 17):
            if (dx / (18 if interviewer else 16)) ** 2 + ((dy + 6) / 16) ** 2 > 1:
                continue
            hairline = -12 + (dx if interviewer else -dx) // (3 if interviewer else 5)
            if dy < hairline or abs(dx) >= 14:
                pixels[cy + dy][cx + dx] = 4 if (dx * 3 + dy * 5) % 9 else 5
    if interviewer:
        # Slick side part and long sideburns with a graying edge.
        for dy in range(-10, 9):
            left_edge = cx - 17 + max(0, dy + 3) // 5
            rect(pixels, left_edge, cy + dy, 4 if dy < 4 else 3, 1, 4)
            if dy % 3 == 0:
                rect(pixels, left_edge + 2, cy + dy, 2, 1, 5)
        rect(pixels, cx - 12, cy - 6, 9, 2, 4)
        rect(pixels, cx + 3, cy - 7 - (expression >= 2), 9, 2, 4)
    else:
        rect(pixels, cx - 12, cy - 6 - (expression >= 1), 9, 2, 4)
        rect(pixels, cx + 2, cy - 8, 9, 2, 4)

    # Layered locks and temples, a highlight at the part, brow creases.
    for x in range(-13,14):
        y=cy-18+x*x//44
        rect(pixels,cx+x,y,1,3,4)
        rect(pixels,cx+x,y-1+(x%3),1,1,5)
        if -9<x<8 and x%7:
            rect(pixels,cx+x,cy-10+x*x//40,1,1,2)
    for eye in (-7, 7):
        eye_y = cy - 2 - (0 if interviewer or eye < 0 else 2)
        opening = 2 if interviewer or expression < 2 else 1
        ellipse(pixels, cx + eye, eye_y, 4, opening, 4)
        rect(pixels, cx + eye - 2, eye_y, 5, 1, 14)
        iris=cx+eye+(0 if interviewer else -2)
        rect(pixels,iris,eye_y-1,2,3,6)
        rect(pixels,iris,eye_y,1,1,1)
        rect(pixels,iris+1,eye_y-1,1,1,15)
        rect(pixels,cx+eye-2,eye_y+3,5,1,12)
        if expression and not interviewer:
            for k in range(4):
                rect(pixels,cx+eye+(4+k if eye>0 else -4-k),eye_y-k//2,1,1,9)
            rect(pixels,cx+eye-3,eye_y-3,6,1,5)
    rect(pixels, cx - 2, cy - 2, 2, 8, 8)
    ellipse(pixels, cx - 1, cy + 6, 4, 2, 9)
    rect(pixels, cx - 3, cy + 5, 4, 1, 2)

    if interviewer:
        # The same downturned mouth and textured goatee in every frame.
        ellipse(pixels, cx, cy + 14, 10, 9, 4)
        for dy in range(8, 23):
            for dx in range(-9, 10):
                if (dx / 10) ** 2 + ((dy - 14) / 9) ** 2 <= 1:
                    if (dx * 5 + dy * 3) % 7 < 3:
                        pixels[cy + dy][cx + dx] = 5
        ellipse(pixels, cx, cy + 13, 6, 2, 9)
        rect(pixels, cx - 4, cy + 12, 8, 1, 4)
        rect(pixels, cx - 5, cy + 13, 1, 2, 4)
        rect(pixels, cx + 4, cy + 13, 1, 2, 4)
    elif expression:
        # A sideways grin tightens, then the spit catches the light.
        for dx in range(-8, 9):
            mouth_y = cy + 12 - dx // 4
            spread = 2 if expression == 1 else 3
            rect(pixels, cx + dx, mouth_y, 1, spread, 4)
            if -6 <= dx <= 6:
                rect(pixels, cx + dx, mouth_y, 1, 1, 14)
        for side in (-1,1):
            for j in range(6):
                rect(pixels,cx+side*(7+j//2),cy+5+j,1,1,9)
        for i in (-4,0,4):
            rect(pixels,cx+i,cy+12-i//4,1,1,11)
        if expression >= 2:
            rect(pixels, cx - 5, cy + 15, 2, 4, 15)
            ellipse(pixels, cx - 4, cy + 20, 2, 2, 15)
            rect(pixels, cx - 5, cy + 19, 1, 2, 14)
            rect(pixels, cx + 7, cy - 12, 2, 2, 15)
    else:
        ellipse(pixels, cx - 1, cy + 12, 5, 2, 9)
        rect(pixels, cx - 4, cy + 11, 8, 1, 4)


def door_scene(expression):
    pixels = canvas(256, 256)
    rect(pixels, 0, 0, 256, 256, 1)
    rect(pixels, 8, 43, 240, 118, 3)
    rect(pixels, 8, 119, 240, 42, 5)
    rect(pixels, 8, 119, 240, 3, 4)
    # Storefront glass, with the same sidewalk visible through the door.
    rect(pixels, 16, 48, 160, 72, 4)
    for x in (24, 56, 88, 120, 152):
        street(pixels,x,56,24,56,True)
    for y in range(124,161,8):
        rect(pixels,8,y,168,1,4)
        for x in range(12+y%16,173,32):
            rect(pixels,x,y+1,1,7,9)
    for x in (36,71,168):
        rect(pixels,x,43,2,14,4)
        polygon(pixels,[(x-3,55),(x+4,55),(x+9,63),(x-8,63)],4)
        rect(pixels,x-7,62,15,2,13)
        ellipse(pixels,x,65,4,2,14)
    rect(pixels, 16, 112, 160, 3, 12)

    # A bistro table and cup stay in the foreground, clear of the door.
    rect(pixels, 24, 131, 48, 5, 4)
    rect(pixels, 26, 130, 44, 3, 12)
    rect(pixels, 46, 136, 4, 21, 4)
    rect(pixels, 35, 156, 26, 3, 4)
    rect(pixels, 42, 123, 10, 6, 14)
    rect(pixels, 52, 124, 3, 4, 14)
    rect(pixels, 51, 125, 2, 2, 5)

    rect(pixels, 94, 48, 68, 112, 4)
    rect(pixels, 99, 55, 58, 103, 6 if expression == 3 else 1)
    width = (54, 54, 50, 31)[expression]
    rect(pixels, 100, 57, width, 101, 9)
    rect(pixels, 102, 60, width - 4, 95, 12)
    rect(pixels, 107, 65, width - 14, 74, 4)
    rect(pixels, 109, 67, width - 18, 69, 7)
    rect(pixels, 109, 67, width - 18, 16, 10)
    rect(pixels, 112, 67, 8, 32, 6)
    rect(pixels, 109, 117, width - 18, 8, 15)
    rect(pixels, 109, 125, width - 18, 10, 11)
    rect(pixels, 106, 103, width - 12, 3, 9)
    # Frosted coffee-cup decal and a metal push plate.
    rect(pixels, 113, 93, 8, 5, 14)
    rect(pixels, 121, 94, 2, 3, 14)
    rect(pixels, 112, 99, 11, 1, 14)
    for y in (68,134):
        rect(pixels,151,y,6,8,13)
        rect(pixels,154,y,1,8,5)
    if expression==2:
        for i in range(19):
            rect(pixels,99-i//2+i%3,106-i,2,2,1)
    rect(pixels,101,103,7,21,4)
    rect(pixels,102,104,5,19,11)
    rect(pixels,103,106,1,14,14)
    rect(pixels,94+width,103,6,16,11)
    ellipse(pixels,104,112,4,4,13)
    rect(pixels, 8, 162, 240, 2, 12)
    portrait(pixels, 182, 40, False, expression)
    portrait(pixels, 182, 105, True, expression)
    return pixels


def interview_scene(reaction):
    """Cut in to the booth. The candidate reacts while the boss barely moves."""
    p=canvas(256,256)
    rect(p,0,0,256,256,1)
    rect(p,8,46,240,96,4)
    for x in (12,94,176):
        street(p,x,49,68,64,True)
        rect(p,x,111,68,2,12)
    for x in (8,88,164,244):
        rect(p,x,48,4,76,5)
    rect(p,10,113,236,27,9)
    for x in range(12,244,8):
        rect(p,x,117,2,23,5)
    for boss,cx in ((False,53),(True,201)):
        head=canvas(64,64)
        portrait(head,0,0,boss,int(not boss and reaction==1))
        if not boss and reaction==2:
            ellipse(head,30,39,5,4,4)
            rect(head,28,40,4,2,9)
            rect(head,42,16,2,4,15)
            ellipse(head,43,21,1,2,14)
            for x in (20,34):
                rect(head,x,19,8,1,9)
                rect(head,x,18,8,1,4)
        if boss:
            for x in (21,35):
                rect(head,x-2,25,5,1,14)
                rect(head,x,24,2,3,6)
                rect(head,x,25,1,1,1)
                rect(head,x+1,24,1,1,15)
            if reaction==2:rect(head,32,18,8,1,5)
        # Double-size face crop with staggered edges at the temples.
        for y in range(5,50):
            for x in range(10,49):
                c=head[y][x]
                if c==(6 if boss else 9) and (x<13 or x>44 or y<12 or y>42):continue
                if (x-(28 if boss else 31))**2 + ((y-27)*.75)**2>18**2 and y<47:continue
                if y<12 and c not in (4,5):continue
                if y>=43 and abs(x-(28 if boss else 31))>10:continue
                dx=x-(28 if boss else 31)
                rect(p,cx+2*(dx if boss else -dx),38+y*2,2,2,c)
        polygon(p,[(cx-42,141),(cx-38,132),(cx-17,122),(cx-10,127),
                   (cx+12,127),(cx+18,122),(cx+37,132),(cx+41,141)],1 if boss else 12)
        if not boss:
            for x in range(cx-28,cx+30,7):rect(p,x,132,1,9,5)
            rect(p,cx-28,136,56,1,5)
        polygon(p,[(cx-16,122),(cx,129),(cx+17,122),(cx+8,141),(cx-8,141)],14)
        polygon(p,[(cx-5,129),(cx+5,129),(cx+2,134),(cx+5,141),
                   (cx-5,141),(cx-2,134)],10 if boss else 9)
    # Pendant, saucer, coffee, and the interviewer's running verdict.
    rect(p,126,47,3,11,1)
    polygon(p,[(110,67),(120,55),(136,55),(146,67)],4)
    rect(p,111,66,34,2,13)
    ellipse(p,128,69,9,2,14)
    polygon(p,[(86,141),(97,126),(159,126),(170,141)],5)
    rect(p,94,130,68,2,12)
    ellipse(p,126,134,21,4,14)
    rect(p,136,115,10,10,15)
    rect(p,136,117,7,6,5)
    ellipse(p,126,129,11,4,7)
    rect(p,114,113,24,16,15)
    rect(p,116,115,4,15,14)
    rect(p,134,114,4,15,7)
    ellipse(p,126,113,12,4,14)
    ellipse(p,126,113,10,3,4)
    if reaction:
        ellipse(p,128,91,16,15,4)
        ellipse(p,128,90,15,14,6 if reaction==1 else 9)
        if reaction==1:
            polygon(p,[(117,90),(121,87),(126,92),(136,81),(140,84),(126,100)],14)
        else:
            for i in range(15):
                rect(p,119+i,83+i,5,2,14)
                rect(p,133-i,83+i,5,2,14)
    else:
        for x in (121,128,135):
            for j in range(19):
                rect(p,x+int(2*sin((x+j)*.44)),90+j,2,1,14)
    return p


def cafe_scene(seated=False):
    p = canvas(256, 256)
    rect(p, 0, 0, 256, 256, 1)
    rect(p, 8, 52, 240, 88, 3)
    rect(p, 8, 120, 240, 24, 5)
    if not seated:
        # Staggered floorboards and two mats mark the walk from the till to the exit.
        rect(p, 8, 116, 240, 4, 4)
        rect(p, 8, 120, 240, 54, 5)
        for y in range(127, 174, 8):
            rect(p, 8, y, 240, 1, 4)
            for x in range(18 + (y // 8 % 2) * 22, 246, 48):
                rect(p, x, y - 7, 1, 7, 4)
        for x, y, w in ((16, 135, 56), (207, 120, 36)):
            rect(p, x, y, w, 11, 4)
            rect(p, x + 2, y + 2, w - 4, 7, 11)
            for stripe in range(x+5, x+w-4, 5):
                rect(p, stripe, y+3, 1, 5, 6)
    for x in (78, 120, 162):
        rect(p, x, 59, 40, 49, 4)
        street(p,x+3,62,34,42)
        rect(p, x+5, 65, 5, 34, 6)
        rect(p, x+3, 91, 34, 2, 8)
        rect(p,x,107,40,2,12)
        rect(p,x+18,62,2,42,4)
    for x in (90,142,189,37):
        rect(p,x,52,2,17,1)
        polygon(p,[(x-4,65),(x+5,65),(x+11,74),(x-10,74)],9)
        rect(p,x-9,72,19,2,13)
        ellipse(p,x,75,5,2,8)
    # Espresso machine, brass pressure dial and a stack of saucers.
    rect(p, 12, 87, 46, 26, 4)
    rect(p, 15, 89, 39, 8, 6)
    ellipse(p, 24, 93, 3, 3, 8)
    rect(p, 37, 97, 4, 6, 12)
    rect(p, 34, 105, 9, 5, 14)
    rect(p, 9, 112, 67, 5, 12)
    rect(p, 11, 117, 63, 16, 9)
    for y in (107, 109):
        rect(p, 59, y, 12, 1, 8)
    for x in range(14,72,12):
        rect(p,x,118,10,13,5)
        rect(p,x,118,10,1,12)
    for x in (17,29,41):
        rect(p,x,80,8,6,8)
        rect(p,x+1,80,6,1,4)
        rect(p,x+1,85,7,1,3)
    # The barista leans over the register.
    ellipse(p, 63, 94, 5, 7, 12)
    rect(p, 58, 86, 10, 4, 4)
    rect(p, 65, 92, 2, 1, 1)
    polygon(p, [(57,100),(65,100),(72,110),(68,113),(53,112)], 11)
    rect(p, 58, 104, 6, 8, 8)
    rect(p, 45, 105, 9, 8, 4)
    rect(p, 46, 106, 6, 3, 7)
    # Interviewer in his jacket, with a tie, a notebook and a seat opposite.
    booth = canvas(256, 144)
    rect(booth, 155, 108, 20, 23, 4)
    ellipse(booth, 165, 96, 7, 9, 12)
    rect(booth, 157, 88, 12, 4, 4)
    rect(booth, 158, 96, 2, 2, 1)
    rect(booth, 157, 99, 3, 2, 12)
    rect(booth, 166, 91, 4, 4, 4)
    rect(booth, 159, 101, 8, 4, 5)
    polygon(booth, [(157,105),(166,104),(174,109),(175,125),(151,125)], 1)
    polygon(booth, [(159,106),(166,105),(163,115)], 8)
    rect(booth, 124, 120, 46, 4, 12)
    rect(booth, 145, 124, 4, 15, 4)
    rect(booth, 139, 117, 11, 3, 8)
    for x in (112, 171):
        rect(booth, x, 126, 15, 4, 4)
        rect(booth, x+2, 130, 2, 9, 4)
        rect(booth, x+11, 130, 2, 9, 4)
    booth_offset = 0 if seated else 15
    for y in range(88, 140):
        for x in range(110, 187):
            if booth[y][x]:
                p[y + booth_offset][x] = booth[y][x]
    if not seated:
        rect(p, 110, 131, 3, 15, 4)
    sill = 136 if seated else 120
    rect(p, 212, 56, 33, sill-56, 4)
    rect(p, 215, 59, 27, sill-62, 12)
    rect(p, 218, 63, 21, sill-87, 7)
    rect(p, 220, sill-38, 4, 13, 4)
    if seated:
        # Candidate in the chair, cup on the table and shoes below his knees.
        ellipse(p, 119, 103, 6, 8, 12)
        rect(p, 113, 95, 11, 4, 4)
        rect(p, 122, 102, 2, 1, 1)
        polygon(p, [(114,110),(122,109),(125,122),(115,125)], 7)
        rect(p, 122, 114, 8, 3, 12)
        rect(p, 115, 123, 15, 5, 6)
        rect(p, 126, 126, 4, 10, 6)
        rect(p, 126, 136, 7, 2, 1)
        rect(p, 130, 114, 6, 6, 8)
        rect(p, 136, 115, 2, 3, 8)
    return p


def espresso_scene(step):
    p = canvas(256, 256)
    rect(p,0,0,256,256,1)
    for x in range(8,248,16):
        rect(p,x,46,15,94,9)
        rect(p,x+1,47,12,93,5)
    rect(p,8,136,240,12,4)
    rect(p,8,137,240,2,12)
    # Chrome rails, dark red enamel, a brass pressure dial and a steam wand.
    rect(p,37,49,182,88,1)
    rect(p,40,51,176,84,10)
    rect(p,44,55,168,76,4)
    rect(p,41,51,174,3,15)
    for x in (46,190):
        rect(p,x,76,20,54,6)
        rect(p,x+2,76,5,54,7)
        rect(p,x+3,76,2,54,15)
    rect(p,40,56,176,25,9)
    rect(p,40,56,176,3,12)
    rect(p,40,80,176,3,7)
    rect(p,40,80,176,1,14)
    for x in (56,68,80,176,188,200):
        ellipse(p,x,68,4,4,1)
        ellipse(p,x,68,3,3,13 if x in (56+12*min(step,2),200-12*min(step,2)) else 5)
        rect(p,x-1,66,2,1,14)
    ellipse(p,128,66,15,15,1)
    ellipse(p,128,66,13,13,13)
    ellipse(p,128,66,11,11,14)
    for x,y in ((120,66),(122,60),(128,57),(134,60),(136,66)):
        rect(p,x,y,1,2,4)
    polygon(p,[(126,68),(121+4*step,59),(130,68)],9)
    ellipse(p,128,68,2,2,1)
    rect(p,110,83,36,5,7)
    rect(p,113,88,30,3,11)
    rect(p,124,91,8,5,10)
    rect(p,126,91,2,5,14)
    rect(p,144,84,29,5,1)
    rect(p,149,84,24,1,11)
    rect(p,76,83,4,20,11)
    for i in range(14):rect(p,76+i,101+i,5,2,7)
    rect(p,88,112,8,4,10)
    rect(p,59,130,138,4,7)
    for x in range(63,196,6):rect(p,x,131,4,2,1)
    # Clear measuring glass, with a different silhouette for each layer.
    ellipse(p,128,128,30,3,10)
    ellipse(p,128,127,28,2,14)
    rect(p,147,104,11,15,14)
    rect(p,148,107,7,9,4)
    rect(p,107,101,42,24,7)
    rect(p,109,103,38,19,6)
    if step:
        rect(p,109,113,38,9,9)
        rect(p,109,112,38,3,12)
    if step>=2:
        rect(p,109,105,38,8,11)
        rect(p,109,104,38,4,14)
    if step==3:
        for x,y in ((114,103),(121,101),(128,99),(136,101),(143,103)):
            ellipse(p,x,y,6,4,14)
        # The barista has somehow drawn a tiny panel door complete with a knob.
        rect(p,120,90,16,15,14)
        rect(p,122,91,12,14,9)
        rect(p,124,93,8,11,13)
        rect(p,125,94,6,4,12)
        rect(p,130,100,2,2,1)
    rect(p,111,103,2,18,15)
    if step!=3: rect(p,106,100,44,2,14)
    rect(p,110,124,36,2,15)
    rect(p,37,154,182,15,10)
    rect(p,39,156,178,11,1)
    for x in range(40,217,8):rect(p,x,159,1,5 if x%16 else 7,11)
    if step<3:
        center,radius=((88,18),(160,15),(120,13))[step]
        rect(p,center-radius,157,2*radius+1,9,13)
        rect(p,center-radius,157,2*radius+1,2,14)
    return p


def level_slate():
    p = canvas(256, 256)
    rect(p, 0, 0, 256, 256, 1)
    for y in (39, 164):
        rect(p, 8, y, 240, 2, 12)
    for i, color in enumerate((6, 7, 8, 13, 12, 10)):
        rect(p, 8 + i*40, 40, 40, 3, color)
    return p


# Centers of the three wrapped gifts, in floor order.
gift_centers = ((32, 228, 25), (221, 24, 226), (40, 224, 27), (41, 230, 25), (220, 29, 226))
mud_ladders = ((196, 56), (62, 185), (172, 64), (186, 74), (76, 181))


def mud_scene(room):
    pixels = canvas(256, 256)
    rect(pixels, 0, 0, 256, 256, 1)
    rect(pixels, 8, 40, 240, 121, (3, 5, 3, 6, 6)[room])
    for x in range(16, 246, 24):
        rect(pixels, x, 42, 1, 115, 2)
    if room == 4:
        # A tiled washroom with a tiny scrap dangling from the last roll.
        for y in (44, 84, 124):
            for x in range(8, 248, 16):
                rect(pixels, x, y, 15, 23, 7)
                rect(pixels, x + 1, y, 13, 1, 3)
                rect(pixels, x, y + 11, 15, 1, 6)
            rect(pixels, 111, y+5, 34, 4, 4)
            rect(pixels, 118, y+1, 20, 11, 8)
            rect(pixels, 120, y+2, 15, 8, 14)
            ellipse(pixels, 136, y+6, 3, 5, 2)
            ellipse(pixels, 136, y+6, 1, 2, 4)
            rect(pixels, 119, y+11, 12, 7, 14)
            rect(pixels, 119, y+18, 12, 1, 8)
    else:
        for y in (46, 86, 126):
            for x in (79, 143):
                rect(pixels, x, y, 26, 17, 4)
                rect(pixels, x+1, y+1, 24, 15, 12)
                rect(pixels, x+3, y+3, 20, 11, 7)
                ellipse(pixels, x+8, y+6, 2, 2, 8)
                polygon(pixels, [(x+3,y+14),(x+14,y+6),(x+23,y+14)], 6)
        # Double-hung bay window with a sunset behind a miniature skyline.
        for y in (44,84,124):
            rect(pixels,107,y,34,24,4)
            rect(pixels,109,y+1,30,21,8)
            rect(pixels,110,y+2,28,18,6)
            rect(pixels,110,y+8,28,12,12)
            ellipse(pixels,131,y+9,4,4,13)
            for j,h in enumerate((6,8,4,3,6,5,3)):
                rect(pixels,110+j*4,y+20-h,4,h,4)
                rect(pixels,111+j*4,y+21-h,1,1,13)
            rect(pixels,123,y+1,2,20,8)
            rect(pixels,109,y+10,30,1,8)
            rect(pixels,105,y+22,38,2,2)
            for x in (49,196):
                # Potted fan palms on the landings.
                polygon(pixels,[(x-5,y+17),(x+5,y+17),(x+3,y+24),(x-3,y+24)],4)
                rect(pixels,x-5,y+17,10,2,12)
                for dx in (-7,0,7):
                    polygon(pixels,[(x,y+17),(x+dx-3,y+9),(x+dx,y+4+abs(dx)//2),(x+dx+3,y+9)],11)
                    rect(pixels,x+dx,y+8,1,3,7)
    # Each landing has its own view. Keep ladders and gift boxes in front.
    for deck,y in enumerate((41,81,121)):
        if room == 1:
            # Library with brass shelf labels, matching volumes and a globe.
            rect(pixels,8,y,240,27,4)
            for x in (12,84,164):
                for i in range(2):
                    z=y+i*13
                    rect(pixels,x,z+11,68,2,5)
                    for j in range(16):
                        h=6+(j*7+deck+i)%5
                        left=x+j*4+1
                        rect(pixels,left,z+11-h,3,h,(9,6,5,11,10)[(j+deck+i)%5])
                        rect(pixels,left,z+13-h,2,1,12)
                    rect(pixels,x+65,z,3,13,5)
                    rect(pixels,x+65,z,1,13,12)
            x=(121,146,104)[deck]
            rect(pixels,x-14,y,29,27,4)
            rect(pixels,x-1,y+13,3,13,12)
            rect(pixels,x-8,y+25,17,2,12)
            ellipse(pixels,x,y+12,11,11,12)
            ellipse(pixels,x,y+12,10,10,6)
            ellipse(pixels,x-2,y+10,7,7,7)
            polygon(pixels,[(x-9,y+9),(x-4,y+4),(x+2,y+6),(x,y+10),(x+4,y+14),(x-1,y+21),(x-4,y+13)],11)
            polygon(pixels,[(x+4,y+6),(x+9,y+10),(x+7,y+15),(x+4,y+11)],11)
        if room == 2:
            # The kitchen, from the overhead cupboards down to the gas range.
            rect(pixels,8,y,240,27,3)
            for x in range(8,248,20):
                rect(pixels,x,y,19,10,5)
                rect(pixels,x+1,y+1,17,8,12)
                rect(pixels,x+2,y+2,15,6,5)
                rect(pixels,x+13,y+6,3,1,8)
                rect(pixels,x,y+18,19,9,11)
                rect(pixels,x+2,y+20,14,1,7)
                rect(pixels,x+6,y+21,7,1,4)
            rect(pixels,8,y+16,240,2,4)
            for x in (44,205):
                ellipse(pixels,x,y+13,6,3,10)
                rect(pixels,x+2,y+10,2,4,11)
            x=(84,128,164)[deck]
            rect(pixels,x-14,y+15,30,12,4)
            rect(pixels,x-12,y+16,26,10,2)
            rect(pixels,x-10,y+20,22,5,4)
            for dx in (-8,-3,2,7):
                rect(pixels,x+dx,y+17,2,2,4)
            rect(pixels,x-6,y+10,13,6,10)
            rect(pixels,x-9,y+11,19,2,9)
            rect(pixels,x-6,y+10,13,1,8)
        if room == 3:
            # Three stacked aquarium tanks with bubbles and striped angelfish.
            rect(pixels,8,y,240,27,6)
            for x in range(10,240,13):
                rect(pixels,x,y+1,8,1,7)
                rect(pixels,x+4,y+3,11,1,7)
                polygon(pixels,[(x,y+27),(x+2,y+14+x%8),(x+4,y+21),(x+7,y+12+x%10),(x+5,y+27)],11)
                ellipse(pixels,x,y+26,2,1,7)
            for j in range(4):
                x=34+j*55+deck*6
                z=y+10+(deck*2+j*3)%7
                polygon(pixels,[(x-5,z),(x-12,z-5),(x-12,z+5)],12)
                ellipse(pixels,x,z,7,4,12 if j%2 else 10)
                for i in (-4,1):rect(pixels,x+i,z-3,2,7,8)
                rect(pixels,x+4,z-1,2,2,4)
                for i in range(3):
                    ellipse(pixels,x+10+i*2,z-i*4,1,1,7)
        if room == 4:
            # Porcelain cisterns, flush handles, tank lids and pedestal bowls.
            for x in (38,82,171,215):
                rect(pixels,x-6,y+3,13,14,6)
                rect(pixels,x-6,y+3,12,13,8)
                rect(pixels,x-7,y+2,14,2,14)
                rect(pixels,x-4,y+6,4,2,5)
                rect(pixels,x-4,y+19,10,8,8)
                ellipse(pixels,x,y+17,10,6,8)
                ellipse(pixels,x,y+16,11,4,14)
                ellipse(pixels,x,y+16,8,2,6)
                rect(pixels,x-5,y+25,12,2,14)
    for y in (68, 108, 148):
        rect(pixels, 12, y, 232, 8, 4)
        rect(pixels, 12, y + 1, 232, 2, 12)
        rect(pixels, 12, y, 232, 1, 8)
        for x in range(16,240,16):
            rect(pixels,x,y+3,14,2,5)
            rect(pixels,x+2,y+3,1,1,13)
            rect(pixels,x+12,y+3,1,1,13)
    for x, y in zip(mud_ladders[room], (108, 68)):
        rect(pixels, x - 5, y, 2, 40, 13)
        rect(pixels, x + 4, y, 2, 40, 13)
        for rung in range(y + 4, y + 40, 7):
            rect(pixels, x - 4, rung, 9, 2, 12)
    # Presents, a receipt and the waiting wife on the top landing.
    for center, y, color in zip(gift_centers[room], (136, 96, 56), (10, 11, 9)):
        x = center - 7
        rect(pixels, x, y, 14, 12, 4)
        rect(pixels, x + 1, y + 1, 12, 10, color)
        rect(pixels, x + 6, y, 2, 12, 13)
        rect(pixels, x, y + 3, 14, 2, 13)
        rect(pixels,x+1,y+1,12,1,8)
        for dx in (3,10):
            ellipse(pixels,x+dx,y,2,2,12)
            rect(pixels,x+dx-1,y-1,2,1,13)
    if room < 3:
        door = 210 if room % 2 == 0 else 22
        rect(pixels, door, 41, 22, 27, 4)
        rect(pixels, door + 3, 44, 16, 23, 11)
        rect(pixels, door + 6, 55, 3, 2, 13)
    for y in (40, 161, 212):
        rect(pixels, 8, y, 240, 1, 12)
    return pixels


def baby_arena():
    pixels = canvas(256, 256)
    rect(pixels, 0, 0, 256, 256, 1)
    rect(pixels, 8, 40, 240, 121, 9)
    for x in range(8, 248, 16):
        rect(pixels, x, 40, 5, 78, 10)
        rect(pixels, x + 7, 40, 3, 78, 4)
    rect(pixels, 84, 56, 88, 30, 4)
    rect(pixels, 88, 60, 80, 22, 12)
    # Spangled marquee, fluted curtains and ankle-height brass footlights.
    for x in range(16,241,16):
        rect(pixels,x,41,3,2,13)
        rect(pixels,x,43,2,1,14)
        if x<80 or x>176:
            for dx,dy in ((0,0),(1,1),(-1,1),(0,2),(0,-1)):
                rect(pixels,x+dx,62+(x//16%3)*6+dy,1,1,8)
    for x in (20,37,203,220):
        polygon(pixels,[(x,44),(x+8,44),(x+14,54),(x-6,54)],4)
        rect(pixels,x-4,54,16,2,13)
    # Velvet swags with gold braid, crowned laurel crest, and two rows of spectators.
    for x in range(8,248,48):
        for i in range(48):
            drop = 10-(i-24)**2//58
            rect(pixels,x+i,44,1,drop,4)
            rect(pixels,x+i,43+drop,1,1,13)
            rect(pixels,x+i,46+drop,1,1,12)
    # Recessed pockets keep all three voting crowns clear of the gold trim.
    rect(pixels,88,44,80,14,4)
    for x in (100,124,148):
        rect(pixels,x-2,46,12,12,12)
        rect(pixels,x-1,47,10,10,1)
    for x in (89,161):
        for y in range(62,83,5):
            rect(pixels,x,y,6,3,13)
            rect(pixels,x+1,y,4,1,14)
    for x in (108,147):
        for j in range(5):
            k=x+(2-j)**2*(1 if x>128 else -1)
            rect(pixels,k,62+4*j,2,4,13)
            rect(pixels,k-2,62+4*j,6,2,8)
    rect(pixels,8,90,240,29,4)
    for x in range(8,248,16):
        ellipse(pixels,x+8,93,5,5,9)
        rect(pixels,x+5,93,6,5,5)
        rect(pixels,x+2,98,12,9,1)
    for x in range(8,248,24):
        ellipse(pixels,x+12,104,8,9,1)
        rect(pixels,x+7,102,10,10,5)
        rect(pixels,x+7,102,10,3,3)
        rect(pixels,x+9,104,2,2,1)
        rect(pixels,x+13,104,2,2,1)
        rect(pixels,x+10,108,4,2,1)
        rect(pixels,x+2,112,20,7,1)
        rect(pixels,x+10,112,4,4,8)
        rect(pixels,x+8,113,8,2,10)
    rect(pixels,8,116,240,1,12)
    # Trophy on the pageant banner.
    ellipse(pixels, 128, 68, 12, 6, 13)
    for x in (112,136):
        ellipse(pixels,x+4,67,5,5,13)
        ellipse(pixels,x+4,67,3,3,12)
    rect(pixels,116,62,24,2,14)
    rect(pixels,120,64,3,7,8)
    rect(pixels, 126, 71, 4, 7, 13)
    rect(pixels, 120, 77, 16, 2, 13)
    rect(pixels, 13, 119, 230, 40, 3)
    rect(pixels, 13, 120, 230, 3, 13)
    for y in range(123,149):
        width = 18 + (y-123)*2//3
        for col in range(-7,7):
            left=max(20,128+col*width)
            right=min(236,128+(col+1)*width)
            if left<right:
                rect(pixels,left,y,right-left,1,2 if (col+(y>132))%2 else 3)
    rect(pixels, 13, 149, 230, 3, 12)
    rect(pixels, 13, 153, 230, 6, 4)
    for x in (18, 236):
        rect(pixels, x, 119, 3, 34, 13)
    for x in range(24,239,16):
        rect(pixels,x,154,7,4,1)
        rect(pixels,x+1,154,5,3,13)
        rect(pixels,x+2,154,3,1,14)
    return pixels


def lap_skyline(road,lap):
    # The road starts at y=78, two pixels inside the last skyline tile.
    p=[row[:] for row in road]
    if lap==0:return p
    for y in range(40,78):
        rect(p,0,y,256,1,2 if y<49 else 3 if y<59 else 4)
    if lap==1:
        # Solar disc, terraced cliffs and a motel among the saguaros.
        ellipse(p,178,59,16,16,14)
        for y in range(58,74,4):rect(p,159,y,38,1,4)
        for x,w,y in ((-5,55,58),(48,36,46),(96,18,58),(196,42,52),(239,22,61)):
            x=max(0,x)
            polygon(p,[(x,78),(x+6,y+9),(x+8,y),(x+w-7,y),(x+w-5,y+11),
                       (min(256,x+w),78)],9)
            rect(p,x+8,y,w-14,2,11)
            rect(p,x+8,y+2,3,9,8)
            rect(p,x+8,y+12,w-12,2,8)
        rect(p,0,73,256,5,7)
        for x,h in ((9,19),(25,13),(83,21),(151,9),(224,16),(242,22)):
            rect(p,x,76-h,3,h,7)
            for d in (-1,1):
                y=72-h//2+d*2
                rect(p,x-3 if d<0 else x,y,6,2,7)
                rect(p,x-3 if d<0 else x+5,y-5,2,6,7)
        rect(p,31,63,40,14,7)
        rect(p,28,62,46,3,15)
        for x in range(34,70,7):rect(p,x,67,4,5,14)
        rect(p,37,51,2,12,7)
        rect(p,30,49,16,9,15)
        for x in (33,41):rect(p,x,51,2,5,14)
        polygon(p,[(34,51),(42,51),(38,56)],14)
    elif lap==2:
        # A suspension bridge over the inlet at dusk.
        ellipse(p,68,58,10,10,14)
        polygon(p,[(0,58),(29,52),(56,65),(93,59),(128,66),(178,57),
                   (192,61),(229,52),(256,57),(256,78),(0,78)],8)
        rect(p,0,68,256,10,9)
        for x in range(0,250,7):
            rect(p,x,68+x%9,6,1,12 if 54<x<82 else 8)
        for x in range(256):
            d=(x-39)%168
            y=47+d*(168-d)//540
            if x<39:y=47+(39-x)//3
            if x>207:y=47+(x-207)//3
            rect(p,x,y,1,2,7)
            if x%6==0:rect(p,x,y,1,64-y,7)
        for x in (39,207):
            for i in (-5,5):
                rect(p,x+i,44,4,33,7)
                rect(p,x+i,44,1,22,15)
                rect(p,x+i,42,3,2,14)
            for y in (47,54,70):rect(p,x-4,y,12,3,7)
        rect(p,0,64,256,4,7)
        for x in range(2,256,8):rect(p,x,64,3,1,14)
    else:
        # Moonlight, skyline with rooftop beacons and a lit observation wheel.
        for x in range(2,255,4):p[41+(x*17+x*x)%23][x]=13 if x%3 else 14
        ellipse(p,177,52,10,10,14)
        ellipse(p,173,50,8,8,3)
        for x in range(0,256,8):
            y=56+(x*13+x*x)%15
            rect(p,x,y,8,78-y,7)
            rect(p,x,y,1,78-y,8)
            if y<60:rect(p,x+4,y-5,1,6,7);p[y-5][x+4]=15
            for i in range(y+2,76,3):
                for j in (2,5):
                    if (x+i+j)%4:rect(p,x+j,i,2,1,11 if (x+i)%3 else 12)
        for x in (195,218,237):
            rect(p,x,48,11,30,7)
            rect(p,x+4,42,3,7,7)
            rect(p,x+4,42,3,2,15)
            for y in range(49,73,3):rect(p,x+1,y,8,1,13 if y%2 else 12)
        for i in range(16):
            angle=i*pi/8
            for j in range(16):
                x=52+round(j*cos(angle));y=59+round(j*sin(angle))
                p[y][x]=8
            rect(p,x-1,y-1,3,3,15 if i%2 else 12)
        polygon(p,[(41,78),(52,56),(63,78)],7)
        ellipse(p,52,59,3,3,14)
    return p


def focus_scene():
    p = canvas(256,256)
    rect(p,0,0,256,256,1)

    # Mountain air, illuminated cloud edges and an assembly plant on the far ridge.
    for y in range(40,80):
        rect(p,0,y,256,1,2 if y<49 else 3 if y<60 else 4)
    ellipse(p,204,54,8,8,14)
    for x,y,w in [(8,48,31),(35,52,18),(76,45,22),(146,49,26),(213,46,23)]:
        polygon(p,[(x,y+2),(x+5,y),(x+11,y),(x+15,y-2),(x+w-4,y),
                   (x+w,y+1),(x+w-7,y+3)],13)
        rect(p,x+6,y+3,w-9,1,12)
    polygon(p,[(0,64),(14,58),(31,62),(49,51),(68,64),(89,55),(106,61),
               (128,50),(145,60),(170,54),(195,67),(215,57),(239,51),(256,57),
               (256,80),(0,80)],8)
    for x,y in [(49,51),(128,50),(239,51)]:
        polygon(p,[(x-8,y+7),(x,y),(x+7,y+5),(x+2,y+4),(x-1,y+3)],12)
    polygon(p,[(0,70),(20,64),(40,68),(65,60),(99,72),(121,65),(145,69),
               (173,59),(198,67),(218,62),(255,69),(256,80),(0,80)],9)
    for x in range(0,256,8):
        h=(x//8*13)%7
        rect(p,x,75-h,8,5+h,10)
    # A backlit city on the opposite shore. The sunset and night ramps
    # turn the same glass panes into warm office lights.
    for i,x in enumerate((0,9,72,80,93,102,110,139,148,156,187,198,206,218,231,240,248)):
        top=70-(i*7%13)
        w=7 if i%2 else 9
        if x==248: w=8
        rect(p,x,top,w,78-top,7)
        rect(p,x,top,2,77-top,8)
        rect(p,x,top,w,1,10)
        if top<62:
            rect(p,x+2,top-5,1,5,7)
            p[top-5][x+2]=15
        for j in range(top+2,76,3):
            for k in range(x+2,x+w-1,3):
                rect(p,k,j,2,1,(11,9,12,9,7)[(j*3+k*7)%5])
    for x in range(0,256,3):
        if x<118 or x>138:
            rect(p,x,76,3,2,10)
            if x%5<2: rect(p,x,76,2,1,12)
    # Sawtooth roof, glazed brick bays and candy-striped smokestacks.
    for x in (43,52):
        rect(p,x,56,4,18,7);rect(p,x,56,1,17,11)
        for y in (57,62): rect(p,x,y,4,2,15)
        rect(p,x-1,55,6,2,7)
    rect(p,23,69,49,9,7)
    for x in range(24,71,8):
        polygon(p,[(x,69),(x+7,64),(x+7,70)],7)
        rect(p,x+5,67,2,2,12)
        rect(p,x+1,72,5,2,11)
    # Riveted water tank on four legs.
    for x in (171,182): rect(p,x,60,2,18,7)
    for j in range(9):
        p[65+j][172+j]=7;p[65+j][182-j]=7
    rect(p,168,56,18,9,11)
    rect(p,169,56,4,8,12);rect(p,182,56,4,8,8)
    polygon(p,[(166,56),(176,50),(188,56)],7)
    rect(p,168,61,18,1,15);rect(p,168,65,18,1,7)
    for x,y,r in [(5,73,5),(13,74,6),(82,76,4),(159,76,4),(223,75,5),(232,74,6),(247,74,7)]:
        ellipse(p,x,y,r,r-1,10)
        ellipse(p,x-1,y-2,r-2,r-3,6)
    # The scanline scroll starts at the horizon. Keep the driving surface quiet.
    for y in range(78,173):
        z=y-78
        half=7+z*6//5
        edge=1+z//30
        row=p[y]
        for x in range(256):
            offset=abs(x-128)
            if offset<half-edge:
                row[x]=8 if offset<half*4//5 else 9
                if z>30 and y%8==3 and x%32 in (3,4): row[x]=10
            elif offset<half:
                row[x]=15
            elif offset<half+edge+1:
                # Four palette entries advance along the rumble strip.
                row[x]=11+((int((z+12)**0.5*2.5))%4)
            elif offset<half+edge+2+z//22:
                row[x]=4
            else:
                row[x]=6 if (z//(3+z//20))%3 else 7
                if z>15 and offset>half+8 and (x+2*y)%13<2: row[x]=7
                if z>25 and offset>half+12 and (x-3*y)%19==0: row[x]=5
                if z>22 and y%4==1 and x%16 in (0,1): row[x]=5
                # Steel Armco rises above the verge towards the foreground.
                rail=half+6+z//5
                if rail<=offset<rail+max(1,z//28):
                    row[x]=3
                elif rail+max(1,z//28)<=offset<rail+max(2,z//12):
                    row[x]=5
    # Bevelled instrument housings. The text sits on untextured insets.
    rect(p,0,0,256,40,8)
    for x,w in [(4,78),(85,60),(148,104)]:
        rect(p,x,10,w,17,5)
        rect(p,x+1,11,w-2,15,1)
        rect(p,x+2,11,w-4,1,9)
    rect(p,3,29,165,11,1)
    rect(p,174,27,75,13,5)
    rect(p,176,28,71,11,1)
    rect(p,178,29,67,8,2)
    rect(p,178,33,67,4,6)
    polygon(p,[(201,37),(210,31),(214,31),(227,37)],8)
    rect(p,211,34,2,1,14)
    for x in (5,249):rect(p,x,4,3,2,10)
    # Pressed steel dash lip, paired vents and side indicator lamps.
    rect(p,0,0,256,2,5)
    for x in (14,100,186):
        for i in range(12):
            rect(p,x+i*5,4,3,3,1)
            rect(p,x+i*5,7,3,1,4)
    for x in (0,252):
        for y in (11,16,21):
            rect(p,x,y,3,3,12 if y==11 else 13 if y==16 else 6)
    rect(p,0,173,256,3,10)
    rect(p,0,176,256,48,8)
    for y in (176,192,208):
        rect(p,3,y,250,12,1)
        rect(p,4,y+11,248,1,5)
    return p


def prototype_pose(degrees):
    """Project the same chassis, glass and axles into every driving and skid pose."""
    car=canvas(32,32)
    angle=degrees*pi/180
    c,s=cos(angle),sin(angle)
    def point(x,z,h):
        x*=1.16
        return round(15.5+x*c+z*s),round(25-(z*c-x*s)*0.39-h)
    def face(vertices,ink):
        polygon(car,[point(*v) for v in vertices],ink)
    def deck(x,z1,z2,h,ink):
        face([(-x,z1,h),(x,z1,h),(x,z2,h),(-x,z2,h)],ink)
    def panel(x1,x2,z,h1,h2,ink):
        face([(x1,z,h1),(x2,z,h1),(x2,z,h2),(x1,z,h2)],ink)
    ellipse(car,16,27,13,2,1)
    for x in (-8,8):
        for z in (-8,8):
            cx,cy=point(x,z,2)
            ellipse(car,cx,cy,2,3,1)
    face([(-8,-12,6),(8,-12,6),(9,-9,7),(9,7,7),(8,12,5),
          (-8,12,5),(-9,7,7),(-9,-9,7)],12)
    face([(8,-12,6),(9,-9,7),(9,7,7),(8,12,5),(8,11,2),(8,-11,2)],11)
    face([(9,-10,3),(9,10,3),(9,9,2),(9,-9,2)],8)
    # Cream side flashes sweep up over the rear wheel arches.
    face([(9,-10,6),(9,-7,6),(9,5,3),(9,1,3)],14)
    face([(9,-2,6),(9,1,6),(9,1,5),(9,-2,5)],1)
    # Near bumper and lights. The stripe follows the hood around to the front.
    z=-12 if c>=0 else 12
    panel(-8,8,z,2,6,11)
    panel(-8,8,z,2,3,8)
    if c>=0:
        panel(-8,8,z,4,7,1)
        panel(-2,2,z,4,6,14)
        panel(4,7,z,2,3,10)
    else:
        for x in (-4,2):
            face([(x,4,7),(x+2,4,7),(x+2,11,6),(x,11,6)],14)
        panel(-4,4,z,3,5,1)
    for x in (-8,5):
        panel(x,x+3,z,5,7,15 if c>=0 else 14)
        panel(x,x+1,z,5,6,13)
    def wing():
        for x in (-7,6):
            panel(x,x+1,-10,7,10,1)
        deck(10,-12,-9,10,11)
        panel(-10,10,-12,9,10,1)
        deck(9,-11,-9,10,15)
    if c<0: wing()
    bottom=[(-8,-7,7),(8,-7,7),(8,6,7),(-8,6,7)]
    top=[(-6,-4,14),(6,-4,14),(6,2,14),(-6,2,14)]
    for a,b in [(1,2),(0,1) if c>=0 else (2,3)]:
        face([bottom[a],bottom[b],top[b],top[a]],5)
    face([(8,-5,8),(8,4,8),(6,2,13),(6,-3,13)],2)
    # Pillars and narrow highlights keep the glass legible in the charged palette.
    face([(8,-1,8),(8,0,8),(6,0,13),(6,-1,13)],1)
    end=1 if c<0 else -1
    face([(-6,6*end,9),(-3,6*end,9),(1,3*end,13),(-2,3*end,13)],10)
    face(top,12)
    for x in (-4,2):
        face([(x,-4,14),(x+2,-4,14),(x+2,2,14),(x,2,14)],14)
    if c>=0: wing()
    for z in (-8,8):
        cx,cy=point(9,z,2)
        ellipse(car,cx,cy,max(1,round(2.5*s)),3,1)
        if s>0.35: ellipse(car,cx,cy,1,1,10)
    return car


def race_sheet(motion=False):
    sheet = canvas(128,128)
    def put(i,img):
        left,top = i%4*32,i//4*32
        for y,row in enumerate(img): sheet[top+y][left:left+32] = row
    def vehicle(i,kind,width,turn=0,rolling=False,braking=False,front=False):
        car=canvas(32,32)
        van=kind=='van'
        proto=kind=='prototype'
        dark,light=(11,12) if proto else (4,14) if van else (9,10)
        # Rubber, cast shadow, underside and exhaust.
        ellipse(car,16,28,15,2,1)
        for x in (3,24):
            rect(car,x,20,5,10,1)
            rect(car,x+1,26,3,2,8)
        if van:
            polygon(car,[(3,25),(3,7),(5,4),(25,4),(28,7),(29,25)],1)
            rect(car,5,6,21,16,light);rect(car,25,7,2,17,dark)
            for x in (7,17):
                rect(car,x,9,7,7,1);rect(car,x+1,10,5,5,5);rect(car,x+1,10,4,2,2)
            rect(car,15,7,1,17,dark)
            rect(car,6,19,18,2,9); rect(car,14,18,3,1,1)
        else:
            roof=6 if proto else 9
            polygon(car,[(2,25),(3,18),(6,16),(8,roof+2),(11,roof),
                         (22,roof),(24,roof+2),(26,17),(29,19),(30,25)],1)
            polygon(car,[(4,21),(6,17),(9,roof+2),(13,roof+1),(21,roof+1),
                         (24,roof+4),(26,18),(28,21)],light)
            polygon(car,[(7,17),(10,roof+3),(21,roof+3),(24,17)],5)
            polygon(car,[(9,16),(11,roof+3),(19,roof+3),(13,16)],2)
            rect(car,12,roof+4,6,1,3)
            rect(car,11,16,12,1,1)
            if proto:
                rect(car,15,roof+1,3,2,14)
                rect(car,18,14,3,2,8)
            else: rect(car,13,17,7,1,13)
        rect(car,3,21,26,6,dark)
        rect(car,4,20,24,2,light)
        if proto:
            rect(car,3,18,26,2,1);rect(car,4,18,23,1,12)
            rect(car,15,20,3,2,14)
        if not van:
            rect(car,10,24,12,2,1)
        for x in (4,23):
            rect(car,x,22,5,3,1);rect(car,x,22,4,2,12);rect(car,x,22,2,1,13)
        rect(car,4,26,24,2,8);rect(car,6,26,19,1,10)
        rect(car,13,24,6,2,14);rect(car,22,28,3,1,10)
        if front:
            # Hood, split grille and headlights read differently from the spoiler and plate.
            polygon(car,[(7,17),(23,17),(28,22),(4,22)],12)
            rect(car,14,17,3,5,14)
            rect(car,4,22,24,4,11)
            for x in (4,23):
                rect(car,x,22,5,2,14);rect(car,x,24,4,1,13)
            rect(car,11,23,10,3,1);rect(car,12,24,8,1,8)
        if braking:
            for x in (3,22):
                rect(car,x,21,7,3,12);rect(car,x+1,22,4,1,13)
            rect(car,12,15,8,1,12)
        if rolling:
            # Compress the suspension against the tires; leave the contact patch planted.
            for y in range(26,3,-1): car[y]=car[y-1][:]
            for x in (3,24): rect(car,x+1,28,3,1,8)
        if turn:
            # Keep the rear axle planted while the roof yaws and the outside flank rolls.
            for y in range(4,26):
                shift=max(0,(25-y)*turn//10)
                car[y]=bytearray(shift)+car[y][:32-shift]
            polygon(car,[(2,23),(5,18),(9+turn,13),(8,20),(6,25),(2,26)],dark)
            rect(car,4,21,2,2,light)
            if turn>1:
                polygon(car,[(6,18),(11,12),(10,16),(8,19)],5)
                ellipse(car,5,25,2,3,1);rect(car,5,24,1,3,8)
        scaled=canvas(32,32)
        for y in range(width):
            for x in range(width):
                scaled[32-width+y][(32-width)//2+x]=car[y*32//width][x*32//width]
        put(i,scaled)
    if motion:
        for slot,angle in enumerate((48,19,180,135)):
            put(slot,prototype_pose(angle))
        vehicle(4,'sedan',32,turn=2)
        vehicle(5,'sedan',21,turn=2)
        vehicle(6,'sedan',32,braking=True)
        vehicle(7,'sedan',32,rolling=True)
        return b"".join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,64,8) for x in range(0,128,8))
    put(0,prototype_pose(0));put(1,prototype_pose(8))
    for i,w in enumerate((12,21,32)):
        vehicle(2+i,'sedan',w);vehicle(5+i,'van',w)
    v=canvas(32,32)
    for x,y,r in [(9,20,7),(16,16,9),(23,22,7)]:
        ellipse(v,x,y,r,r-2,6);ellipse(v,x,y-2,r-2,r-4,7)
    put(8,v)
    for i,tilt in enumerate((False,True)):
        v=canvas(32,32)
        polygon(v,[(12,28),(10,24),(13,16),(16,14),(17,9),(21,10),(20,16),(21,19),(18,28)],14)
        rect(v,15,18,5,5,9);rect(v,17,8,5,3,11)
        if tilt:v=[bytearray(row) for row in zip(*v[::-1])]
        put(9+i,v)
    # Small objects use the first tile of slots 11 through 15.
    for i in range(5):
        v=canvas(32,32)
        if i==0:
            rect(v,2,2,3,6,14)
            # Adjacent small tile is the moving red-topped verge post.
            rect(v,10,2,3,6,14)
            rect(v,10,2,3,2,12)
            for j in range(4):
                rect(v,19-j,1+j,2,2,9)
                rect(v,20+j,1+j,2,2,10)
            polygon(v,[(25,0),(31,0),(30,4),(28,7),(26,4)],12)
            rect(v,27,0,3,3,13)
        if i==1:
            rect(v,0,5,8,2,1)
            # Two small objects make the waiting passenger, coat and handbag.
            for y,row in enumerate(("..aaaa..",".aaaaaa.",".aeffaa.",".aff1fa.","..fff...","...f....","..bbb...",".bbbbb..")):
                for x,c in enumerate(row):
                    if c!='.':v[y][8+x]=int(c,16)
            for y,row in enumerate((".bbbbb..",".bbbbb..","bbbbbb9.","bbbbbb99",".bbbb.99","..1.1...","..1.1...","..1.11..")):
                for x,c in enumerate(row):
                    if c!='.':v[y][16+x]=int(c,16)
            rect(v,24,0,7,6,9); rect(v,26,1,1,4,14)
            rect(v,27,1,2,1,14); rect(v,28,2,1,1,14); rect(v,27,3,2,1,14)
            rect(v,27,6,1,2,10)
        if i==2:
            rect(v,1,3,6,3,9);rect(v,2,2,4,2,10)
            rect(v,1,5,2,1,13);rect(v,6,5,1,1,13)
            polygon(v,[(8,1),(14,0),(16,6),(9,8)],9)
            rect(v,10,2,4,3,3);rect(v,13,5,2,1,14)
        if i==2:
            for j in range(2):
                for y in range(8):
                    for x in range(8):
                        v[y][16+j*8+x]=14 if (x//4+y//4+j)%2 else 1
            rect(v,0,12,7,2,1);rect(v,2,12,3,1,3)
        if i==3:  # Low, irregular pool with two glints on the oily surface.
            ellipse(v,15,26,14,4,1);ellipse(v,21,24,8,3,1)
            rect(v,8,25,6,1,9);rect(v,14,24,5,1,3)
            rect(v,19,27,7,1,11);rect(v,2,28,5,1,1)
        if i==4: v=prototype_pose(90)
        put(11+i,v)
    # Free OBJ tiles under the road markers fit a full rim and a distant icon.
    wheel=canvas(24,24)
    for y in range(24):
        for x in range(24):
            r=(x-11)**2+(y-11)**2
            if 54<=r<=107: wheel[y][x]=1 if r<65 or r>89 else 13
    for j in range(7):
        rect(wheel,4+j,8+j//2,2,2,13)
        rect(wheel,16-j,8+j//2,2,2,13)
        rect(wheel,10,12+j,3,1,10)
    ellipse(wheel,11,12,3,3,11);rect(wheel,10,10,2,2,14)
    rect(wheel,5,4,4,1,14)
    for y,row in enumerate(wheel): sheet[72+y][100:124]=row
    # A bend board, two scales of road paint, and a distant bollard.
    for tile, rows in enumerate((
        ("..eeee..",".dddddd.","dd11dddd","dd111ddd","ddd111dd","dd111ddd",".d11ddd.","...55..."),
        ("........","........","........","........","...ee...","........","........","........"),
        ("........","........","........","...e....","...ee...","...ee...","........","........"),
        ("........","........","........","...c....","...e....","...e....","........","........"),
    )):
        for y,row in enumerate(rows):
            for x,c in enumerate(row):
                if c!='.':sheet[112+y][tile*8+x]=int(c,16)
    for y,row in enumerate(("..dd....",".deedd..","dd..edd.","d.dd.dd.",".ddddd..","..ddd...","........","........")):
        for x,c in enumerate(row):
            if c!='.':sheet[112+y][32+x]=int(c,16)
    # Start/finish furniture shares unused 8x8 cells beneath the trackside objects.
    def stamp(tile,rows):
        left,top=(tile%16)*8,(tile//16)*8
        for y,row in enumerate(rows):
            for x,c in enumerate(row):
                sheet[top+y][left+x]=0 if c=='.' else int(c,16)
    pennant=(
        ".d..............",".e1ee111........",".a1ee111ee111...",
        ".a111eee11eee11.",".a111eee11eee11e",".aeee111ee111eee",
        ".aeee111ee111eee",".a111eee11eee11.",".a111eee11eee11.",
        ".a...111ee111e..",".a......ee111...",".a..............",
        ".a..............",".a..............",".a..............",".a..............")
    for j,tile in enumerate((208,209,210,211)):
        col=(j%2)*8; top=(j//2)*8
        stamp(tile,[row[col:col+8] for row in pennant[top:top+8]])
    stamp(213,[".a5....."]*6+[".cc.....",".ee....."])
    stamp(214,[".a5.....",".e5.....","ded.....","1c11....","1ee11...","155511..","111111..","........"])
    stamp(215,[".d......",".ee11...",".a1ee11.",".a1ee11e",".aeee11.",".a..1ee.",".a......",".a......"])
    stamp(240,[".a......",".a......",".a......",".a......",".c......",".e......","1c11....","11111..."])
    stamp(241,["........","........",".e11....",".aee1...",".a11....",".a......",".c......","111....."])
    # Spare 8x8 cells below the pickups. Smoke expands from hot grey
    # to a broken outline while the twin exhausts alternate lengths.
    stamp(229,["........","........","...aa...","..aeea..","..aa9a..","...99...","........","........"])
    stamp(230,["........","..aaa...",".aeeaa..",".eaeeaa.","aaa9aaa.",".a9aa9..","..999...","........"])
    stamp(231,["..aa....",".a..aaa.","a...a..a","..a....a","a....aa.",".aa.a...",".9..99..","........"])
    stamp(245,[".1aaaa1.","..deed..","..ceed..","..cdd...","...c....","........","........","........"])
    stamp(246,[".1aaaa1.","..deed..","..ceed..","..dedc..","..cdc...","...d....","...c....","........"])
    stamp(247,[".1aaaa1.","..deed..","..ceed..","..deed..","..cddc..","..cdd...","...c....","...c...."])
    # Foreshortened paint, with cool grey edging on the near checks.
    stamp(242,["........"]*6+["ee11ee11","11ee11ee"])
    stamp(243,["........"]*4+["eee111ee","eee111ee","111eee11","111aaa11"])
    stamp(244,["........"]*2+["eeee1111","eeee1111","aaaa1111","1111eeee","1111eeee","1111aaaa"])
    return b"".join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))


def nacho_scene(rotating=False):
    p=canvas(256,256)
    rect(p,0,0,256,224,1)
    # Padded booth behind the platter, brass piping and a dim red tablecloth.
    for x in range(0,256,16):
        rect(p,x,44,15,106,7);rect(p,x+2,46,11,70,11)
        rect(p,x+6,55,3,2,7)
    rect(p,0,136,256,39,11)
    for x in range(0,256,16):
        rect(p,x,144,8,8,7);rect(p,x+8,152,8,8,7)
    for y in (78,122,166):
        rect(p,9,y,238,2,14);rect(p,10,y+2,236,2,8)
        rect(p,13,y+4,230,4,4)
        for x in range(16,240,8):
            rect(p,x,y+4,3,2,13);rect(p,x+3,y+6,3,1,8)
    # Festooned light cord and pendant shades across the dining room.
    for x in range(0,256,32):
        for j in range(32):
            p[32+(j*(31-j)//42)][x+j]=8
        for j in (7,16,25):
            y=33+j*(31-j)//42
            rect(p,x+j,y,2,3,13)
            rect(p,x+j,y,1,1,14)
    for x in (24,96,160,232):
        for y in (53,):
            rect(p,x-3,y,6,13,4)
            rect(p,x-7,y+9,14,2,8)
            polygon(p,[(x-9,y+8),(x-4,y+1),(x+4,y+1),(x+9,y+8)],12)
            rect(p,x-6,y+7,12,1,13)
            rect(p,x-3,y+8,6,2,14)
    for x in (24,96,160,232):
        for y in (78,122):
            for dx in (-4,3):
                rect(p,x+dx,y+2,2,41,5);rect(p,x+dx,y+2,1,40,10)
            for dy in range(6,42,7):rect(p,x-3,y+dy,7,2,10)
            for dx in (-4,0,4):rect(p,x+dx,y-7,1,9,14)
    for x in (60,128,196):
        ellipse(p,x,169,19,4,5);ellipse(p,x,168,18,3,14)
        ellipse(p,x,168,14,2,10)
    if rotating:
        # The second order arrives on a turquoise conveyor with a wraparound belt.
        for y in range(44,166):
            for x in range(256):
                if p[y][x]==11: p[y][x]=5
                elif p[y][x]==7: p[y][x]=1
        for x in range(12,241,16):
            for j in range(4):
                rect(p,x+j,125+j,3,1,13)
                rect(p,x+j,131-j,3,1,13)
    for y in (1,176,194,218):rect(p,5,y,246,1,8)
    return p


def house_cutaway(mood):
    p=canvas(256,256)
    rect(p,0,0,256,224,1)
    for x in range(0,256,16):
        rect(p,x,34,15,87,7);rect(p,x+2,36,11,77,11)
    # Booth lighting, checkered linen and the date leaning over his almost empty plate.
    for x in (32,96):
        rect(p,x,25,1,20,8)
        polygon(p,[(x-12,53),(x-5,43),(x+5,43),(x+12,53)],4)
        rect(p,x-10,53,20,2,13)
    polygon(p,[(117,138),(132,102),(152,92),(184,91),(216,105),(232,141)],5)
    for x in range(138,210,11):rect(p,x,108,2,24,2)
    polygon(p,[(153,93),(157,81),(180,81),(187,93),(173,108)],9)
    ellipse(p,167,66,23,28,4);ellipse(p,169,70,21,26,9)
    ellipse(p,173,72,15,20,13)
    polygon(p,[(145,70),(143,48),(151,39),(175,36),(189,45),(192,62),(182,55),(165,51),(154,58),(151,73)],4)
    polygon(p,[(146,50),(154,42),(170,39),(180,42),(160,45)],8)
    for x in (154,174):
        rect(p,x,62,10,2,4);rect(p,x,68,10,3,14);rect(p,x+1,69,3,3,1)
    rect(p,166,76,5,2,8);rect(p,159,86,13,2,4)
    # Squint at the plate, recoil, then either chomp or stare into the void.
    for x in (153,174):
        rect(p,x,60,11,14,9 if x<160 else 13)
        lift=(4,0,6,2)[mood]
        for i in range(12):
            slope=i//4 if x==153 else (11-i)//4
            rect(p,x+i,56+lift+slope,1,2,4)
        h=(3,5,1,4)[mood]
        ellipse(p,x+5,68,6,h,14 if mood!=2 else 4)
        if mood!=2:
            px=x+(3,2,4,6)[mood]
            ellipse(p,px,69,2,h,1)
            rect(p,px,68,1,1,14)
        rect(p,x+1,74,8,1,8)
    polygon(p,[(166,67),(165,76),(161,77),(170,79)],8)
    rect(p,163,76,5,1,9)
    if mood==1:
        ellipse(p,166,86,7,6,4)
        ellipse(p,166,89,4,2,12)
        rect(p,162,81,9,2,14)
    elif mood==2:
        rect(p,157,84,17,4,13)
        rect(p,158,87,16,2,4)
        rect(p,157,85,2,3,4)
        rect(p,173,85,2,3,4)
    elif mood==3:
        ellipse(p,167,84,9,5,4)
        rect(p,159,81,16,3,14)
        rect(p,163,87,9,1,12)
    rect(p,0,132,256,42,11)
    for y in range(132,173,8):
        for x in range((y//8%2)*8,256,16):rect(p,x,y,8,8,7)
    # Dessert soda, ice cubes, a bent straw and a folded napkin.
    polygon(p,[(13,128),(42,128),(38,155),(19,155)],10)
    polygon(p,[(16,131),(39,131),(36,151),(21,151)],4)
    rect(p,20,132,2,16,14)
    for x in (23,30):rect(p,x,132,5,4,8)
    rect(p,32,117,2,16,12);rect(p,33,116,10,2,12)
    polygon(p,[(174,155),(223,133),(232,158)],8)
    polygon(p,[(174,155),(218,139),(214,153)],14)
    for x in (159,178):
        rect(p,x-5,64,10,1,8)
    polygon(p,[(147,97),(161,102),(171,114),(153,108)],2)
    polygon(p,[(185,93),(175,106),(173,114),(192,105)],2)
    for y in (113,120,127):
        rect(p,171,y,2,2,10)
    ellipse(p,109,149,48,13,1);ellipse(p,108,146,48,12,10)
    ellipse(p,108,144,45,10,14);ellipse(p,108,144,34,6,10)
    return p


def house_sprites():
    sheet=canvas(128,128)
    def put(slot,p):
        for y,row in enumerate(p):sheet[(slot//4)*32+y][slot%4*32:slot%4*32+32]=row
    for slot in range(4):
        p=canvas(32,32);step=slot%2;server=slot>=2
        for x in (13-step*2,18+step*2):
            rect(p,x,24,3,6,1);rect(p,x-1,29,5,2,8)
        polygon(p,[(11,15),(18,14),(21,18),(21,25),(10,25)],14 if server else 2)
        rect(p,13,18,5,4,1 if server else 5)
        if server:rect(p,12,23,7,3,14)
        ellipse(p,15,11,5,6,1);rect(p,13,9,7,6,9);rect(p,18,10,3,2,9)
        rect(p,17,9,1,1,1);rect(p,11,6,8,3,4 if server else 1)
        if not server:
            rect(p,10,9,3,8,1);rect(p,9,15,4,3,4);rect(p,13,12,1,2,13)
        if step:
            # Torso dips as one foot kicks out and the opposite arm swings forward.
            for y in range(24,3,-1):p[y]=p[y-1][:]
            rect(p,8,25,6,3,1);rect(p,9,28,6,3,0)
            rect(p,7,26,3,3,8)
        rect(p,19,18-step,4+step*3,3,9)
        rect(p,8+step*2,17+step,4,4,14 if server else 2)
        rect(p,8+step*2,21+step,3,2,9)
        rect(p,14,10+step,2,1,13)
        rect(p,12,7+step,5,1,8)
        if server:
            rect(p,14,17,4,2,12);rect(p,13,22,7,2,10)
        else:
            rect(p,12,24,8,1,13);rect(p,10,11+step,2,4,4)
        if server:rect(p,21,17-step,7,1,10);rect(p,23,15-step,3,2,14)
        put(slot,p)
    for slot in (4,5,6,7):
        p=canvas(32,32)
        polygon(p,[(0,25),(4,21),(25,20),(31,24),(24,29),(8,30)],4)
        polygon(p,[(0,24),(5,20),(25,19),(31,23),(23,27),(8,28)],13)
        for x in (6,12,19,24):rect(p,x,24-x%3,2,1,8)
        if slot!=4:
            polygon(p,[(3,22),(7,18),(23,18),(28,21),(24,25),(20,23),(15,26),(9,23)],15)
            rect(p,8,19,12,2,13);rect(p,22,22,2,5,15)
        if slot!=5:
            for x,y in ((6,19),(12,17),(18,18),(23,20)):
                ellipse(p,x,y,4,3,4);rect(p,x-2,y-2,4,2,8)
        if slot==7:
            for x,y in ((9,17),(19,16)):ellipse(p,x,y,3,2,6);rect(p,x,y,1,1,1)
            rect(p,24,18,3,2,12)
        put(slot,p)
    for slot in range(8,12):
        p=canvas(32,32);ellipse(p,15,23,14,4,5);ellipse(p,15,22,13,3,14)
        w=(10,9,6,3)[slot-8]
        polygon(p,[(15-w,18),(15+w,18),(15,24)],13)
        if slot<=9:ellipse(p,15,19,2,1,4)
        if slot==10:rect(p,15,19,2,2,15)
        put(slot,p)
    for slot in (12,13,15):
        p=canvas(32,32)
        ellipse(p,15,9,6,7,4);rect(p,12,8,10,8,9);rect(p,19,9,1,1,1)
        rect(p,14,14,6,1,4);polygon(p,[(9,18),(15,16),(21,17),(24,30),(6,30)],5)
        rect(p,11,19,3,8,2)
        rect(p,6,25,20,6,0)
        for x in (11,18):
            foot=x+(3 if x>15 else -3)*(slot==13)
            rect(p,foot,25,4,5,1);rect(p,foot,29,6,2,8)
        if slot==15:
            polygon(p,[(18,17),(22,17),(31,24),(30,27),(19,21)],9)
        else:
            rect(p,18,17,5+3*(slot==13),3,9)
        put(slot,p)
    p=canvas(32,32)
    for x,y in ((1,0),(2,1),(2,2),(3,3),(2,4),(3,5)):
        rect(p,x,y,2,1,1)
    rect(p,11,0,2,4,14)
    for row in range(4):rect(p,8+row,3+row,8-2*row,1,13)
    # Tiles in the unused portion of the crack marker bank.
    for x in (16,24):
        rect(p,x,0,8,5,13)
        rect(p,x,2,8,1,4)
    for x in (9,14,19,24):
        rect(p,x,9,2,2,13)
        rect(p,x+1,10,1,1,15)
    rect(p,0,8,8,6,13);rect(p,0,9,8,4,4);rect(p,1,10,5,1,14)
    for x in (0,8,16):
        rect(p,x+3,16,2,7,15);rect(p,x+4,16,1,5,13)
        rect(p,x+2,21,4,2,13)
    put(14,p)
    return b"".join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))


indices = {}


def encode_map(pixels, start=0, palette_index=0):
    words = []
    for y in range(0, 256, 8):
        for x in range(start, start + 256, 8):
            tile = tile_at(pixels, x, y)
            words.append(indices.setdefault(tile, len(indices)) | (palette_index << 10))
    return b"".join(pack("<H", index) for index in words)


# The attorney pitches straight to camera in a little blue-and-gold TV spot.
rect(office,90,52,78,100,7)
polygon(office,[(96,150),(98,123),(115,112),(135,111),(153,120),(163,152)],4)
polygon(office,[(116,113),(136,113),(128,140)],8)
polygon(office,[(123,119),(130,119),(133,138),(129,145),(124,136)],12)
ellipse(office,126,89,16,22,12)
ellipse(office,125,86,15,21,2)
polygon(office,[(109,86),(108,69),(114,63),(132,61),(142,69),(141,76),(134,72),(127,74),(117,71),(114,85)],4)
rect(office,114,82,9,2,5)
rect(office,130,81,8,2,5)
rect(office,117,85,3,2,4)
rect(office,132,84,3,2,4)
rect(office,124,87,3,8,12)
rect(office,120,99,13,2,4)
for x,y in ((101,128),(149,124)):
    ellipse(office,x,y,5,7,2)
    rect(office,x-3,y+2,6,2,12)

# His shoes are still on. The oversized landscape book hides half his torso.
ellipse(bedroom,115,105,6,7,12)
polygon(bedroom,[(108,105),(108,99),(113,96),(120,98),(122,101),(113,101),(111,106)],4)
polygon(bedroom,[(110,110),(118,109),(138,121),(132,129),(111,122)],9)
polygon(bedroom,[(132,120),(151,122),(174,131),(181,131),(183,136),(165,135),(145,130),(131,129)],6)
rect(bedroom,178,129,6,8,4)
polygon(bedroom,[(119,109),(129,110),(138,106),(142,117),(132,122),(123,120)],4)
polygon(bedroom,[(120,110),(128,112),(131,119),(124,118)],7)
polygon(bedroom,[(130,112),(137,108),(140,116),(133,119)],8)
rect(bedroom,123,114,5,2,12)

menu_map = encode_map(menu, palette_index=2)
room_map = encode_map(room)
office_map = encode_map(office, palette_index=3)
bedroom_map = encode_map(bedroom)

assert len(indices) <= 448, "Room tiles overlap the late-strain door map"

room_indices = indices
def house_detail(p,wing):
    # Dress the walls above the obstacle silhouettes, leaving the lanes clear.
    def b(x,y,w,h,c): rect(p,x,y,w,h,c)
    def e(x,y,w,h,c): ellipse(p,x,y,w,h,c)
    def poly(c,*points): polygon(p,points,c)
    if wing==0:
        for x in (3,113,259,369):
            b(x,60,27,50,4)
            b(x+1,61,25,48,6)
            b(x+2,62,23,15,7)
            b(x+2,79,23,29,7)
            b(x+4,71,2,4,14)
            b(x+4,81,2,8,14)
            for dx,dy,c in ((9,65,10),(15,68,13),(10,87,8)):
                b(x+dx,dy,6,6,c)
                b(x+dx+1,dy+1,3,1,4)
        for x in (32,144,288,400):
            b(x,56,73,4,5)
            b(x,57,73,1,13)
            for dx in (10,34,58):
                b(x+dx,67,2,13,8)
            # Copper kettle, knobs and a tiny pot of herbs.
            e(x+61,97,5,5,4)
            e(x+61,97,3,3,2)
            e(x+61,100,7,5,12)
            b(x+55,96,12,2,4)
            b(x+58,98,2,4,8)
            poly(12,(x+56,100),(x+49,96),(x+54,104))
            for dx in (-4,0,4):
                e(x+30+dx,96-abs(dx)//2,3,3,11)
            b(x+26,98,9,7,10)
            b(x+25,98,11,2,9)
    if wing==1:
        for k,x in enumerate((32,144,288,400)):
            b(x+3,59,58,45,7)
            e(x+13+k*7,69,7,7,13)
            e(x+13+k*7,69,5,5,8)
            for dx in range(58):
                y=int(78+7*sin((dx+30*k)/12))
                b(x+3+dx,y,1,104-y,6)
            for dx in (10,22,37,51):
                y=73+(dx+k*3)%15
                b(x+dx,90,2,12,4)
                poly(11,(x+dx,y),(x+dx-7,96),(x+dx+7,96))
                poly(4,(x+dx,y+3),(x+dx+1,96),(x+dx+6,96))
            b(x+30,59,4,45,8)
            b(x+3,82,58,3,8)
            for dx in (-4,59):
                b(x+dx,53,9,46,9)
                b(x+dx+1,55,3,43,10)
                b(x+dx-1,77,11,3,13)
            b(x-8,52,80,3,4)
        for x in (15,119,227,271,375,483):
            b(x-1,75,2,26,11)
            for dx in (-6,6):
                for y in (74,84,94):
                    e(x+dx,y+dx//3,6,3,11)
            b(x-7,97,14,13,12)
            b(x-8,96,16,3,5)
    if wing==2:
        for x in (32,144,288,400):
            b(x-3,53,78,5,5)
            b(x-3,54,78,1,13)
            for y in (60,84):
                for dx in range(8):
                    u=x+4+8*dx
                    b(u,y+4,1,14,1)
                    b(u+2,y+9,2,5,2)
                    b(u+1,y+16,5,1,12)
        # A whole gallery of suspiciously similar portraits.
        for k,x in enumerate((4,108,260,364)):
            b(x,62,24,35,4)
            b(x+1,63,22,33,13)
            b(x+3,65,18,29,9)
            e(x+12,74,6,7,5)
            e(x+13,76,5,6,2)
            b(x+11,74,2,1,1); b(x+15,74,2,1,1)
            b(x+12,79,4,1,5)
            poly(1,(x+4,94),(x+6,84),(x+13,81),(x+19,85),(x+20,94))
            poly(8,(x+9,82),(x+16,82),(x+13,90))
            if k%2:b(x+7,68,14,4,6)
            if k>1:b(x+11,76,6,3,4)
    if wing==3:
        for k,x in enumerate(range(0,512,64)):
            b(x,50,64,2,5)
            for j,dx in enumerate((4,25,45)):
                c=(10,6,8,13,11)[(k+j)%5]
                b(x+dx,52,16,16,7)
                poly(c,(x+dx,54),(x+dx+4,51),(x+dx+12,51),(x+dx+16,54),
                     (x+dx+15,58),(x+dx+13,57),(x+dx+13,67),(x+dx+3,67),
                     (x+dx+3,57),(x+dx+1,58))
                b(x+dx+5,59,6,2,4)
                b(x+dx+5,49,2,5,12)
            for dx in (31,36,41): b(x+dx,75,3,2,14 if dx==31+5*(k%3) else 10)
            for dx in (9,47): b(x+dx,85,5,2,3)
    if wing==4:
        for k,x in enumerate(range(0,512,64)):
            for dx in (3,31,40,59):
                b(x+dx,64,2,10,4)
                b(x+dx,65,1,2,8)
            e(x+24,85,9,9,10)
            e(x+24,85,7,7,4)
            for j in range(6):
                y=85+int(6*sin(j*pi/3+k))
                u=x+24+int(6*cos(j*pi/3+k))
                poly(12,(x+23,84),(x+25,86),(u+1,y),(u-1,y))
            e(x+24,85,3,3,13)
            b(x+4,51,51,2,1)
            b(x+9,48,30,5,6)
            b(x+11,50,26,2,8 if k%3 else 13)
            for dx in (2,8,36,55):
                b(x+dx,100+(dx+k)%9,4,1,5)
    if wing==5:
        for x in (3,115,259,371):
            b(x,62,25,4,4)
            b(x+3,63,18,28,10)
            b(x+4,63,3,28,9)
            b(x+4,84,17,3,8)
            b(x+5,90,14,3,9)
        for x in (32,144,288):
            b(x,98,56,3,8)
            for dx in (5,43):
                b(x+dx,88,6,10,10 if dx==5 else 11)
                b(x+dx+1,85,4,3,14)
                b(x+dx+1,91,4,4,8)
            b(x+23,93,3,11,4)
            b(x+23,92,10,3,8)
            e(x+28,105,22,5,8)
            e(x+28,104,18,3,6)
        b(401,56,44,57,7)
        b(404,59,38,3,4)
        for x in range(405,442,6):
            b(x,62,6,48,8)
            b(x,63,2,46,3)
            b(x+1,57,2,7,12)
        for y in (79,100): b(405,y,38,3,10)

import turbo_cup
for block in range(6):
    cup_scene, barriers=turbo_cup.street(block,canvas,rect,ellipse,polygon)
    courses.append(cup_scene)
    obstacles.append(barriers)
course_maps, course_tiles = [], []
for wing_id,course in enumerate(courses):
    if wing_id<6: house_detail(course,wing_id)
    bank=0 if wing_id<6 else 4
    indices = {}
    course_maps.append(encode_map(course,0,bank) + encode_map(course,256,bank))
    assert len(indices) <= 384, len(indices)
    course_tiles.append(b"".join(tiles_4bpp(tile) for tile in indices))
indices = {}
cafe_map = encode_map(cafe_scene())
cafe_indices = indices
indices = {}
booth_maps = [encode_map(interview_scene(i),palette_index=1) for i in range(3)]
booth_indices = indices
assert len(booth_indices)<=448, 'Booth tiles reach 0x5c00'
indices = {}
espresso_maps = b"".join(encode_map(espresso_scene(step),palette_index=1) for step in range(4))
espresso_indices = indices
assert len(espresso_indices)<=256, len(espresso_indices)
indices = {}
slate_map = encode_map(level_slate())
slate_indices = indices
indices = {}
door_maps = [encode_map(door_scene(expression), palette_index=1) for expression in range(4)]
door_indices = indices
assert max(len(door_indices),len(cafe_indices)) <= 512, "Cafe tiles overlap 0x6000"
indices = {}
mud_maps, mud_sets = [], []
for room_id in range(5):
    indices = {}
    mud_maps.append(encode_map(mud_scene(room_id)))
    assert len(indices)<=512
    mud_sets.append(b"".join(tiles_4bpp(tile) for tile in indices))
indices = {}
# Each round loads its own scenery; all share the checkerboard footlights.
def bout_scene(stage):
    p=baby_arena()
    if stage==1:
        # Open-air night exhibition over the city.
        rect(p,8,40,240,79,1)
        for x in range(9,247,3):
            rect(p,x,43+x*x%33,1,1,8 if x%2 else 7)
        ellipse(p,188,61,15,15,8)
        ellipse(p,192,58,12,12,1)
        for x in range(8,248,12):
            y=71+(x*7)%30
            rect(p,x,y,12,119-y,6)
            rect(p,x+3,y-4,6,4,6)
            for u in (2,6,9):
                for v in range(y+3,116,5):
                    rect(p,x+u,v,2,2,13 if (u+v)%3 else 4)
        for x in range(8,248,20):
            y=88+(x*3)%19
            rect(p,x,y,20,119-y,4)
            for u in (3,7,11,15):
                for v in range(y+3,116,5):
                    rect(p,x+u,v,2,2,7)
        for x in (8,232):
            rect(p,x,51,16,68,4)
            for y in (52,72,92):
                rect(p,x+1,y,14,18,10)
                rect(p,x+2,y,2,18,12)
        for y in (88,101,114):
            rect(p,21,y,214,3,9)
            rect(p,21,y,214,1,10)
    elif stage==2:
        # Three live studio monitors above the jury, a giant jeweled crown at center.
        for x in range(8,248,8):
            rect(p,x,40,8,50,6 if x%16 else 11)
        rect(p,85,43,86,44,4)
        for x in (100,124,148):
            rect(p,x-2,46,12,12,12)
            rect(p,x-1,47,10,10,1)
        for x in (15,176):
            rect(p,x,47,65,40,1)
            rect(p,x+2,49,61,36,12)
            rect(p,x+4,51,57,32,9)
            for y in range(53,82,4): rect(p,x+4,y,57,1,4)
            for dx in range(6,61,5):rect(p,x+dx,48,2,2,8)
            for dx in (14,32,50):
                ellipse(p,x+dx,66,8,8,1)
                ellipse(p,x+dx,66,6,6,10)
                rect(p,x+dx-3,62,3,2,8)
                rect(p,x+dx-3,66,7,1,13)
        polygon(p,[(102,61),(116,70),(128,59),(140,70),(154,61),(149,80),(107,80)],13)
        rect(p,108,77,40,2,12)
        for x in (115,128,141):
            ellipse(p,x,73,3,3,10)
            rect(p,x-1,71,2,2,14)
        for x in range(10,245,8):rect(p,x,87,4,2,13)
        for y in range(123,149):
            for x in range(22,234):
                p[y][x]=6 if p[y][x]==2 else 11
    else:
        rect(p,88,44,80,14,9)
        for x in range(92,168,8):
            ellipse(p,x,51,2,2,13)
            rect(p,x-1,50,2,1,8)
    return p

bout_assets={}
for stage in range(3):
    indices={}
    bout_assets[f'baby_map_{stage}']=encode_map(bout_scene(stage))
    assert len(indices)<=512
    bout_assets[f'baby_tiles_{stage}']=b"".join(tiles_4bpp(tile) for tile in indices)
indices = {}
race_backdrop = focus_scene()
focus_map = bytearray()
for y in range(0,256,8):
    pal = 5 if 40<=y<80 else 6 if 80<=y<176 else 4
    for x in range(0,256,8):
        if pal==5:
            # Reserve a fixed uncompressed strip in VRAM, ordered by column.
            tile_id=x//8*5+(y-40)//8
        else:
            tile=tile_at(race_backdrop,x,y)
            tile_id=160+indices.setdefault(tile,len(indices))
        focus_map.extend(pack("<H",tile_id | pal<<10))
panoramas=b"".join(tiles_4bpp(tile_at(scene,x,y))
                   for scene in (lap_skyline(race_backdrop,i) for i in range(4))
                   for x in range(0,256,8) for y in range(40,80,8))
assert len(panoramas)==20480 and len(indices)+160<=448
# Each 128-byte HDMA table shifts only the road, in three-scanline bands.
# Its curvature also drives the object projection and the lateral force.
road_scroll = bytearray()
for curvature in range(-16,17):
    pan = -(curvature//2)
    table = bytearray((40,0,0,38,pan&255,(pan>>8)&255))
    for depth in range(0,96,3):
        shift = -((((94-depth)**2 >> 7) * curvature) >> 4)
        table.extend((3,shift & 255,(shift >> 8) & 255))
    table.extend((64,0,0,0))
    road_scroll.extend(table.ljust(128,b'\0'))

# Fixed-camera track furniture can go directly into the SNES sprite buffer.
finish_frames=bytearray()
finish_offsets=bytearray()
for depth in range(85):
    finish_offsets.extend(pack("<H",len(finish_frames)))
    y=82+depth
    half=7+(y-78)*6//5
    for x,flip in ((128-half-7,True),(128+half,False)):
        outer=x+(-8 if flip else 8)
        if depth<18: flag=[(x,y-8,241)]
        elif depth<40: flag=[(x,y-16,215),(x,y-8,240)]
        else: flag=[(x,y-32,208),(outer,y-32,209),(x,y-24,210),
                   (outer,y-24,211),(x,y-16,213),(x,y-8,214)]
        for px,py,tile in flag:
            finish_frames.extend((px,py,tile,0x6a if flip else 0x2a))
    paint=242 if depth<18 else 243 if depth<40 else 244
    left=128-((half-2)&~3)
    right=256-left
    for x in range(left,right,8):
        if depth>=30 and x in (left+((half//2)&~7),right-8-((half//2)&~7)): continue
        finish_frames.extend((x,y-8,paint,0x2a))
finish_offsets.extend(pack("<H",len(finish_frames)))

marker_geometry=bytearray()
for mark in range(256):
    depth=mark*mark>>10
    depth+=depth>>1
    marker_geometry.extend((depth,225 if depth<20 else 226 if depth<48 else 140,
        (38*(depth+8)+63)//64,38*(depth+8)//64,
        (86*(depth+8)+63)//64,86*(depth+8)//64,
        227 if depth<24 else 141,0))
# Signed bend strength for each course position, including entry and exit ramps.
course_curve=bytearray(5120)
for first,last,peak in ((500,1420,-10),(1910,2350,11),(2350,2800,-12),
                        (3110,3780,16),(4200,4610,-8)):
    for road in range(first,last):
        ramp=min(128,road-first,last-road)
        course_curve[road]=int(peak*ramp/128)&255
curve_sections={}
curve_index=bytearray()
for offset in range(0,len(course_curve),32):
    section=bytes(course_curve[offset:offset+32])
    curve_index.append(curve_sections.setdefault(section,len(curve_sections)))
curve_offsets=bytes(((((94-depth)**2>>7)*curve)>>4)&255
                    for curve in range(-16,17) for depth in range(128))

focus_indices = indices
indices = {}
house_close_map=b"".join(encode_map(house_cutaway(m),palette_index=6) for m in range(4))
portraits = indices.copy()
nacho_map = encode_map(nacho_scene(),palette_index=6)
first_order = indices
indices = portraits
second_platter=encode_map(nacho_scene(True),palette_index=6)
assert max(len(first_order),len(indices))<=384, (len(first_order),len(indices))
nacho_indices = indices
assert len(focus_indices) <= 448 and len(nacho_indices) <= 448, "New scene tiles overlap a map"

with Path("obstacles.h").open("w") as header:
    header.write("static const struct Obstacle obstacles[][4] = {\n")
    for wing in obstacles:
        header.write("    {" + ", ".join("{" + ", ".join(map(str, o)) + "}" for o in wing) + "},\n")
    header.write("};\n")

def runner_frame(character, pose):
    pixels = canvas(32, 32)
    lean = pose in (1, 2)
    lean_offset = 2 if lean else 0
    shoulder = 11 if character == 2 else 12

    def shape(color, *points, offset=0):
        polygon(pixels, [(x + offset, y) for x, y in points], color)

    # Shoes and trouser legs follow different silhouettes in each pose.
    legs = [
        (((13, 19), (17, 20), (15, 28), (11, 29)),
         ((16, 19), (21, 19), (21, 29), (17, 29))),
        (((13, 19), (18, 21), (12, 26), (6, 29), (4, 27)),
         ((17, 18), (21, 18), (23, 23), (26, 29), (22, 30), (19, 25))),
        (((12, 18), (17, 19), (15, 24), (9, 26), (6, 23), (11, 21)),
         ((16, 19), (21, 18), (25, 22), (25, 26), (21, 27), (20, 23))),
        (((13, 19), (17, 20), (14, 29), (9, 29)),
         ((17, 19), (21, 19), (23, 29), (18, 29))),
    ]
    shoes = [((10, 28), (17, 28)), ((4, 27), (22, 28)),
             ((6, 23), (21, 25)), ((8, 28), (18, 28))]
    far_leg, near_leg = legs[pose]
    shape(8, *far_leg)
    shape(5, *near_leg)
    for x, y in shoes[pose]:
        rect(pixels, x, y + 1, 7, 2, 1)
        rect(pixels, x + 4, y + 1, 3, 1, 14)

    if pose == 3:
        shape(10, (13, 13), (8, 11), (6, 6), (9, 5), (12, 9), (16, 10))
        shape(6, (6, 7), (4, 4), (5, 2), (8, 2), (10, 5), (8, 7))
    elif lean:
        shape(10, (14, 11), (10, 12), (8, 15), (4, 14), (3, 17), (10, 18), (15, 15))
        shape(6, (3, 14), (6, 14), (7, 17), (5, 19), (2, 17))
    else:
        shape(10, (13, 11), (10, 13), (9, 19), (12, 21), (14, 16))
        rect(pixels, 9, 19, 3, 3, 6)

    shape(10, (shoulder, 11), (17 + lean_offset, 9), (22 + lean_offset, 13),
          (21, 20), (17, 22), (12, 20))
    shape(3, (shoulder + 2, 12), (17 + lean_offset, 10), (21 + lean_offset, 13),
          (20, 19), (14, 20), (13, 16))
    if character == 0:
        shape(4, (13, 15), (22, 14), (21, 16), (13, 17))
        shape(4, (13, 18), (21, 17), (20, 18), (13, 19))
    else:
        rect(pixels, 17 + lean_offset, 13, 3, 2, 4)
        rect(pixels, 17 + lean_offset, 14, 2, 1, 14)
    shape(9, (15 + lean_offset, 7), (20 + lean_offset, 7), (20 + lean_offset, 10),
          (17 + lean_offset, 12), (15 + lean_offset, 10))

    if pose == 3:
        shape(3, (19, 11), (22, 10), (24, 6), (27, 7), (25, 12), (22, 15), (19, 14))
        shape(6, (24, 7), (24, 3), (27, 2), (29, 4), (28, 7))
    elif pose == 2:
        shape(3, (19, 12), (23, 12), (25, 10), (27, 8), (29, 10),
              (27, 14), (23, 17), (19, 16))
        shape(6, (26, 9), (27, 6), (30, 6), (31, 8), (29, 11))
    elif lean:
        shape(3, (19, 12), (23, 13), (22, 16), (27, 15), (28, 18), (21, 20), (18, 17))
        shape(6, (26, 15), (29, 14), (31, 16), (30, 18), (27, 19))
    else:
        shape(3, (19, 12), (22, 12), (24, 16), (23, 20), (20, 20), (20, 16))
        rect(pixels, 20, 20, 4, 3, 6)

    # Profile, cheek and ear. Hair, cap, and facial hair distinguish the cast.
    shape(9, (14, 3), (18, 2), (22, 3), (23, 5), (25, 7), (23, 8),
          (22, 10), (19, 11), (16, 9), (14, 7), offset=lean_offset)
    shape(2, (16, 4), (21, 3), (23, 5), (24, 7), (22, 7),
          (22, 9), (19, 9), (17, 7), offset=lean_offset)
    rect(pixels, 16 + lean_offset, 6, 2, 2, 2)
    rect(pixels, 21 + lean_offset, 5, 2, 1, 1)
    if character == 0:
        shape(7, (13, 4), (13, 2), (17, 0), (22, 1), (24, 3),
              (19, 4), (17, 5), (15, 7), (14, 6), offset=lean_offset)
        rect(pixels, 16 + lean_offset, 2, 5, 1, 13)
    elif character == 1:
        shape(7, (13, 5), (13, 3), (15, 1), (20, 1), (23, 3),
              (23, 4), (27, 4), (27, 5), offset=lean_offset)
        rect(pixels, 16 + lean_offset, 2, 5, 1, 13)
    else:
        shape(7, (14, 4), (15, 2), (18, 1), (22, 2), (23, 4),
              (19, 3), (17, 4), (15, 7), (14, 6), offset=lean_offset)
        rect(pixels, 20 + lean_offset, 7, 4, 1, 7)
        rect(pixels, 19 + lean_offset, 8, 3, 1, 7)
    return pixels


# OBJ tiles have a 16-tile row stride. A row of four 32x32 frames
# occupies 64 tiles, with the 8x8 shadow immediately after the cast.
runner_sheet = canvas(128, 128)
for character in range(3):
    for pose in range(4):
        sprite = runner_frame(character, pose)
        for i, row in enumerate(sprite):
            runner_sheet[character * 32 + i][pose * 32:(pose + 1) * 32] = row
# OBJ 384-511. A tucked passing foot and opposite contact pose for each runner.
run_extra=canvas(128,64)
for actor in range(3):
    for phase in range(2):
        p=runner_frame(actor,1)
        rect(p,0,20,32,12,0)
        if phase==0:
            polygon(p,[(12,20),(17,20),(15,26),(9,26),(9,23)],8)
            polygon(p,[(16,20),(21,20),(20,24),(18,30),(14,29)],5)
            rect(p,6,23,6,2,1)
            rect(p,14,29,7,2,1)
            rect(p,18,29,3,1,14)
        else:
            polygon(p,[(12,20),(20,20),(25,28),(21,28),(17,23),(10,29),(5,27)],5)
            rect(p,5,27,6,2,1)
            rect(p,21,28,7,2,1)
            rect(p,25,28,3,1,14)
            polygon(p,[(12,12),(16,12),(12,18),(8,20),(4,18),(5,15),(9,16)],3)
        n=actor*2+phase
        x=n%4*32
        for y,row in enumerate(p):
            run_extra[n//4*32+y][x:x+32]=row

# Keep the feet on the same baseline as the 32-pixel cast.
mud_runner = canvas(128, 96)
for pose in range(4):
    sprite = runner_frame(0, pose)
    for y in range(24):
        for x in range(24):
            mud_runner[8+y][pose*32+4+x] = sprite[y*32//24][x*32//24]
# A curled tip, stacked swirls, white eyes and a grin in sixteen pixels.
mudpie = (
    "........1.......",
    ".......131......",
    ".......1331.....",
    ".....1134321....",
    "....134443321...",
    "....123333321...",
    "...13322222321..",
    "..1344ee33ee321.",
    "..1333e133e1321.",
    ".13333ee33ee3221",
    "1344333333333321",
    "133332eeee233321",
    "1333332ee2333221",
    ".12333322333221.",
    "..122222222221..",
    "...1111111111...",
)
for y, row in enumerate(mudpie):
    for x, pixel in enumerate(row):
        if pixel != ".":
            mud_runner[32 + y][x] = int(pixel, 16)
# Two speed streaks trail behind the leading edge of every pie.
rect(mud_runner, 0, 36, 3, 1, 14)
rect(mud_runner, 0, 38, 2, 1, 14)
# A rolling wave from the base to the curled tip, plus a blink on impact.
for pose,(height,lean) in enumerate(((13,-2),(17,1),(19,3),(16,1))):
    left=pose*32
    for y in range(height):
        original=mudpie[y*16//height]
        shift=lean*(height-y)//height
        for x,c in enumerate(original):
            if c!='.' and 0<=x+shift<16:
                mud_runner[80-height+y][left+x+shift]=int(c,16)
    if pose==0:
        rect(mud_runner,left+2,73,10,2,3)
        for x in (4,8):rect(mud_runner,left+x,74,2,1,14)
    rect(mud_runner,left,69+pose,3,1,14)
    rect(mud_runner,left+1,72+pose,2,1,14)
# Left-facing profile with a bob, rolled sleeves, belted trousers and loafers.
# Each piece is positioned relative to the same planted feet in all three poses.
def wife_frame(pose):
    sprite = canvas(32, 32)

    def stamp(x, y, rows):
        for dy, row in enumerate(rows):
            for dx, color in enumerate(row):
                if color != ".":
                    sprite[y + dy][x + dx] = int(color, 16)

    stamp(10, 16, (
        "....8888888.", "...889998888", "...899999a88", "...8999a9988",
        "...899a89998", "..89998.8998", "..8998..8998", "..8998..8998",
        ".8998...8998", ".8998...8998", ".898....8998", ".898.....898",
        ".222.....222", "1111....1111", "1aa1....1aa1",
    ))
    stamp(11, 10, (
        ".....3333...", "....447773..", "...bcd77dcb.", "..bcdeeecdc1",
        "..bcde6ecdc1", "..bcceeecdc1", "..bcde6ecdc1", "...cdeeedcc1",
        "...bbdefdbb.", "...88868888.",
    ))
    stamp(11, 0, (
        ".....11111..", "...11222331.", "..1222333321", "..1233343221",
        "..2335544321", "..1556554231", "..5145544231", ".45555544221",
        "..4545547221", "..3555443221", "...344433221", ".....44..221",
        ".........11.",
    ))
    # One arm rests at her hip. The other opens toward the player, then lifts.
    stamp(19, 13, ("cc1", "dc1", "bb1", "441", "451", "45.", "34."))
    if pose == 0:
        stamp(5, 14, (".........bc", "........bdc", ".......4ebb", "......4544.",
                      "..5455544..", ".455444....", "...33......"))
    elif pose == 1:
        stamp(6, 13, (".........bc", "........bdc", ".ffff..4ebb", "..faff4544.",
                      "...ff5544..", "...3444...."))
    else:
        stamp(9, 8, (".fff......", "..faf.....", "...ff.....", "..455.....",
                     "..4455....", "...4455.bc", "....445bdc", ".....4debc",
                     "......bbb."))
    return sprite


for pose in range(3):
    sprite = wife_frame(pose)
    left = (pose + 1) * 32
    for y, row in enumerate(sprite):
        mud_runner[32 + y][left:left + 32] = row
# An industrial rubber glove, cuff and highlights, with a green landing target.
for y,row in enumerate((
    ".....11.11.11...", "....1611611611..", "....16116116161.", "....16116116161.",
    "....16116116161.", ".11.16666666661.", "166116666666661.", "166616666666661.",
    ".16666666666661.", "..166666666661..", "...16666666661..", "....166666661...",
    "....111111111...", "....166666661...", "....111111111...")):
    for x,c in enumerate(row):
        if c!='.':runner_sheet[104+y][40+x]=int(c)
for dx in range(3):
    rect(runner_sheet,37+dx,123+dx,3,1,11)
    rect(runner_sheet,56-dx,123+dx,3,1,11)
rect(runner_sheet,42,126,12,1,11)

rect(runner_sheet, 2, 97, 4, 1, 1)
rect(runner_sheet, 0, 98, 8, 2, 1)
rect(runner_sheet, 2, 100, 4, 1, 1)
rect(runner_sheet, 17, 97, 5, 6, 14)
rect(runner_sheet, 18, 99, 3, 1, 5)
rect(runner_sheet, 18, 101, 3, 1, 5)

# Heel dust (232-235), washing-machine tumble (236-239), leaky pipes (248-251).
for j in range(4):
    x=64+j*8
    ellipse(runner_sheet,x+4,117-j,min(3,1+j),1+j//2,14)
    rect(runner_sheet,x+1,117-j,3,1,15)
    rect(runner_sheet,x+6,118-j,2,1,15)
    if j==3:
        rect(runner_sheet,x+2,113,4,4,0)
    dx,dy=((2,0),(0,2),(-2,0),(0,-2))[j]
    ellipse(runner_sheet,x+36+dx,116+dy,1,1,15)
    ellipse(runner_sheet,x+36-dx,116-dy,1,1,4)
    if j<3:
        rect(runner_sheet,x+3,120,2,4,10)
        ellipse(runner_sheet,x+4,125,2,2,10)
        rect(runner_sheet,x+3,124,1,2,15)
    else:
        rect(runner_sheet,x,123,2,2,15)
        rect(runner_sheet,x+6,123,2,2,15)
        rect(runner_sheet,x+2,126,4,1,15)


# Heads, bodies and mittens are separate 32-pixel objects so each pose can
# change silhouette while keeping both full-size contestants in sprite VRAM.
fight_sheet = canvas(128, 128)

def fight_part(index, pixels):
    x, y = index % 4 * 32, index // 4 * 32
    for dy, row in enumerate(pixels):
        fight_sheet[y + dy][x:x + 32] = row

# Each contestant has a 16-colour ramp. Index roles stay consistent across
# heads, clothes and arms: ink, skin/light/shadow, hair, cloth and leather.
fight_colors = [
    ["000000","31283a","efb491","ffe0b4","c98269","a45d55","764433","b77a4e",
     "253e62","376a91","70aec1","a64f37","df8b50","ffc379","fff0d6","cd8390"],
    ["000000","352435","d99876","ffd19d","ac6959","864941","59313b","ad634b",
     "42355d","765080","ba85aa","973e64","dc6786","ffa7a7","fff1c9","ce7770"],
    ["000000","271f30","e1a378","ffd6a0","ba785c","8b5148","47303a","8c5848",
     "263546","43515a","86929a","842e40","bd4049","ff8062","f8dfb1","d6886e"],
]
def pageant_face(fighter, stunned):
    f = canvas(32, 32)
    # A three-quarter head. The jaw breaks the contour on Jarvis's far side.
    chin = 29 if fighter != 2 else 27
    crown = (5, 4, 7)[fighter]
    polygon(f, [(2,12),(5,crown),(12,2),(21,2),(27,6),(29,13),(29,18),
                (31,20),(30,24),(27,25),(27 if fighter!=2 else 29,chin),
                (21,31),(12,30),(7,26),(3,22)], 1)
    polygon(f, [(3,13),(7,crown+1),(14,3),(21,3),(27,8),(28,16),
                (30,21),(27,25),(26,chin),(19,30),(11,28),(5,23)],4)
    polygon(f, [(6,12),(10,6),(17,4),(23,5),(27,10),(27,16),
                (29,20),(26,23),(25,26),(20,28),(13,26),(11,22),(7,20)],2)
    ellipse(f, 20, 10, 6, 3, 3)
    ellipse(f, 14, 22, 4, 2, 15)
    ellipse(f, 5, 18, 4, 5, 5)
    ellipse(f, 5, 17, 3, 4, 2)
    rect(f, 4,17,2,2,4)
    if fighter == 0:  # A quilted bonnet and pleated lace framing the face.
        polygon(f, [(1,15),(2,7),(8,2),(16,0),(23,1),(26,5),(18,6),(11,11),(7,17)],8)
        polygon(f, [(3,12),(4,7),(10,3),(17,1),(23,2),(16,5),(9,11)],10)
        for x,y in [(5,8),(9,5),(13,3),(8,9),(13,6)]:
            rect(f,x,y,2,1,14)
        for x,y in [(7,15),(9,12),(12,9),(15,7),(19,5),(23,4)]:
            ellipse(f,x,y,2,2,14)
            rect(f,x-1,y+1,2,1,10)
        rect(f,7,21,2,5,10)
    elif fighter == 1:  # Side-parted curls and a folded raspberry bow.
        for x,y,r in [(5,11,4),(8,7,4),(12,5,4),(17,4,3),(21,5,3)]:
            ellipse(f,x,y,r,r,6)
            rect(f,x-1,y-2,3,1,7)
        polygon(f,[(1,2),(9,5),(14,0),(16,1),(15,9),(9,7),(2,10)],11)
        polygon(f,[(2,3),(8,5),(3,7)],13)
        rect(f,10,3,3,4,12)
        rect(f,8,5,2,3,14)
    else:  # Tied headband and a heavy brow over a square, underbiting jaw.
        polygon(f,[(1,11),(3,7),(9,4),(20,4),(27,7),(28,11),(17,9),(6,12)],11)
        polygon(f,[(3,8),(13,5),(23,6),(26,8),(13,7),(3,10)],12)
        rect(f,16,6,7,1,13)
        polygon(f,[(5,10),(2,12),(0,20),(4,17),(7,11)],11)
        rect(f,15,13,4,1,6)
        rect(f,18,14,3,1,6)
    for x in (15,24):
        y = 16 if fighter != 1 else 15
        if stunned:
            rect(f,x,y+1,4,1,6)
            rect(f,x+2,y,2,1,6)
        else:
            rect(f,x,y-1,4,1,7 if fighter != 2 else 1)
            rect(f,x,y,4,3,14)
            rect(f,x+2,y,2,3,1)
            rect(f,x+2,y,1,1,3)
    rect(f,22,19,3,2,3)
    rect(f,22,21,4,1,5)
    if stunned:
        ellipse(f,21,26,3,3,1)
        rect(f,20,27,3,1,15)
    elif fighter == 2:
        polygon(f,[(16,25),(24,23),(28,23),(27,26),(21,28),(16,27)],5)
        rect(f,19,25,7,1,14)
        rect(f,20,28,5,1,3)
    else:
        rect(f,18,25,6,1,5)
        rect(f,24,24,2,1,5)
        rect(f,20,27,3,1,3)
    return f

def pageant_body(fighter, step):
    body = canvas(32,32)
    for x,y in ((9-step*3,27-step*2),(22+step*2,27)):
        ellipse(body,x,y-4,4,6,5)
        ellipse(body,x+1,y-5,3,4,2)
        rect(body,x-3,y-2,7,3,14)
        ellipse(body,x+1,y+1,6,3,1)
        ellipse(body,x+2,y,5,2,8)
        rect(body,x+2,y-1,3,1,10)
    ellipse(body,15,13,14,13,1)
    ellipse(body,15,13,13,12,8)
    ellipse(body,16,12,11,10,9)
    ellipse(body,17,18,9,5,10)
    if fighter == 0:  # Sailor collar, neckerchief and double-breasted buttons.
        polygon(body,[(3,5),(8,2),(16,7),(23,2),(28,5),(18,14),(13,13)],14)
        polygon(body,[(6,5),(15,10),(24,4),(22,7),(15,13)],10)
        polygon(body,[(14,9),(18,9),(19,16),(16,14),(14,17)],12)
        for y in (14,18):
            for x in (9,23): rect(body,x,y,2,2,13)
    elif fighter == 1:  # Pageant sash, rosette and a scalloped skirt.
        polygon(body,[(21,2),(27,5),(10,20),(4,18)],11)
        polygon(body,[(21,3),(24,4),(8,19),(6,18)],13)
        for x in range(5,27,4):
            ellipse(body,x,21,3,2,10)
            rect(body,x,21,2,1,14)
        ellipse(body,23,7,3,3,12)
        rect(body,22,6,2,2,14)
    else:  # Cut-off vest, open lapels and a studded belt.
        polygon(body,[(10,2),(21,2),(16,17)],2)
        polygon(body,[(6,2),(11,2),(15,15),(7,8),(10,7)],10)
        polygon(body,[(22,2),(26,4),(21,8),(23,9),(16,16)],10)
        rect(body,5,17,22,3,1)
        for x in (7,11,21,25): rect(body,x,18,1,1,14)
        rect(body,14,17,5,3,13)
        rect(body,15,18,3,1,8)
    return body

for fighter in range(3):
    for stunned in range(2):
        fight_part(fighter + 3 * stunned, pageant_face(fighter, stunned))

def padded_mitt(pixels,x,y):
    ellipse(pixels,x,y,8,7,1)
    ellipse(pixels,x,y,7,6,11)
    ellipse(pixels,x+1,y-1,6,4,12)
    rect(pixels,x-2,y-4,5,1,13)
    rect(pixels,x+3,y-3,2,1,13)
    ellipse(pixels,x-3,y+3,3,2,11)
    rect(pixels,x-5,y+2,3,1,12)

mitt = canvas(32,32)
ellipse(mitt,11,18,8,5,1)
ellipse(mitt,12,17,8,4,4)
rect(mitt,6,15,7,3,2)
polygon(mitt,[(12,12),(17,12),(19,20),(14,23),(11,20)],8)
rect(mitt,13,14,2,5,14)
padded_mitt(mitt,21,15)
fight_part(6,mitt)

raised = canvas(32,32)
polygon(raised,[(10,6),(18,5),(25,29),(17,32),(12,20)],1)
polygon(raised,[(12,8),(17,8),(23,28),(18,30)],4)
polygon(raised,[(14,12),(17,12),(21,25),(18,27)],2)
rect(raised,12,14,7,3,8)
rect(raised,13,15,5,1,14)
padded_mitt(raised,13,8)
fight_part(7,raised)

def suit_up(left, right):
    for side,fighter in enumerate((left,right)):
        slot = 8 + 3 * side
        body = pageant_body(fighter,0)
        fight_part(slot,body)
        fight_part(slot+1,pageant_body(fighter,1))
        crouch = canvas(32,32)
        for y in range(21):
            crouch[y] = body[y*32//21][:]
        fight_part(slot+2,crouch)

def fight_tiles(top):
    return b"".join(tiles_4bpp(tile_at(fight_sheet,x,y))
                    for y in range(top,128,8) for x in range(0,128,8))

# The last frame's top row holds hit, guard, warning, and swing sprites.
polygon(fight_sheet, [(96, 100), (99, 99), (100, 96), (101, 99), (104, 100),
                      (101, 101), (100, 104), (99, 101)], 14)
polygon(fight_sheet, [(105, 97), (111, 97), (111, 101), (108, 104), (105, 101)], 4)
rect(fight_sheet, 115, 96, 2, 5, 6)
rect(fight_sheet, 115, 102, 2, 2, 14)
polygon(fight_sheet, [(120, 101), (126, 96), (128, 96), (126, 98),
                      (124, 101), (121, 103)], 14)

# Three judge indicators and the victory crown share this pair of cells.
for k,fill in enumerate((8,13)):
    for y,row in enumerate(("...xx...","x..xx..x","xxxxxxxx",".xxxxxx.",".xxxxxx.",".oooooo.",".xxxxxx.","........")):
        for x,c in enumerate(row):
            if c!='.':fight_sheet[104+y][96+8*k+x]=fill if c=='x' else (11 if k else 1)
    if k:rect(fight_sheet,107,3+104,2,1,14)

# Flashbulbs and tumbling foil streamers, 236-239 and 252-255.
for i in range(4):
    x=96+i*8
    rect(fight_sheet,x+3-i,115,2+2*i,2,14)
    rect(fight_sheet,x+3,115-i,2,2+2*i,14)
    rect(fight_sheet,x+2,114,4,4,13)
    rect(fight_sheet,x+3,115,2,2,14)
    rect(fight_sheet,x+2,122+i,4,2,10 if i%2 else 13)
    rect(fight_sheet,x+2+i,122,1,4,14)

# Only the costume half of OBJ VRAM changes when a contestant is selected.
suit_up(0,1)
selection_sprites = fight_tiles(0)
suit_up(0,2)
porkins_bout = fight_tiles(64)
suit_up(1,2)
taffy_bout = fight_tiles(64)

bonus_icons = canvas(48, 8)
polygon(bonus_icons, [(0, 1), (8, 1), (4, 7)], 14)
rect(bonus_icons, 8, 2, 8, 4, 4)
rect(bonus_icons, 9, 3, 6, 2, 14)
polygon(bonus_icons, [(16, 6), (24, 6), (20, 0)], 6)
rect(bonus_icons, 19, 4, 2, 1, 3)
rect(bonus_icons, 26, 0, 2, 8, 14)
rect(bonus_icons, 25, 0, 5, 2, 14)
ellipse(bonus_icons, 36, 4, 3, 2, 14)
rect(bonus_icons, 36, 3, 2, 3, 1)
rect(bonus_icons, 42, 4, 5, 1, 1)

room_colors = [
    (0, 0, 0), (19, 21, 38), (186, 168, 128), (172, 150, 116),
    (64, 42, 55), (122, 79, 74), (59, 117, 133), (94, 160, 163),
    (243, 230, 182), (91, 48, 80), (151, 74, 98), (49, 118, 109),
    (207, 143, 79), (249, 195, 89), (255, 255, 255), (0, 0, 0),
]
obj_colors = bytearray()
for shirt, trim, hands, hair, pants, shirt_shadow, skin, skin_shadow in [
    ((60, 109, 149), (141, 186, 201), (218, 150, 109), (73, 45, 33),
     (71, 90, 106), (38, 66, 100), (242, 184, 136), (181, 112, 83)),
    ((114, 124, 128), (190, 199, 192), (237, 186, 61), (44, 57, 67),
     (76, 81, 77), (75, 83, 87), (230, 171, 126), (162, 99, 72)),
    ((117, 113, 115), (191, 180, 175), (224, 161, 45), (65, 43, 35),
     (69, 74, 84), (81, 73, 82), (215, 151, 114), (146, 85, 65)),
]:
    obj_colors.extend(palette([
        (0, 0, 0), (35, 29, 38), skin, shirt, trim, pants, hands, hair,
        (48, 46, 54), skin_shadow, shirt_shadow, (0, 0, 0), (0, 0, 0),
        tuple(min(channel + 29, 255) for channel in hair), (162, 143, 116), (0, 0, 0),
    ]))

with Path("mud_ladders.h").open("w") as header:
    header.write("static const u8 mudLadders[][2] = {\n")
    for low, high in mud_ladders:
        header.write(f"    {{{low}, {high}}},\n")
    header.write("};\n")
    header.write("static const u8 giftCenters[][3] = {\n")
    for centers in gift_centers:
        header.write("    {" + ", ".join(map(str, centers)) + "},\n")
    header.write("};\n")


def sound_brr(notes):
    """Synthesize short 8 kHz cues into unfiltered SNES BRR blocks."""
    samples = []
    for frequency, duration, sweep, grit in notes:
        count = round(8000 * duration / 16) * 16
        phase = 0
        for i in range(count):
            t = i / count
            phase += 2 * pi * frequency * (1 + sweep * t) / 8000
            envelope = min(1, i / 20) * (1 - t) ** 0.8
            wave = sin(phase) + grit * sin(phase * 2.83)
            samples.append(max(-7, min(7, round(6 * envelope * wave))))
    data = bytearray()
    for i in range(0, len(samples), 16):
        data.append(0xb0 | (i + 16 == len(samples)))
        for j in range(i, i + 16, 2):
            data.append((samples[j] & 15) << 4 | (samples[j + 1] & 15))
    return data


assets = {
    "snd_glove": sound_brr([(312, 0.04, 0.8, 0.18), (624, 0.055, 0.15, 0.1), (935, 0.09, 0.03, 0.12)]),
    "snd_steam": sound_brr([(116, 0.055, 0.6, 1.1), (171, 0.045, 0.6, 1.3), (286, 0.08, 0.5, 0.65)]),
    "snd_flush": sound_brr([(304, 0.06, -0.4, 0.75), (170, 0.09, -0.52, 1.15), (94, 0.1, -0.42, 0.85)]),
    "snd_bell": sound_brr([(1050, 0.035, -0.06, 0.4), (790, 0.18, -0.02, 0.25)]),
    "snd_rev": sound_brr([(87, 0.09, 1.5, 0.75), (134, 0.115, 1.3, 0.5)]),
    "snd_menu": sound_brr([(480, 0.045, 0.25, 0.1)]),
    "snd_jump": sound_brr([(315, 0.105, 1.4, 0.2)]),
    "snd_pull": sound_brr([(145, 0.055, -0.3, 0.45)]),
    "snd_crack": sound_brr([(110, 0.13, -0.4, 0.8)]),
    "snd_hit": sound_brr([(250, 0.19, -0.68, 0.55)]),
    "snd_step": sound_brr([(440, 0.075, 0, 0.1), (660, 0.095, 0, 0.12)]),
    "snd_win": sound_brr([(523, 0.085, 0, 0.1), (659, 0.085, 0, 0.1), (784, 0.19, 0, 0.1)]),
    "focus_tiles": b"".join(tiles_4bpp(tile) for tile in focus_indices),
    "focus_map": focus_map,
    "gp_panoramas": panoramas,
    "gp_scroll": road_scroll,
    "gp_curve_offsets": curve_offsets,
    "gp_course_curve": b"".join(curve_sections),
    "gp_curve_index": curve_index,
    "gp_markers": marker_geometry,
    "gp_finish_offsets": finish_offsets,
    "gp_finish_frames": finish_frames,
    "gp_sprites": race_sheet(),
    "gp_motion": race_sheet(motion=True),
    "gp_skies": b"".join(palette([tuple(bytes.fromhex(c)) for c in ramp.split()])
        for ramp in (
            "000000 1d3245 5496bb 79b6cc a6d1d0 344c50 509477 33455b 7093aa 527c91 305b62 b39e87 b3cccf e1e6d5 ffe6a3 c06748",
            "000000 293449 db8c74 e6aa83 f5c79b 514954 698769 514457 a28798 827587 495967 c59b76 e1bba4 f9d6b3 fff0aa b75649",
            "000000 19283e 666f9b 8b8cac bab0bc 344358 587775 313950 787e9e 596681 334e59 a39288 b7b4c4 e1cacf ffd494 a45e67",
            "000000 101a36 151631 252750 4b4373 263851 344959 1b203d 403961 30365e 242842 d87d58 fccd75 646593 fcf4cd f14d59")),
    "gp_kerbs": b"".join(palette([tuple(bytes.fromhex(ramp[(i-phase)%4])) for i in range(4)])
        for ramp in (("cf4943","b63840","fff0ce","d7dbe0"),("bb4554","9f3444","ffe6ad","a3afd3"))
        for phase in range(4)),
    "gp_night": palette([tuple(bytes.fromhex(c)) for c in
        "000000 171526 47527e 868abc 674661 38496c 203949 293d50 2a3049 363f5a 474765 c54c49 ff6c53 ffc063 f5e5be f5e5be".split()]),
    "gp_verge": palette([tuple(bytes.fromhex(c)) for c in
        "000000 27313d 627d84 9eafb3 bcac89 627f58 507e61 5a8968 414858 454c5c 464d5a b76049 e87b58 f0c76c e2dbb7 e2dbb7".split()]),
    "traffic_paint": palette([(188,96,32),(252,183,84)]),
    "gp_prototype": palette([tuple(bytes.fromhex(c)) for c in
        "000000 171627 45849c b5edf0 797483 263c58 264d48 599872 473746 615d78 91bac8 943144 e84947 ffaf52 fff0c6 ff7960".split()]),
    "gp_colors": palette([tuple(bytes.fromhex(c)) for c in
        ("000000","202233","61a4b9","badad2","7c899e","3b5369","457052","8cac69",
         "514b58","50779f","aec1c9","993d48","ed6458","ffd56d","f5edcd","ca9579")]),
    "nacho_tiles": b"".join(tiles_4bpp(tile) for tile in first_order),
    "refill_tiles": b"".join(tiles_4bpp(tile) for tile in nacho_indices),
    "nacho_map": nacho_map,
    "house_sprites": house_sprites(),
    "house_close_map": house_close_map,
    "second_platter": second_platter,
    "house_colors": palette([tuple(bytes.fromhex(c)) for c in
        "000000 221b28 318895 b9e6dc 57352f 48617a 63a752 522b36 ad724a e4ab86 aac4c4 783d43 da5247 f6c367 f9edc9 eb9235".split()]),
    "bonus_icons": b"".join(tiles_4bpp(tile_at(bonus_icons, x, 0)) for x in range(0, 48, 8)),
    "room_tiles": b"".join(tiles_4bpp(tile) for tile in room_indices),
    "room_map": room_map,
    "menu_map": menu_map,
    "wife_palette": palette([
        (0,0,0), (46,32,38), (83,48,42), (126,74,54),
        (189,116,86), (240,169,126), (255,209,161), (237,184,76),
        (40,53,71), (59,78,99), (91,111,126), (98,40,61),
        (152,60,81), (192,85,100), (226,140,141), (255,248,223),
    ]),
    "mud_palette": palette([(0,0,0), (40,22,17), (74,38,23), (112,61,33), (161,98,53)] + [(64,74,92)] + [(0,0,0)]*8 + [(255,250,225),(0,0,0)]),
    "espresso_tiles": b"".join(tiles_4bpp(t) for t in espresso_indices),
    "espresso_maps": espresso_maps,
    "cafe_cup": tiles_4bpp([[int(c,16) for c in row] for row in ("00000000","0eeee000","01ddd100","0eeeeee0","0eeee0e0","00eee000","00000000","00000000")]) +
        tiles_4bpp([[int(c,16) for c in row] for row in ("16666661","11666611","01166110","00111100","00011000","00011000","00011000","00011000")]),
    "mud_runner": b"".join(tiles_4bpp(tile_at(mud_runner, x, y)) for y in range(0, len(mud_runner), 8) for x in range(0, 128, 8)),
    "cafe_map": cafe_map, "cafe_seated": booth_maps[0],
    "booth_pass": booth_maps[1], "booth_fail": booth_maps[2],
    "booth_tiles": b"".join(tiles_4bpp(t) for t in booth_indices),
    "cafe_tiles": b"".join(tiles_4bpp(t) for t in cafe_indices),
    "slate_map": slate_map, "slate_tiles": b"".join(tiles_4bpp(t) for t in slate_indices),
    **{"mud_deck"+str(i): data for i,data in enumerate(mud_sets)},
    "mud_room_one": mud_maps[0],
    "mud_room_two": mud_maps[1],
    "mud_room_three": mud_maps[2],
    "mud_room_four": mud_maps[3],
    "mud_room_five": mud_maps[4],
    **bout_assets,
    "pull_sheet": pull_sheet(),
    "door_tiles": b"".join(tiles_4bpp(tile) for tile in door_indices),
    "door_calm": door_maps[0],
    "door_strain": door_maps[1],
    "door_drool": door_maps[2],
    "door_open": door_maps[3],
    "door_palette": palette([
        (0, 0, 0), (20, 24, 38), (207, 150, 119), (107, 119, 129),
        (48, 34, 32), (104, 80, 66), (49, 103, 135), (141, 178, 183),
        (239, 188, 145), (133, 82, 66), (68, 92, 101), (170, 146, 128),
        (175, 113, 89), (236, 189, 102), (247, 226, 193), (186, 216, 213),
    ]),
    "office_map": office_map,
    "bedroom_map": bedroom_map,
    **{f"course_{i}": m for i, m in enumerate(course_maps)},
    **{f"wing_tiles_{i}": t for i,t in enumerate(course_tiles)},
    "title_palette": palette([(0,0,0),(133,174,207),(249,188,176),(255,244,208),(78,103,153)]),
    "cup_colors": turbo_cup.sky(palette),
    "room_palette": palette(room_colors),
    "run_extra": b"".join(tiles_4bpp(tile_at(run_extra,x,y)) for y in range(0,64,8) for x in range(0,128,8)),
    "runner_tiles": b"".join(tiles_4bpp(tile_at(runner_sheet, x, y))
                              for y in range(0, len(runner_sheet), 8)
                              for x in range(0, 128, 8)),
    "runner_palette": obj_colors,
    "turbo_palette": (obj_colors[:6] + palette([(128,58,56),(190,126,94)]) +
                      obj_colors[10:22] + palette([(88,236,132),(248,76,69)]) + obj_colors[26:30] + palette([(255,248,210)])),
    "ad_palette": palette([room_colors[0],(23,34,123),*room_colors[2:6],(95,65,41),
                           (163,147,100),*room_colors[8:]]),
    "signal_tiles": b"".join(tiles_4bpp([bytes(color if ch=="x" else 1 if ch=="o" else 0 for ch in row)
                            for row in pattern]) for color,pattern in zip((11,6,12),(
                            ("   oo   ","   oxo  ","oooooxo ","oxxxxxxo","oxxxxxxo","oooooxo ","   oxo  ","   oo   "),
                            ("   oo   ","  oxxo  ","  oxxo  ","  oxxo  ","  oxxo  ","   oo   ","  oxxo  ","   oo   "),
                            ("  oooo  "," oxxxxo ","oxxxxxxo","oxxxxxxo","oxxxxxxo","oxxxxxxo"," oxxxxo ","  oooo  ")))) ,

}
# Keep the C sample table and the actual ROM assets in lockstep.
from biker_sprites import sprites
from biker_town import town
helpers = (canvas,rect,ellipse,polygon,tile_at,tiles_4bpp,palette)
from baby_escape import escape
assets.update(escape(*helpers,pageant_face,pageant_body,fight_colors[2]))
assets.update(town(*helpers))
import dog_street, dog_cars
assets.update(dog_street.street(*helpers))
assets.update(dog_cars.sprites(*helpers))
# Use the remaining OBJ rows for successively taller piles of stolen suits.
for row in range(4):
    for count in (1,2,3,0):
        for col in range(4):
            start=(140+row*16+col)*32
            planes=bytearray(assets["dog_objs"][start:start+32])
            for y in range(8):
                if row*8+y<32-count*5:
                    for part in (0,16):
                        planes[part+2*y:part+2*y+2]=bytes(2)
            assets["dog_sign"]+=planes
assets["biker_scroll"] = b"".join(pack("<BHBHxx",112,x//6,116,0) for x in range(3072))
assert len(assets["biker_town_tiles"]) <= 16384
# Shift scenery palettes away from the title and text palettes.
town_map=bytearray(assets["biker_town_map"])
for j in range(1,len(town_map),2):
    town_map[j]+=3<<2
assets["biker_town_map"]=town_map
assets.update(sprites(*helpers))
from gallery import gallery
from tug_stage import studio
from tug_dance import dance
stage=studio(*helpers)
cover=stage.pop("tug_cover")
assets.update(stage)
assets.update(dance(*helpers))
assert len(assets["tug_tiles"])<=12288
from wilson_party import party
from wilson_sprites import costumes
ballroom=party(*helpers)
from pink_road import commute
from pink_sprites import props
street=commute(*helpers)
from carol_road import battlefield
from carol_sprites import brigade
war=battlefield(*helpers)
assets.update(gallery(*helpers,cover,ballroom.pop("wig_cover"),street.pop("pink_cover"),war.pop("carol_cover")))
assets.update(war)
assets.update(brigade(*helpers))
assert len(assets["carol_maps"])==12288 and len(assets["carol_tiles"])<=12288
assert len(assets["carol_objs"])==8192 and len(assets["carol_extra"])==4096
assets.update(street)
assets.update(props(*helpers))
assert len(assets["pink_maps"])==16384 and len(assets["pink_tiles"])<=12288
assets.update(ballroom)
assets.update(costumes(*helpers))
if len(assets["wig_colors"])==96:
    assets["wig_colors"]*=3
assert len(assets["wig_map"])==4096 and len(assets["wig_colors"])==288 and len(assets["wig_tiles"])<=12288
# Two rows of OBJ tiles above the text font. Each button gets a distinct
# silhouette as well as a colour, so the sequence reads at 1x scale.
notes=canvas(128,16)
for n in range(4):
    x=n*16
    ellipse(notes,x+8,8,7,7,1)
    ellipse(notes,x+8,7,7,7,2+n)
    ellipse(notes,x+8,7,6,6,1)
    glyph=("00011000","00111000","01111111","11111111","11111111","01111111","00111000","00011000")
    if n==1: glyph=[row[::-1] for row in glyph]
    if n==2: glyph=list(zip(*glyph))
    if n==3: glyph=("00111100","01100110","11000011","11000011","11111111","11111111","11000011","11000011")
    for j,row in enumerate(glyph):
        for i,bit in enumerate(row):
            if bit=='1': notes[4+j][x+4+i]=2+n
assets["tug_notes"]=b"".join(tiles_4bpp(tile_at(notes,x,y)) for y in (0,8) for x in range(0,128,8))
assets["tug_ink"]=palette([tuple(bytes.fromhex(c)) for c in
    "000000 171331 50f6ff ff75bc 86ff81 ffd345".split()]+[(0,0,0)]*10)
assert len(assets["gallery_tiles"]) <= 16384
assets["gallery_ink"] = palette([tuple(bytes.fromhex(c)) for c in
    "000000 161329 eb7128 ffd12d fffff1 4bffb3 9396af".split()] + [(0,0,0)]*9)
def icon(*rows):
    assert len(rows)==8 and all(len(row)==8 for row in rows)
    return tiles_4bpp([[int(v) for v in row] for row in rows])
assets["gallery_icons"] = b"".join([
    icon("00111111","01344444","13333333","14322222","14320000","14320000","14320000","14320000"),
    icon("11111111","44444444","33333333","22222222",*(["00000000"]*4)),
    icon(*(["14320000"]*8)),
    icon("11111111","11111151","11111551","15115511","15555111","11551111","11111111","11111111"),
    icon("11111111","11666611","11611611","14444441","14611641","14611641","16666661","11111111"),
    icon("11111111","11331111","11333111","11333331","11333331","11333111","11331111","11111111")])
assets["wig_lock"]=icon("00000000","00011000","00144100","01444410","14444441","11111111","00000000","00000000")
# Best Hog timing rail, OBJ 378-383. Inset, honey, mint, pointer, star, miss.
assets["hog_ink"]=palette([tuple(bytes.fromhex(c)) for c in
    "000000 271531 d96625 ffc635 fffbe4 36edcf 276392 193452 8895bc ff5072".split()]+[(0,0,0)]*6)
assets["hog_arrow"]=b"".join([
    icon("11111111","66666667","77777771","77787771","77777771","77777771","66666667","11111111"),
    icon("22222222","44444443","33333332","33333332","33333332","33333332","22222222","11111111"),
    icon("66666666","44444445","55555556","55555556","55555556","55555556","66666666","11111111"),
    icon("00000000","14444441","14555541","01455410","00144100","00011000","00000000","00000000"),
    icon("00011000","00144100","11144111","14444441","01444410","01455410","14511541","11100111"),
    icon("11000011","19100191","01911910","00199100","00199100","01911910","19100191","11000011")])
from hog_fair import fair
from hog_pigs import pigs
assets.update(fair(*helpers))
assets.update(pigs(*helpers))
import score_city, score_food, score_house, score_biker, score_hog, score_tug, score_wilson, score_pink, score_carol, score_dog
for team in (score_city, score_food, score_house, score_biker, score_hog, score_tug, score_wilson, score_pink, score_carol, score_dog):
    for key, notes in team.effects.items():
        assert "snd_"+key not in assets
        assets["snd_"+key] = sound_brr(notes)
sounds = [key[4:] for key in assets if key.startswith("snd_")]
with Path("cues.h").open("w") as cues:
    def emit(text):
        print(text, file=cues)
    emit("enum Sound { " + ", ".join("SFX_"+key.upper() for key in sounds) + ", SFX_COUNT };")
    for key in sounds:
        emit(f"extern u8 snd_{key}, snd_{key}_end;")
    emit("static brrsamples soundEntries[SFX_COUNT];")
    emit("static void initSound(void) {")
    emit("    spcBoot();")
    emit("    spcAllocateSoundRegion(8);")
    # PVSnesLib takes the address of the last registered sample as index 0.
    for key in reversed(sounds):
        assert len(assets["snd_"+key]) <= 2048
        vol = dict(menu=8, pull=8, jump=9, win=12, hit=12, crack=12, whistle=8).get(key,10)
        emit(f"    spcSetSoundEntry({vol}, 8, 4, &snd_{key}_end - &snd_{key}, &snd_{key}, &soundEntries[SFX_{key.upper()}]);")
    emit("}")

with Path("art.asm").open("w") as asm:
    asm.write('.include "hdr.asm"\n')
    for name, data in assets.items():
        asm.write(f'.section "{name}" superfree\n{name}:\n')
        for i in range(0, len(data), 16):
            asm.write(".db " + ",".join(f"${value:02x}" for value in data[i:i + 16]) + "\n")
        # Keep the end pointer inside the same 32 KiB LoROM bank as the data.
        asm.write(f"{name}_end:\n.db $00\n.ends\n")
