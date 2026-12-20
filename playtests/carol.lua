local lost,seen,prevStage=false,{},-1
local function snap(n)
 if not seen[n] then pic(n);seen[n]=true end
end
function play(p,age,d,f)
 local stage=r('carolStage')
 local road=w('carolRoad')
 local tick=w('carolTick')
 local hp=r('bossHP')
 if p==41 then
  if age==10 then
   note('lost '..stage..' road '..road..' boss '..hp)
   pic('loss'..stage)
   if lost or stage~=(mode=="early" and 0 or 3) then emu.stop(3);return end
   lost=true
  end
  d.start=age==22
 elseif p==40 and age==15 then
  assert(lost and seen.retry and seen.laser and seen.spread)
  win()
 elseif p==39 then
  if stage~=prevStage then note('stage '..stage);prevStage=stage end
  if tick==16 then
   pic('scene'..stage)
   if lost and age<30 then
    assert(r('armor')==5)
    snap('retry')
   end
  end
  if tick%300==0 then note(stage..' '..road..' armor '..r('armor')..' boss '..hp..' gun '..r('gun')) end
  d.right=stage<3 or tick<20
  if not lost and (mode=='early' or stage==3) then return end
  d.y=true
  if r('cheer')==5 and (stage==3 or r('loot')==0) then d.a=true end
  if w('cane')>110 then snap('cane') end
  if stage==0 and (road==750 or road==790) then d.x=true end
  if stage==0 and road==770 then assert(r('gun')==0) end
  if stage==0 and road==810 then assert(r('gun')==1) end
  if r('gun')==1 and road>540 then snap('spread') end
  if r('gun')==2 and road>1570 then snap('laser') end
  if stage<3 then
   d.down=true
   for i=0,2 do
    local x=w('embers',i*8)
    if x>88 and x<(mode=='early' and 142 or 125) and r('leap')==0 then
     d.b=true
     snap('dodge'..stage)
    end
   end
   if r('loot')>0 and w('lootX')<175 then snap('loot'..r('loot')) end
   if r('stun')>0 then snap('goop') end
   if road>1200 then snap('war'..stage) end
   return
  end
  if tick==21 then assert(w('carolX')==42) end
  local c=r('bossClock')
  if c==(mode=='early' and 13 or 22) then d.b=true end
  if hp<=9 then d.down=true end
  if hp<28 then snap('fight'..(hp//9)) end
 end
end
