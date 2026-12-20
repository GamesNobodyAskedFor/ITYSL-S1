-- Early has six clears, late has all thirteen. Check the D-pad and both page buttons.
local step=1
local actions={
 {0,mode=='early' and 'down' or 'up'},
 {0,'a'}, {23,'right',0,'gallery'}, {23,'right',1}, {23,'right',2},
 {23,'down',3}, {23,'left',7,'hog'}, {23,'up',6,'biker'}, {23,'down',2}, {23,'right',6}, {23,mode=='early' and 'a' or 'right',7}
}
if mode=='early' then
 table.insert(actions,{23,'left',7,'locked'})
 table.insert(actions,{23,'left',6,'next'})
 table.insert(actions,{23,'start',5})
else
 table.insert(actions,{23,'right',8,'tug'})
 table.insert(actions,{23,'right',9,'wilson'})
 table.insert(actions,{23,'right',10,'pink'})
 table.insert(actions,{23,'right',11,'carol'})
 table.insert(actions,{23,'right',12,'hotdog'})
 table.insert(actions,{23,'r',0})
 table.insert(actions,{23,'l',8})
 table.insert(actions,{23,'left',0})
 table.insert(actions,{23,'a',12})
end
local target=mode=='early' and 5 or 12
for _,a in ipairs({{1,'start',target,'card'},{mode=='early' and 20 or 42,'select',target,'replay'},
 {23,'b',target,'returned'},{0,nil,nil,'back'}}) do table.insert(actions,a) end
emu.addEventCallback(function()
 f=f+1
 if f<150 then return end
 if f>4500 then note("gallery timeout");emu.stop(3);return end
 local d={}
 if (f-150)%100==0 then
  local a=actions[step]
  -- launchLevel temporarily enters MENU while the SPC uploads the track.
  if a[4]=='replay' and r('phase')==0 then return end
  note(step..' phase '..r('phase')..' selected '..r('selection'))
  if a[4] then pic(a[4]) end
  if r('phase')~=a[1] or (a[3] and r('selection')~=a[3]) then emu.stop(3);return end
  if not a[2] then
   assert(emu.read(0x700002,emu.memType.snesDebug)==idx)
   assert(emu.read(0x700003,emu.memType.snesDebug)==((1<<idx)-1)%256)
   assert(emu.read(0x700004,emu.memType.snesDebug)==((1<<idx)-1)//256)
   note('WIN');emu.stop(0);return
  end
  d[a[2]]=true
  step=step+1
 end
 emu.setInput(d,0)
end,emu.eventType.inputPolled)
