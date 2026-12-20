local second,third,lost=false,false,false
local timeout,frozen={},nil
local retry=nil
function play(p,age,d,f)
 if p==20 then
  local platter=r('platter')
  local left=platter==2
  local order=left and {2,0,1} or {0,2,1}
  local plates=left and {196,60,128} or {128,196,60}
  if platter==1 and not second then note('SECOND PLATTER');second=true;pic('refill') end
  if left and not third then note('LAST CALL');third=true end
  if left and age%100==0 and r('houseScene')==0 then pic('left'..r('houseEaten')) end
  if second then assert(platter>=1) end
  local x=r('houseX');local y=r('houseY');local eaten=r('houseEaten');local sc=r('houseScene')
  local seconds=r('houseSeconds')
  local clock=seconds*256+r('houseClock')
  if retry then
   assert(platter==retry and seconds==(left and 18 or platter==0 and 25 or 20) and eaten==0 and r('houseStrikes')==0)
   retry=nil
  end
  if sc>0 then
   assert(not frozen or frozen==clock)
   frozen=clock
  else frozen=nil end
  -- Test all timeout checkpoints, then run the early route. Late mode
  -- still exercises a three-strike loss on the conveyor platter.
  if mode=='early' and not timeout[platter] then
   if seconds==5 and r('houseClock')==30 then pic('warning'..platter) end
   return
  end
  local wx=r('waiterX');local wy=r('waiterY');local tm=r('dateTime')
  local function go(tx,ty)
   if y~=ty then
    if y~=78 and y~=122 and y~=166 then return end
    local best=999;local aim=24
    for _,q in ipairs(left and {232,160,96,24} or {24,96,160,232}) do
     local cost=math.abs(q-x)+math.abs(q-tx)
     if cost<best then best=cost;aim=q end
    end
    if x==aim then d.up=y>ty;d.down=y<ty;return end
    tx=aim
   end
   d.left=x>tx;d.right=x<tx
  end
  if sc==40 then note('ate '..eaten..' strike '..r('houseStrikes')..' cause '..r('houseServed'));pic('scene'..r('houseServed')) end
  if sc==0 and eaten<3 then
   local idx=order[eaten+1];local cx=({60,128,196})[idx+1]
   local stage=r('houseStage',idx);local bits=r('houseCracks',idx)
   if tm==42 then pic('chase'..eaten) end
   if f%100==0 then note(x..','..y..' waiter '..wx..','..wy..' stage '..stage..' bits '..bits..' time '..tm) end
   if stage==2 then
     if platter==0 or lost then
       local plate=platter>0 and plates[idx+1] or cx
       go(plate,166)
       if math.abs(x-plate)<=(mode=='early' and 8 or 0) and y==166 then d.a=f%3==0 end
     end
   elseif r('houseFall',idx)>0 then
     if platter>0 and stage==1 then
        go(plates[idx+1],166)
        if r('houseFall',idx)==10 then pic('slide'..idx) end
     else go(cx,stage==0 and 122 or 166) end
   else
     local tx=(bits&1)==0 and cx-10 or (bits&2)==0 and cx or cx+10
     if left then tx=(bits&4)==0 and cx+10 or (bits&2)==0 and cx or cx-10 end
     go(tx,stage==0 and 78 or 122)
   end
  end
 elseif p==22 then
   if age==10 then
    retry=r('platter')
    if mode=='early' then
      assert(r('houseSeconds')==0 and not timeout[retry])
      timeout[retry]=true
      note('timeout platter '..retry);pic('timeout'..retry)
    else
      assert(r('houseStrikes')==3)
      note('three strikes');pic('loss')
    end
    if retry==1 then lost=true end
   end
   d.start=age>15 and age%4==0
 elseif p==21 and age==18 then assert(second and third and lost and (mode=='late' or (timeout[0] and timeout[1] and timeout[2])));win() end
end
