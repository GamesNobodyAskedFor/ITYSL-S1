"""Compile original five-voice scores into SNESMOD's Impulse Tracker format."""
from math import sin, pi, exp
from pathlib import Path
from random import Random
from struct import pack, pack_into

ORDER = ('turbo','cafe','mud','baby','gp','nachos','biker','hog','tug','wilson','pink','carol','hotdog')
VOICES = ('brass','bass','keys','pluck','bell','lead','kick','snare','hat')
RATE = 12000
PANS = (35,31,22,40,30)


def sample(name):
    noise = Random(971)
    result = []
    prev = 0
    for i in range(3840):
        t = i / RATE
        p = 2*pi*261.625565*t
        n = noise.uniform(-1,1)
        if name == 'brass':
            y = (.68*sin(p)+.38*sin(2*p)+.22*sin(3*p)+.11*sin(4*p))*exp(-5*t)*min(1,t*80)
        elif name == 'bass':
            y = (.94*sin(p)+.28*sin(2*p)+.14*sin(3*p))*exp(-3*t)
        elif name == 'keys':
            y = (.85*sin(p+.58*exp(-17*t)*sin(2*p))+.24*sin(2.005*p))*exp(-6*t)
        elif name == 'pluck':
            y = (.83*sin(p)+.31*sin(2*p)+.24*sin(4*p)*exp(-15*t))*exp(-11*t)
        elif name == 'bell':
            y = (.72*sin(p)+.28*sin(2.012*p)+.21*sin(4.13*p)*exp(-18*t))*exp(-5*t)
        elif name == 'lead':
            y = (.77*sin(p)+.25*sin(3*p)+.14*sin(5*p)+.17*sin(2*p))*exp(-4*t)
        elif name == 'kick':
            y = sin(2*pi*(53*t+2.3*(1-exp(-58*t))))*exp(-15*t)
        elif name == 'snare':
            y = (.75*n + .52*sin(2*pi*188*t)*exp(-12*t))*exp(-18*t)
        else:
            y = .52*(n-prev)*exp(-45*t)
        prev = n
        envelope = min(1,i/20,(3840-i)/600)
        result.append(round(25300*envelope*y))
    return result


def tracker(song):
    title, bpm, bars, events = song
    rows = [[] for _ in range(bars*16)]
    for row, ch, voice, midi, vol in sorted(events):
        assert 0<=row<len(rows) and 0<=ch<5 and 1<=vol<=64 and 12<=midi<108
        assert all(cell[0]!=ch+129 for cell in rows[row]), (title,row,ch)
        rows[row].append(bytes((ch+129,7,midi,VOICES.index(voice)+1,vol)))
    # IT C-5 is note 60, tuned to middle C by our sample generator.
    count = len(VOICES)
    data = bytearray(192)
    data[:4] = b'IMPM'
    data[4:30] = title.encode('ascii')[:25].ljust(26,b'\0')
    pack_into('<8H6B',data,32,3,count,count,2,0x214,0x214,13,0,112,64,6,bpm,128,0)
    data[64:128] = bytes(PANS)+bytes([32])*59
    data[128:] = bytes([64])*64
    data.extend((0,1,255))
    pointers = len(data)
    data.extend(bytes(4*(2*count+2)))
    def point(i):
        pack_into('<I',data,pointers+4*i,len(data))
    for i,name in enumerate(VOICES):
        point(i)
        ins = bytearray(554)
        ins[:4] = b'IMPI'
        ins[22:26] = bytes((0,60,128,32))
        ins[28:31] = bytes((20,2,1))
        ins[32:32+len(name)] = name.encode()
        for key in range(120):
            ins[64+key*2:66+key*2] = bytes((key,i+1))
        data.extend(ins)
    for i,name in enumerate(VOICES):
        point(count+i)
        pcm = sample(name)
        header = bytearray(80)
        header[:4] = b'IMPS'
        header[17:20] = bytes((64,3,64))
        header[20:20+len(name)] = name.encode()
        header[46:48] = bytes((1,32))
        pack_into('<7I',header,48,len(pcm),0,0,RATE,0,0,len(data)+80)
        data.extend(header)
        data.extend(pack('<%dh'%len(pcm),*pcm))
    for i in range(2):
        point(2*count+i)
        part = rows[i*64:(i+1)*64]
        body = b''.join(b''.join(row)+b'\0' for row in part)
        data.extend(pack('<HHI',len(body),len(part),0)+body)
    return data


if __name__ == '__main__':
    import score_house, score_city, score_food, score_biker, score_hog, score_tug, score_wilson, score_pink, score_carol, score_dog
    songs = {**score_house.songs,**score_city.songs,**score_food.songs,**score_biker.songs,**score_hog.songs,**score_tug.songs,**score_wilson.songs,**score_pink.songs,**score_carol.songs,**score_dog.songs}
    for stage in ORDER:
        Path(stage+'.it').write_bytes(tracker(songs[stage]))
