local losses,seen=0,{}
local budget,reveals
local function snap(key)
 if not seen[key] then pic(key);seen[key]=true end
end
function play(p,age,d,f)
 local party=r('wigParty')
 local count=r('wigCount')
 local state=r('wigMode')
 local tick=w('wigTick')
 if p==35 then
  if age==24 then
   pic('loss'..state)
   if state==5 then assert(reveals>=4 and count==2) end
   note('loss '..state..' party '..party..' count '..count)
   local expected=mode=='early' and 4 or (losses==0 and 5 or 2)
   if state~=expected or losses>=(mode=='early' and 1 or 2) then emu.stop(3);return end
   losses=losses+1
  end
  d.start=age==36
 elseif p==34 and age==18 then
  assert(losses>0 and seen.retry and count==7 and party==3)
  win()
 elseif p==33 then
  assert(w('wigX')>=26 and w('wigX')<=230)
  for i=0,5 do
   local x=w('guestX',2*i)
   assert(x>=16 and x<=240)
  end
  if losses>0 and age==10 then
   assert(count==0 and r('wigMiss')==0 and r('wigHint')==1)
   assert(r('wigSecs')==({16,19,21,24})[party+1])
   snap('retry')
  end
  if state==1 then
   if tick==6 then snap('pluck'..party) end
   if tick==20 then snap('bald'..party) end
   if tick==2 then note('party '..party..' count '..count..' seconds '..r('wigSecs')) end
  elseif state==3 and tick==16 then snap('break'..party)
  elseif state==0 then
   if tick==0 then
    if count==0 and r('wigMiss')==0 then reveals=0 end
    reveals=reveals+1
    budget=r('wigSecs')*60+r('wigSub')
   end
   if tick<60 then assert(budget==r('wigSecs')*60+r('wigSub')) end
   local target=r('wigTarget')
   local dx=w('guestX',2*target)-w('wigX')
   local dy=r('guestY',target)-r('wigY')
   if tick==12 then
    snap('tell'..party)
    local x=w('guestX',2*target)
    note('cue '..target..' x '..x..' y '..r('guestY',target))
    assert(x>=18 and x<=238)
   end
   if tick==90 then snap('chase'..party) end
   if mode=='late' and ((losses==0 and count>=2) or (losses==1 and party==2)) then return end
   if tick<60 then return end
   local near=r('wigNear')
   if mode=='early' and losses==0 then
    d.left=true
    d.a=near<6 and near~=target
    return
   end
   if mode=='late' and tick==81 and r('wigHint')==1 then d.b=true end
   if r('wigFlash')>10 then snap('roar') end
   d.left=dx< -12
   d.right=dx>12
   d.up=dy< -2
   d.down=dy>2
   -- Spend nearly the full window on every guest, even on the last party.
   local grabAt=({244,214,199,199})[party+1]
   if near==target and (mode=='early' or tick>=grabAt) then
    snap('lock'..party)
    d.a=true
   end
  end
 end
end
