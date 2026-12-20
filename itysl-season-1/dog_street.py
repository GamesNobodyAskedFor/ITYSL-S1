"""Dusk on the menswear mile. The road has no scrolling texture."""
from struct import pack

def street(canvas,rect,ellipse,polygon,tile_at,tiles_4bpp,palette):
    p=canvas(512,256)
    def b(*args): rect(p,*args)
    b(0,0,512,256,1)
    for y,h,c in [(41,9,4),(50,8,5),(58,34,6),(88,6,3),(94,78,2),(172,3,3),(175,1,8)]:
        b(0,y,512,h,c)
    for x in range(0,512,16):
        y=49+((x//16*13)%17)
        b(x,y,16,38,3)
        b(x,y,2,38,2)
        for j in range(3):
            for i in range(2):
                b(x+4+i*6,y+3+j*5,3,2,7 if (x//16+j+i)%3 else 5)
    for x in range(0,512,128):
        top=64 if x%256 else 60
        b(x+4,top,100,90-top,1)
        b(x+6,top+2,96,87-top,9)
        b(x+6,top+3,96,2,10)
        for i in range(4):
            xx=x+10+i*23
            b(xx,top+7,19,88-top-7,2)
            b(xx+2,top+8,15,86-top-8,4)
            b(xx+5,top+8,3,86-top-8,5)
            b(xx+11,top+8,1,86-top-8,5)
            b(xx,86,19,2,7)
        for j in range(8):
            b(x+6+12*j,top+6,12,5,11 if j%2 else 12)
            b(x+6+12*j,top+11,12,1,8)
        b(x+113,61,3,31,1)
        b(x+108,61,13,2,1)
        b(x+110,63,9,5,7)
        b(x+112,63,5,4,8)
        b(x+111,87,7,5,1)
    for y in (92,173): b(0,y,512,1,7)
    for y in (112,143): b(0,y,512,1,3)
    for y in (116,147): b(0,y,512,1,3)
    ids,tiles,m={},bytearray(),bytearray()
    for page in (0,256):
        for y in range(0,256,8):
            for x in range(page,page+256,8):
                tile=tile_at(p,x,y)
                if tile not in ids:
                    ids[tile]=len(ids)
                    tiles.extend(tiles_4bpp(tile))
                m.extend(pack('<H',ids[tile]|4<<10))
    assert len(tiles)<=16384
    inks=[]
    for row in ('553c79 ad607a fc986f ffbd69 fff7c5 7c4057 f47f60 bd334e ff9764',
                '29356b 5364b8 60c7cd 69ebe2 e7fff9 314775 55bbc6 24769a 54b4bd',
                '3d2560 823d91 df639e ffbe55 fff7bb 5f3366 ff98ba a53d78 e66797'):
        inks.extend(tuple(bytes.fromhex(c)) for c in ('000000 100f24 292940 44445c '+row+' ffffff ffffff ffffff').split())
    # A neon sign attached to the moving glass target. Each half uses a 32px sprite.
    p=canvas(128,32)
    b(0,12,64,20,1)
    b(1,13,62,18,7)
    b(2,14,60,16,9)
    b(3,15,58,14,1)
    font=['111101100111001101111','101101101101101101111','111010010010010010111','111010010010010010010','111101100111001101111']
    for i,glyph in enumerate(font):
        for k,v in enumerate(glyph):
            if v=='1': b(9+10*i+2*(k%3),15+2*(k//3),2,2,8)
    for x in (5,57):
        for y in (17,21,25): b(x,y,2,2,7)
    signs=b''.join(tiles_4bpp(tile_at(p,x,y)) for y in range(0,32,8) for x in range(0,128,8))
    return dict(dog_map=bytes(m),dog_tiles=bytes(tiles),dog_colors=palette(inks),dog_sign=signs)
