local lost=false
local seen={}
local function snap(key)
 if not seen[key] then pic(key);seen[key]=true end
end
local lanes={
 {{1,1,3},{2,0,3},{1,1,2},{2,2,1},{1,0,1}},
 {{2,2,0},{1,0,2},{2,1,0},{1,1,0},{2,2,1}},
 {{1,1,0},{2,2,1},{2,0,2},{1,1,2},{2,2,0}}
}
-- Track audible pitches across district transitions, losses and retries.
local last,held={},{}
local function checkAudio()
 for _,ch in ipairs({0,1,2,3,4,7}) do
  local a=ch*16
  local regs=emu.memType.spcDspRegisters
  -- Drums change samples at a fixed pitch.
  local voice=emu.read(a+2,regs)+256*emu.read(a+3,regs)+65536*emu.read(a+4,regs)
  if emu.read(a+8,regs)==0 then held[ch]=0
  elseif last[ch]==voice then held[ch]=held[ch]+1
  else held[ch]=1 end
  last[ch]=voice
  if held[ch]>(ch==7 and 24 or 60) then note('stuck audio voice '..ch);emu.stop(4);return end
 end
end
function play(p,age,d,f)
 if p==42 or p==44 then checkAudio() end
 local n=r('dogDistrict')
 local j=r('dogShop')
 local x=w('dogRoad')
 if p==44 then
  if age==10 then
   assert((r('dogLead')==0)==(mode=='early'))
   note('loss district '..n..' gap '..r('dogLead')..' suits '..r('dogSuits'))
   if lost then emu.stop(3);return end
   lost=true;snap('loss')
  end
  d.start=age==(mode=="early" and 11 or 23)
 elseif p==43 and age==18 then
  assert(lost and seen.street0 and seen.street1 and seen.street2 and seen.glass and seen.suit)
  assert(seen.clearRoad and seen.lag)
  if mode=='early' then assert(seen.closing and seen.recovered) end
  win()
 elseif p==42 then
  d.b=true
  if not lost and mode=='early' then return end
  local lane=lanes[n+1][j+1]
  local target=0
  if x>=180 and x<355 then target=lane[1]
  elseif x>=355 and x<516 then target=lane[2]==0 and 1 or 0
  elseif x>=516 and x<650 then target=lane[3]==0 and 1 or 0 end
  if not lost and x<240 then target=1 end
  local y=r('dogY')
  if lost then
   local gap=r('dogLead')
   if math.abs(y-r('dogCopY'))>=20 then snap('lag') end
   if gap==80 and x>=500 then snap('clearRoad') end
   if mode=='early' and n==0 then
    -- Clip the third shop's barrier, then recover by collecting suits.
    if j==2 and x>=355 and x<515 then target=lane[2] end
    if j==2 and x>=550 and gap<50 then snap('closing') end
    if j==4 and x>=535 and gap>=74 then snap('recovered') end
   end
  end
  d.up=y>110+target*31
  d.down=y<108+target*31
  if x>=72 then snap('street'..n) end
  if j==4 and x>=96 then snap('loaded'..n) end
  if x>300 and x<335 then snap('gate'..n) end
  if lost and x>= (mode=='early' and 76 or 147) and x<165 and r('dogGlass')==0 then d.a=true end
  if r('dogBits')==13 then snap('glass') end
  if x>=234 and r('dogGlass')==1 then snap('suit') end
  if x>=420 and x<450 and r('dogGrab')==1 then snap('traffic'..n) end
  if r('dogWait')>0 then snap('clear'..n) end
 end
end
