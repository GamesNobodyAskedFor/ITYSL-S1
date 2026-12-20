local lost=false
local pauses={}
local tick,stall=-1,0
local seen={}
local function snap(key)
 if not seen[key] then pic(key);seen[key]=true end
end
function play(p,age,d,f)
 if p==13 then
  if age==12 then snap('intro') end
  d.start=age>=20 and age%4==0
 elseif p==16 then
  if age==10 then
   if lost then note('unexpected second loss');emu.stop(3);return end
   assert(r('escapeLoss')==(mode=='early' and 1 or 0))
   snap('loss');note('caught, retrying');lost=true
  end
  d.start=age>18 and age%4==0
 elseif p==15 and age==16 then
  assert(lost and seen.room0 and seen.room1 and seen.room2 and seen.dash and seen.prompt)
  note('escape score '..w('babyScore'))
  win()
 elseif p==14 then
  local room=r('babyRound')
  local t=w('babyPath')
  local now=w('escapeTick')
  stall=now==tick and stall+1 or 0
  tick=now
  if stall>6 then note('stalled at '..t);emu.stop(5);return end
  local gap=w('nextCamera')
  local turn=(t>=464 and t<508) or (t>=972 and t<1016)
  -- Allow time to react to each UP cue on the late route.
  if lost and mode=='late' and turn then
   local corner=room*2+(t>=972 and 1 or 0)
   pauses[corner]=(pauses[corner] or 0)+1
   if pauses[corner]<=(room==2 and 12 or 8) then return end
  end
  if turn then d.up=true
  elseif (room==1)~=(t>=508 and t<972) then d.left=true
  else d.right=true end
  if t>=42 then snap('room'..room) end
  if t>=255 then snap('chase'..room) end
  -- Run flat out without a speed boost on the first early attempt.
  if not lost and mode=='early' then return end
  local lane=t//508
  local x=t%508
  local camera=({2,5,7})[room+1]&(1<<lane)~=0
  local delay=mode=='early' and 5 or 31
  if r('escapeRest')==0 then
   for _,start in ipairs({40,184,352}) do
    -- Miss a boost in the lobby and still make both slower turns.
    local skip=mode=='late' and room==2 and lane==1 and start==352
    if not skip and (start~=184 or not camera) and x>=start+delay and x<start+56 then
     d.b=true
     snap('strip'..room)
    end
   end
  end
  if camera and x>=130 and r('frame')%8==5 then snap('photo'..((r('frame')>>3)&1)) end
  if lost and r('escapePrompt')==1 then
   if gap<=45 then
    snap('prompt')
    if t>=1016 then snap('upper') end
   end
   if gap<=(mode=='early' and 43 or 21) then
    d.b=true
    note('room '..room..' dash at '..gap..' px')
   end
  end
  if r('escapeBurst')==14 then snap('dash') end
  if t>=1444 and room==2 and not seen.exit then note('final lead '..(t-signed('photoPath')));snap('exit') end
 end
end
