local lost=false
local cup=false
local signal=0
local seen={}
function play(p,age,d,f)
 if p==19 then
  if age==12 then pic('loss');note('loss') end
  lost=true; d.start=age>=20 and age%4<2
 elseif p==18 and age==18 then
  assert(lost and cup and r('gpRims')>=3 and r('gpLap')==3 and r('gpPaulWindowsDown')==1);win()
 elseif p==17 then
  local road=w('gpRoad');local lap=r('gpLap')
  if r('gpRunoff')==1 and not cup then
    cup=true;seen={};note('RIM RUNOFF')
  end
  if cup and r('gpGrid')==90 then pic('runoff') end
  local gate=cup and (4-lap) or (lap+1)
  local x=signed('gpX');local paul=signed('gpPaulLane')
  local lead=w('gpDistance')-w('gpPaul')
  local bend=r('gpBend')
  local target=bend==1 and -42 or bend==2 and 42 or 0
  local look=mode=='early' and 165 or 125
  if road>1800-look and road<1815 then target=({-36,24,-12,36})[gate]
  elseif road>4050-look and road<4060 then target=({42,-42,30,-38})[gate] end
  if lead<0 and r('gpBoardClock')==0 then target=paul end
  local hazards={}
  for i=0,1 do
   local gap=(i==0 and 406 or 555)-w('gpPackRoad')
   local pack=r('gpPack')
   local wave=(r('gpTick')+pack*19+i*67)%256;if wave>=128 then wave=255-wave end
   local lane=({{-42,6},{8,48},{46,-24},{-8,-48},{-46,34},{39,3}})[pack+1][i+1]+math.floor(wave/4)-16
   if gap>=-16 and gap<140 then table.insert(hazards,lane) end
  end
  local oil=({{-39,4,42,-15},{-12,-44,16,38},{-48,25,47,-34},{42,-28,-45,31}})[lap+1]
  for i,t in ipairs({960,2370,3460,4470}) do if t>road and t-road<150 then table.insert(hazards,oil[i]) end end
  local best=10000;local aim=target
  for _,lane in ipairs({-67,-43,-19,3,25,48,68,target}) do
   local cost=math.abs(lane-target)+math.abs(lane-x)*0.3
   for _,v in ipairs(hazards) do if math.abs(lane-v)<27 then cost=cost+100 end end
   if cost<best then best=cost;aim=lane end
  end
  target=aim
  local idx=r('gpWheelIndex')
  if idx<4 then
   local gap=({280,1470,2720,4220})[idx+1]-road
   if gap>0 and gap<(cup and (mode=='early' and 210 or 182) or lap==3 and 200 or 118) and (cup or idx~=1 or lap==3) then target=({{-30,-12,30,35},{-32,34,4,-30},{-36,8,-28,14},{36,36,-22,-30}})[lap+1][idx+1] end
  end
  d.b=true;d.left=x>target+1;d.right=x<target-1
  if r('gpHint')==9 then signal=signal+1 else signal=0 end
  d.a=lost and r('gpPaulWindowsDown')==0 and signal>=(mode=='early' and 2 or 6)
  if age==100 then seen={} end
  for _,pt in ipairs({205,312,890,1750,3930,4790}) do
   local key=lap..'-'..pt
   if road>=pt and not seen[key] then seen[key]=true;note(key..' lead '..lead);if cup then pic('cup'..key);note('rims '..r('gpRims')) elseif lost and lap==3 then pic(key) end end
  end
 end
end
