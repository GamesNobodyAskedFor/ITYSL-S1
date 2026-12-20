local lost,prevKick=false,0
local chart={'10200040','20100040','30004040','10002030','10203040','40401020',
 '20301040','30103020','12003044','20123040','40302140','12304040',
 '40120340','32014020','20431004','12030404'}
local buttons={'left','right','up','a'}
function play(p,age,d,f)
 if p==32 then
  if age==10 then
   pic('loss')
   note('loss '..r('tugMiss')..' hits '..r('tugHit'))
   if lost or r('tugMiss')~=15 then emu.stop(3);return end
   lost=true
  end
  d.start=age==22
 elseif p==31 and age==20 then
  note('hits '..r('tugHit')..' perfect '..r('tugPerfect'))
  assert(lost and r('tugHit')==68)
  win()
 elseif p==30 then
  if r('tugLead')>0 then prevKick=0;return end
  local t=r('tugTick')
  local n=r('tugPhrase')
  local kick=emu.read(0x48,emu.memType.spcDspRegisters)
  if kick>0 and prevKick==0 then note('kick '..n..' '..t..' age '..age) end
  prevKick=kick
  if not lost then
   if age==175 then pic('miss') end
   return
  end
  if n==0 and t==12 then pic('demo') end
  if n==0 and t==93 then pic('ready') end
  if n==0 and t==175 then pic('pull') end
  if n==8 and t==88 then pic('double') end
  if n==15 and t==95 then pic("encore") end
  if n==10 and t==155 then pic('combo') end
  local offset=mode=='early' and -3 or 5
  if n<4 then offset=1 end
  for i=1,8 do
   local action=tonumber(chart[n+1]:sub(i,i))
   if action>0 and t==96+12*(i-1)+offset then d[buttons[action]]=true end
  end
 end
end
