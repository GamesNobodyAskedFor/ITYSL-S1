local lost,seen=false,{}
local function snap(n)
 if not seen[n] then pic(n);seen[n]=true end
end
-- Use the ground positions as landmarks. Ignore the second cushion in
-- each tight pair because a single well-timed jump clears both.
local jumps={280,548,1080,1330,1770,1980,2490,2690,3060,3280,3600,3790,4280,4430,
             4770,5110,5280,5720,5870,6190,6742,6912,7242,7402,7822,7972,8262,8432,8752}
local batter={802,1560,2180,2880,3460,3970,4110,4950,5450,5570,6030,6592,7112,7562,7682,8132,8622}
function play(p,age,d,f)
 if p==38 then
  if age==16 then
   pic('loss')
   note('loss '..r('pinkHits')..' hits '..r('pinkSecs')..' seconds')
   if lost or (mode=='early' and r('pinkHits')~=3) or (mode=='late' and r('pinkSecs')~=0) then emu.stop(3);return end
   lost=true
  end
  d.start=age==30
 elseif p==37 and age==18 then
  note('win '..r('pinkHits')..' hits '..r('pinkSecs')..' seconds')
  if not lost or r('pinkHits')~=0 or not seen.retry or not seen.flash then emu.stop(4);return end
  win()
 elseif p==36 then
  local road=w('pinkRoad')
  local area=r('pinkArea')
  if not lost then
   d.right=mode=='early' or road<90
   if r('pinkHurt')>10 then snap('hurt') end
   return
  end
  if age<12 then
   if age==9 then
    assert(road==0 and r('pinkHits')==0 and r('pinkSecs')==42)
    snap('retry')
   end
   return
  end
  d.right=true
  if f%180==0 then note('road '..road..' time '..r('pinkSecs')) end
  if r('pinkPose')==36 then snap('flash') end
  if r('pinkHurt')>0 then
   snap('impact'..r('pinkHits'))
   if r('pinkHurt')==42 then note('hit at '..road) end
  end
  if road>150 and r('pinkAir')>30 then snap('air'..area) end
  if road>8392 and road<8422 then snap('pair') end
  if road>1030 and road<1050 then snap('meat') end
  if road>1230 and road<1250 then snap('shoes') end
  for _,at in ipairs(jumps) do
   local lead=mode=='early' and 66 or 43
   if at==3060 or at==4770 or at==6912 or at==8432 then lead=mode=='early' and 51 or 39 end
   if road>=at-lead and road<at-lead+4 then d.b=true end
  end
  for _,at in ipairs(batter) do
   if road>=at-(mode=='early' and 48 or 25) and road<at+20 then d.down=true end
   if math.abs(road-at)<10 then snap('slide'..area) end
  end
 end
end
