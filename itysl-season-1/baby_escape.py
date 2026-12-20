"""Carpet switchbacks, a press scrum and Jarvis in his original costume."""
from struct import pack


def escape(canvas,rect,ellipse,polygon,tile_at,tiles_4bpp,palette,face,body,jarvis):
    out={}
    def ink(s):
        return palette([tuple(bytes.fromhex(c)) for c in s.split()])
    out['escape_ink']=b''.join(ink(row) for row in (
        '000000 131229 35223e 5e293f 8b3746 b94955 592536 8f4852 bf7653 f9b850 fff4b1 235459 39aa87 8bffd1 fffcea fe775e',
        '000000 101623 202436 322a56 47376d 674879 48203e 7b2946 b94560 fdb85b fff2bf 104567 2599a2 6afcda fffffe f47c74',
        '000000 13172e 242b48 513560 713c61 874562 233953 33546a 437e84 ffbe55 fff1c0 175c52 27b77b 8bffd1 ffffff f3776f'))
    out['escape_people']=ink(' '.join(jarvis))+ink(
        '000000 160f29 f8a772 ffd9a4 c0564d 9b4336 3a2537 824035 42213b 9e2544 ef4b57 bb6417 ffbd3c ffe56d fffff0 73ccfa')+ink(
        '000000 181328 c5734e fca876 9d503c 753838 2d1d31 713839 193653 237897 34c1b6 c3571d ffaf31 ffe56d fffff0 a3edff')
    def b(x,y,w,h,c): rect(p,x,y,w,h,c)
    def e(x,y,w,h,c): ellipse(p,x,y,w,h,c)
    def shape(c,*q): polygon(p,q,c)
    letters={'E':(7,4,6,4,7),'X':(5,5,2,5,5),'I':(7,2,2,2,7),'T':(7,2,2,2,2),'B':(6,5,6,5,6)}
    def label(x,y,s,c):
        for i,ch in enumerate(s):
            for j,v in enumerate(letters[ch]):
                for k in range(3):
                    if (v&(4>>k)):b(x+i*4+k,y+j,1,1,c)
    for room in range(3):
        p=canvas(512,256)
        b(0,0,512,256,1)
        b(0,40,512,134,2)
        for y in (76,120,164):
            for k,c in ((-19,6),(-18,8),(-17,7),(-12,8),(3,6),(6,9)):
                b(0,y+k,512,1 if k==6 else 21-k if k==-19 else 20-k if k==-18 else 9 if k==-17 else 14 if k==-12 else 3,c)
            b(0,y+7,512,11,2 if y<164 else 1)
            if y==164:b(0,174,512,16,1)
            for x in range(4,511,16):
                b(x,y-17,2,1,9)
                b(x+2,y-17,1,1,10)
        for row in (0,1):
            y=84+row*44
            left=bool(row) != (room==1)
            x0=0 if left else 48
            passage=464 if left else 0
            b(passage,y-4,48,25,8)
            b(passage+(0 if left else 47),y-2,1,20,9)
            for x in range(x0,x0+464,16):
                if room==0:
                    # Brass stanchions and sagging theatre ropes.
                    for i in range(16):
                        h=7-(i-8)**2//12
                        b(x+i,y+h,1,4,3)
                        b(x+i,y+h,1,1,15)
                    b(x,y+2,2,12,9)
                    b(x,y+1,3,3,10)
                    b(x,y+13,5,2,9)
                elif room==1:
                    # Rows of velvet flip seats with numbered brass tabs.
                    b(x,y+1,16,15,1)
                    b(x+2,y+2,12,11,6)
                    b(x+3,y+2,10,7,7)
                    b(x+4,y+2,8,1,15)
                    b(x+3,y+10,10,3,8)
                    b(x+1,y+9,2,5,9)
                    b(x+6,y+5,3,1,9)
                else:
                    # Marble concessions counter, striped popcorn tubs and straws.
                    b(x,y+9,16,7,3)
                    b(x,y+9,16,2,9)
                    b(x+4,y+2,8,7,14)
                    for k in (4,7,10):b(x+k,y+2,2,7,15)
                    if x%32:
                        b(x+2,y+1,12,2,10)
                        b(x+9,y-3,1,4,14)
                        b(x+9,y-3,4,1,14)
                    else:
                        for k in (5,8,11):e(x+k,y+1-k%2,2,2,10)
            for dy in (2,9):
                for k in range(5):
                    b(passage+20+k,y+dy-k,2,2,10)
                    b(passage+28-k,y+dy-k,2,2,10)
        for x in range(0,512,32):
            if room==0:
                for k in range(32):
                    h=12-(k-16)**2//24
                    b(x+k,40,1,h,4 if k%8<4 else 3)
                    b(x+k,40+h,1,2,9)
                b(x,41,32,1,9)
            elif room==1:
                for u in (7,23):
                    e(x+u,48,6,6,3)
                    b(x+u-4,47,8,6,5)
                    b(x+u-3,48,2,1,1)
                    b(x+u+1,48,2,1,1)
                    b(x+u-1,51,2,2,1)
                    b(x+u-5,53,10,3,3)
            else:
                b(x,41,32,14,3)
                b(x+1,42,30,12,1)
                b(x+3,43,26,10,4)
                for j in range(4):b(x+5+j*6,45,4,6,9 if j%2 else 10)
            b(x+3,55,3,1,10)
        # Two sprint strips and a central strip or a roaming photographer.
        for lane in range(3):
            left=(lane==1) != (room==1)
            y=164-44*lane
            for start in (40,184,352):
                if start==184 and ((2,5,7)[room] & (1<<lane)):continue
                x=512-24-start-56 if left else 24+start
                b(x,y-13,56,16,11)
                for edge in (-13,2): b(x,y+edge,56,1,12)
                for j in range(5):
                    for k in range(5):
                        u=x+5+10*j+(4-k if left else k)
                        for v in (y-10+k,y-2-k): b(u,v,3,2,13)
            for x in (144,314,452):
                for k in range(5):
                    u=(512-x-k if left else x+k)
                    b(u,y-9+k,2,2,9)
                    b(u,y-1-k,2,2,9)
        exit_x=24 if room==1 else 488
        b(exit_x-16,40,32,39,1)
        b(exit_x-14,42,28,34,11)
        b(exit_x-12,52,24,24,1)
        b(exit_x-11,43,22,7,12)
        label(exit_x-7,44,'EXIT',1)
        b(exit_x-14,76,28,2,13)
        tiles={}
        words=[]
        for page in (0,256):
            for y in range(0,256,8):
                for x in range(page,page+256,8):
                    words.append(tiles.setdefault(tile_at(p,x,y),len(tiles))|(4<<10))
        assert len(tiles)<=512
        out[f'baby_map_{room}']=b''.join(pack('<H',v) for v in words)
        out[f'baby_tiles_{room}']=b''.join(tiles_4bpp(tile) for tile in tiles)
    sheet=canvas(128,128)
    for i in range(12):
        p=canvas(32,32)
        if i<4:
            # Sample the old full-size portrait and vest into one sprite.
            for src,w,h,x,y in ((body(2,i%2),19,17,6,15),(face(2,i==3),21,19,7+i%2,1+i%2)):
                for v in range(h):
                    for u in range(w):
                        c=src[(v*32+16)//h][(u*32+16)//w]
                        if c:p[y+v][x+u]=c
            for x,y in ((6,20+i%2*4),(24,24-i%2*4)):
                e(x,y,3,3,1)
                e(x,y-1,2,2,2)
            if i==2:
                for y in (9,15,21):b(0,y,7,1,14)
        elif i<7:
            # Cameras held out in front, with interchangeable jackets.
            for x in (9 if i==5 else 6,20 if i==5 else 23):
                b(x,24,4,7,1)
                b(x,29,6,2,8)
            e(14,21,10,8,1)
            e(14,21,9,7,9)
            b(9,17,3,9,10)
            e(14,9,8,8,1)
            e(15,10,7,6,2)
            e(12,6,7,4,6)
            b(16,4,6,3,7)
            b(14,9,8,3,14)
            b(15,10,2,2,1)
            b(20,10,2,2,1)
            b(17,13,5,1,1)
            b(17,15,13,10,1)
            b(18,16,10,2,10)
            e(25,20,4,4,8)
            e(25,20,3,3,15)
            e(26,20,2,2,1)
            b(20,13,5,3,14)
            b(13,19,6,4,2)
        elif i==7:
            shape(1,(6,8),(12,13),(16,6),(20,13),(26,8),(23,23),(9,23))
            shape(12,(8,11),(13,16),(16,8),(20,15),(24,11),(22,22),(10,22))
            b(10,19,13,2,13)
            b(15,15,3,3,11)
            b(8,9,2,2,14)
        elif i==8:
            e(16,16,10,10,1)
            e(16,16,8,8,13)
            e(16,16,7,7,12)
            label(15,14,'B',1)
        elif i==9:
            b(15,7,3,18,13)
            b(7,15,19,3,13)
            e(16,16,6,6,14)
        elif i==10:
            for y in (10,15,21):
                b(6,y,20,1,14)
                b(14,y+1,9,1,13)
        else:
            e(16,16,8,8,1)
            b(14,10,4,7,13)
            b(15,19,2,2,14)
        for y,row in enumerate(p):
            x=(i%4)*32
            assert len(row)==32
            sheet[(i//4)*32+y][x:x+32]=row
    out['escape_objs']=b''.join(tiles_4bpp(tile_at(sheet,x,y)) for y in range(0,128,8) for x in range(0,128,8))
    return out
