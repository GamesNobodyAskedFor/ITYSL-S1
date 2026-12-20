local lost=false
local seen={}
local function snap(n)
 if not seen[n] then pic(n);seen[n]=true end
end
function play(p,age,d,f)
 local heat=r('hogHeat')
 if p==29 then
  if age==10 then
   snap('loss')
   if lost or heat~=3 then emu.stop(3);return end
   lost=true
  end
  d.start=age==20
 elseif p==28 and age==18 then
  assert(lost and seen.full and seen.retry)
  win()
 elseif p==27 then
  if age==12 then snap(lost and 'retry' or 'race') end
  if r('hogWait')>0 then snap('heat'..heat);return end
  if f%120==0 then note(heat..' '..r('hogScore')..' '..r('hogScore',1)..' '..r('hogScore',2)) end
  if heat==3 and not lost then
   d.a=f%6==0
   if r('hogStun')==23 then snap('burp') end
   return
  end
  if r('hogFull')==3 then
   if r('hogGulp')==13 then snap('full') end
   d.b=true
  else
   local tap=mode=='early' and r('hogLow')*2 or (r('hogHigh')-3)*2
   d.a=r('hogTick')==tap
   if d.a then snap('target'..heat) end
   if r('hogChew',1)==10 then snap('chomp'..heat) end
  end
 end
end
