local lost,seen=false,{}
local skip=false
local prevRoad,prevTown
local function snap(key)
 if not seen[key] then pic(key);seen[key]=true end
end
function play(p,age,d,f)
 if p==26 then
  if age==10 then
   local block=r('bikeBlock')
   note('crash on block '..block..' at '..w('bikeRoad'))
   snap('loss')
   if lost or block~=(mode=='early' and 0 or 4) or r('bikeSecs')==0 then emu.stop(3);return end
   lost=true
   skip=mode=='late'
  end
  d.start=age==20
 elseif p==25 and age==20 then
  assert(lost and seen.found4 and seen.pair5 and seen.pair6 and seen.retry and seen.steady)
  note('seconds left '..r('bikeSecs'))
  win()
 elseif p==24 then
  local n=r('bikeBlock')
  local road=w('bikeRoad')
  local y=r('bikeY')
  if n==6 and road>=400 and road<500 then
   -- Sample the live HDMA table at full throttle.
   local function reg(a) return emu.read(a,emu.memType.snesDebug) end
   local ptr=reg(0x4362)+256*reg(0x4363)+65536*reg(0x4364)
   local town=reg(ptr+1)+256*reg(ptr+2)
   assert(reg(ptr+4)==0 and reg(ptr+5)==0)
   if prevRoad then
    assert(road-prevRoad==6 and (town-prevTown)%512==1)
   else
    snap('steady')
   end
   prevRoad,prevTown=road,town
  end
  if lost and not seen.retry then
   if age<8 then return end
   assert(n==0 and road==0 and r('bikeGot')==0 and r('bikeSecs')==45 and y==172)
   snap('retry')
  end
  d.b=true
  if not lost and mode=='early' then return end
  if f%150==0 then note(n..' road '..road..' y '..y..' jump '..r('bikeJump')) end
  if road>72 then snap('block'..n) end
  if r('bikeAir')>40 then snap('air'..n) end
  if r('bikeGot')==1 and road>268 then snap('found'..n) end
  local lead=mode=='early' and 51 or 33
  local function hop(x)
   if road>=x-lead and road<x-lead+6 then d.a=true end
  end
  -- Skip both sightings once. Stay near to bypass the second-half ramp.
  if skip then
   if road>1610 then skip=false
   else
    d.up=road<400
    d.down=road>=400
    hop(532);hop(1080);hop(1550)
    return
   end
  end
  if n>=5 then
   local top
   if n==5 then
    top=road<300 or road>1200
    hop(720);hop(1520)
   else
    top=road>285 and road<1220
    hop(756);hop(1510)
   end
   if r('bikeGot')==2 then snap('pair'..n) end
   d.up=top and y>144
   d.down=not top and y<172
   return
  end
  local top=n==1 or n==3
  if n==0 and road>250 then top=true end
  if n==1 and road>300 then top=false end
  if n==2 and road>318 and road<426 then top=true end
  if n>=3 and road>290 then top=not top end
  hop(({700,713,730,716,710})[n+1])
  if road>820 then
   if n==0 then top=road>970 and road<1320
   elseif n==1 then top=road<980
   elseif n==2 then top=road<1170 or road>1320;hop(915)
   elseif n==3 then top=road<1190 or road>1310
   else top=road<960 or road>1240;hop(915) end
  end
  d.up=top and y>144
  d.down=not top and y<172
  local last=({1550,1490,1560,1540,1510})[n+1]
  if road>last-140 and road<last-60 then snap('fence'..n) end
  if lost or n~=4 then hop(last) end
 end
end
