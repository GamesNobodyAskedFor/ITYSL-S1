-- Load a completed season with one record and use only Level Select to
-- try to improve it. The other record and campaign index must survive.
local route=play
function play(p,age,d,f)
 if p==23 then
  d.right=age==10 or age==20 or age==30
  if age==44 then
   assert(r('selection')==3)
   pic('best')
   d.a=true
  end
 else route(p,age,d,f) end
end
