local lost=false
local pauses={}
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
   assert(not lost)
   assert(r('escapeLoss')==(mode=='early' and 1 or 0))
   snap('loss');note('caught, retrying');lost=true
  end
  d.start=age>18 and age%4==0
 elseif p==15 and age==16 then
  assert(lost and seen.room0 and seen.room1 and seen.room2 and seen.dash and seen.prompt)
  note('escape score '..w('babyScore'))
  win()
 elseif p==14 and (lost or mode=='late') then
  local room=r('babyRound')
  local t=w('babyPath')
  local gap=w('nextCamera')
  local turn=(t>=208 and t<252) or (t>=460 and t<504)
  -- Allow time to react to each UP cue on the late route.
  if lost and mode=='late' and turn then
   local corner=room*2+(t>=460 and 1 or 0)
   pauses[corner]=(pauses[corner] or 0)+1
   if pauses[corner]<=8 then return end
  end
  if turn then d.up=true
  elseif (room==1)~=(t>=252 and t<460) then d.left=true
  else d.right=true end
  if t>=42 then snap('room'..room) end
  if t>=255 then snap('chase'..room) end
  if lost and r('escapePrompt')==1 then
   if gap<=43 then
    snap('prompt')
    if t>=504 then snap('upper') end
   end
   if gap<=(mode=='early' and 43 or 21) then
    d.b=true
    note('room '..room..' dash at '..gap..' px')
   end
  end
  if r('escapeBurst')==14 then snap('dash') end
  if t>=675 and room==2 and not seen.exit then note('final lead '..(t-signed('photoPath')));snap('exit') end
 end
end
