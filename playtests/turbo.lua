local lost=false
local seen={}
-- Positive bins block the near lane, negative bins the far lane.
local streets={
 {{184,416},{88,-304}},{{104,424},{-224,328}},
 {{288},{-80,192,-400}},{{96,312},{200,-408}},
 {{296},{88,-192,408}},{{88,400},{208,-312}}
}
local function snap(key)
 if not seen[key] then pic(key);seen[key]=true end
end
function play(p,age,d,f)
 if p==3 then d.start=age>=16 and age%5==0
 elseif p==5 then
  if age==10 and r('derby')==1 then snap('cuploss');note('race loss and retry')
  elseif age==10 then snap('art-books');note('caught and retry') end
  if age>20 then lost=true;d.start=age%4==0 end
 elseif p==6 and age==14 then
  assert(lost and seen.laundry and seen.basement and seen.finish and seen.return3 and seen.retry and seen.cuploss and seen.cup5)
  win()
 elseif p==4 then
  local wing=r('wing')
  local signal=r('signal')
  local x=w('playerX')
  local y=w('playerY')
  local t=w('signalTimer')
  if r('turboReturn')==1 then
   if x>=350 and x<=396 and seen.retry then snap('return'..wing) end
   if not seen.escape then
    d.left=true
    if r('turboReady')==1 then seen.escape=true end
    return
   end
   if not seen.retry and p==4 then
    if r('turboReady')==1 then return end
    seen.retry=true
   end
   local target=y
   for k=0,3 do
    local left=84+k*102+((wing*13+k*7)%34)
    if k==wing%4 then
     if x<=left+24+(mode=='early' and 30 or 15) and x>left+24 and w('height')==0 then d.b=true end
    elseif x>=left-4 and x<left+80 then
     target=(wing+k)%2==1 and 156 or 128
    end
   end
   if r('gloveNeeded')~=0 then
    if wing==3 and x<=302 then target=124 end
    if wing==4 and x<=385 then target=160 end
   end
   d.up=y>target;d.down=y<target;d.left=true
   return
  end
  local cup=r('derby')==1
  if cup then
   if r('startClock')>0 then
    if r('startClock')==50 then snap('lineup') end
    return
   end
   if not seen.cuploss then d.right=true;return end
   if mode=='late' and w('raceTick')<10 then return end
   if x>=92 then snap('cup'..wing) end
   if wing==5 and x>=455 then snap('finishline') end
   local route=streets[wing+1]
   for _,left in ipairs(route[1]) do
    if x>=left-(mode=='early' and 39 or 17) and x<left and w('height')==0 then d.b=true end
   end
   for _,bin in ipairs(route[2]) do
    local left=math.abs(bin)
    if x>=left-50 and x<left+43 then
     local target=bin>0 and 128 or 156
     d.up=y>target+1;d.down=y<target-1
    end
   end
   d.right=true
   return
  end
  if not lost then d.right=true;return end
  if f%250==0 then note('room '..wing..' x '..x..' y '..y..' light '..signal..' t '..t..' height '..w('height')) end
  if x>30 then snap('room'..wing) end
  if wing==3 and x>175 and r('gloveNeeded')>0 then snap('laundry') end
  if wing==4 and x>255 and r('gloveNeeded')>0 then snap('basement') end
  if wing==5 and x>450 then snap('finish') end
  if signal==2 or signal==1 and t<=(mode=='early' and 26 or 7) then return end
  local target=y
  for k=0,3 do
   local left=84+k*102+((wing*13+k*7)%34)
   if k==wing%4 then
    if x>=left-(mode=='early' and 30 or 15) and x<left and w('height')==0 then
     if signal~=0 or t<20 then return end
     d.b=true
    end
   elseif x>=left-53 and x<left+42 then
    target=(wing+k)%2==1 and 156 or 128
   end
  end
  if r('gloveNeeded')~=0 then
   if wing==3 and x>=248 then target=124 end
   if wing==4 and x>=345 then target=160 end
  end
  d.up=y>target;d.down=y<target;d.right=true
 end
end
