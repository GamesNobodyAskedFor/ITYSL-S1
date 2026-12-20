emu.addEventCallback(function()
 f=f+1
 if f>35000 then note('timeout');emu.stop(3);return end
 if f<150 then return end
 local p=r('phase');local d={}
 if f%3==0 then listen() end
 if p~=prev then age=0;prev=p;note('phase '..p) end
 age=age+1
 if records and p==0 then
  d.up=age==15
  d.start=age==30
 elseif legacyBiker and p==0 and f<240 then
  d.down=age==15
  d.start=age==30
 elseif legacyBiker and p==23 then
  d.down=age==10
  d.right=age==20 or age==30
  if age==42 then
   assert(r('selection')==6)
   pic('next')
   d.a=true
  end
 elseif p==0 or p==1 then d.start=age>=15 and age%5<2
 else play(p,age,d,f) end
 emu.setInput(d,0)
end,emu.eventType.inputPolled)
