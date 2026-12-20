local function r(n,o) return emu.read(A[n]+(o or 0),emu.memType.snesDebug) end
local function w(n,o) return r(n,o)+256*r(n,(o or 0)+1) end
local function signed(n) local a=w(n);if a>=32768 then return a-65536 end;return a end
-- Seed only a fresh copy of the cartridge save for the normal Continue menu.
-- Early runs migrate the legacy mask. Late runs boot from the expanded save.
local seed={83,3,idx}
for byte=0,7 do seed[4+byte]=(1<<math.max(0,math.min(8,idx-byte*8)))-1 end
if mode=='early' and idx<6 then seed={83,2,(1<<idx)-1,idx} end
local legacyBiker=idx==6 and not galleryTest and mode=='early'
if legacyBiker then seed={83,2,63,0} end
local prior=mode=='early' and 100 or 30000
if records or (idx==12 and mode=="late") then
 seed[2]=4
 for j=12,139 do seed[j]=0 end
 seed[12],seed[13]=17,4
 seed[18],seed[19]=prior%256,prior//256
end
for i,v in ipairs(seed) do emu.write(0x700000+i-1,v,emu.memType.snesDebug) end
local f,prev,age=0,-1,0
local log=io.open(dir..'log.txt','w')
local function note(t) log:write(f..' '..t..'\n');log:flush() end
local function pic(n)
 local file=io.open(dir..n..'.ppm','wb')
 file:write('P6\n256 239\n255\n')
 for _,v in ipairs(emu.getScreenBuffer()) do file:write(string.char((v>>16)&255,(v>>8)&255,v&255)) end
 file:close()
end
-- Sample DSP envelopes while playing. Music uses voices 0-4, BRR cues use 7.
local musicMask, mixed, lastMusic = 0, 0, 0
local function listen()
 local active=0
 for ch=0,4 do
  if emu.read(ch*16+8,emu.memType.spcDspRegisters)>0 then active=active|(1<<ch) end
 end
 if active~=0 then
  musicMask=musicMask|active
  lastMusic=f
  if emu.read(0x78,emu.memType.spcDspRegisters)>0 then mixed=mixed+1 end
 end
end
local function win()
 pic('win')
 local function saved(i) return emu.read(0x700000+i,emu.memType.snesDebug) end
 if records then
  local best=saved(17)+256*saved(18)
  assert(r('replaying')==1 and saved(2)==idx and saved(3)==255 and saved(4)==seed[5])
  assert(saved(11)==17 and saved(12)==4 and best==math.max(prior,w('runScore')))
  note('record '..prior..' -> '..best)
  note('WIN');emu.stop(0);return
 end
 assert(saved(0)==83 and saved(1)==4 and saved(2)==idx+1)
 local best=saved(11+idx*2)+256*saved(12+idx*2)
 note('points '..w('runScore')..' best '..best)
 assert(best>0 and best==w('runScore'))
 for byte=0,7 do
  local expected=(1<<math.max(0,math.min(8,idx+1-byte*8)))-1
  assert(saved(3+byte)==expected)
 end
 note('music mask '..musicMask..' mixed '..mixed..' last music '..lastMusic)
 if musicMask~=31 or mixed==0 or f-lastMusic>150 then emu.stop(4);return end
 note('WIN');emu.stop(0)
end
