local loss,miss,stage=0,false,-1
local shown={}
function play(p,age,d,f)
 if p==2 then
  local s=r('cafeStage');local x=w('cafeX');local y=w('cafeY')
  if s~=stage then note('cafe stage '..s);stage=s end
  if s==0 then
   if age==14 then pic('counter') end
   if x>47 then d.left=true elseif y>140 then d.up=true else d.a=f%4==0 end
  elseif s==5 then
   local n=r('brewStep');local m=w('brewX')
   if r('brewRest')>0 then
    if r('brewRest')==16 then pic('poured'..n) end
   elseif not miss then
    if m>=50 then d.a=true;miss=true;note('deliberate miss') end
   elseif n<3 then
    local offset=mode=='early' and -8 or 8
    local target=({88,160,120})[n+1]+(n==1 and -offset or offset)
    if math.abs(m-target)<=1 then d.a=true;note('press '..n..' at '..m) end
    if math.abs(m-target)<=6 and not shown[n] then pic('machine'..n);shown[n]=true end
   end
  elseif s==1 then
   if y<160 then d.down=true elseif x<117 then d.right=true else d.a=f%4==0 end
  elseif s==2 then
   local q=r('question')
   if q==5 then
    local seq={{'x','y','x'},{'a','b','y','b'},{'x','a','x','y','b'}}
    local round=r('orderRound')+1
    local time=w('orderTime')
    if w('orderStudy')==90 then pic('ticket'..round) end
    if w('orderStudy')==0 and time==297 then d.up=true end
    if time==294 then assert(r('orderIndex')==0) end
    if time==0 then d.a=f%5==0
    elseif w('orderStudy')==0 and time<=(mode=='early' and 290 or 95) and time%12==0 then
     local idx=r('orderIndex')+1
     if idx==2 then pic('echo'..round) end
     d[seq[round][idx]]=true
    end
    return
   end
   local best=loss==0 and 0 or ({1,0,2,1,0})[q+1]
   if f%5==0 then if r('answer')~=best then d.down=true else d.a=true end end
  elseif s==3 then d.a=f%5==0
  elseif s==4 then
   if x<219 then d.right=true elseif y>128 then d.up=true else d.a=f%4==0 end
  end
 elseif p==7 then
  if age==20 then pic('door') end
  if loss>=2 and r('doorRest')==0 then
   d.a=f%(mode=='early' and 9 or 15)==0
   if r('doorTaps')==12 then pic('pull'..r('doorRound')) end
  end
 elseif p==9 then
  if age==10 then loss=loss+1;note('loss '..loss);pic('loss'..loss) end
  if age>=18 then d.start=age%5==0 end
 elseif p==8 and age==15 then assert(loss==2 and miss);win() end
end
