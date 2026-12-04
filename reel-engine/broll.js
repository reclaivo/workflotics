(function(){
const pw=document.getElementById('pw');
const bro=document.createElement('div');bro.id='broll';bro.style.cssText='position:absolute;left:0;top:0;width:1500px;height:1080px;z-index:3;display:none;overflow:hidden;background:radial-gradient(900px 700px at 45% 45%,#2a0b52,#07040d 75%)';
pw.appendChild(bro);
const E=(a,b,t)=>Math.max(0,Math.min(1,(t-a)/(b-a)));const eo=x=>1-Math.pow(1-x,3);const sp=x=>x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
function el(par,css,html){const d=document.createElement('div');d.style.cssText='position:absolute;'+(css||'');if(html!=null)d.innerHTML=html;par.appendChild(d);return d}
const S={};
// chat
S.chat=(()=>{const r=el(bro,'inset:0');const ph=el(r,'left:430px;top:110px;width:560px;height:800px;border-radius:56px;background:#0d0a18;border:3px solid rgba(255,255,255,.18);box-shadow:0 0 120px rgba(136,2,246,.5);overflow:hidden');
 el(ph,'left:0;right:0;top:0;height:96px;background:linear-gradient(90deg,#4b12a8,#8802f6);color:#fff;font:700 34px "Space Grotesk",sans-serif;padding:30px 36px','Workflotics chat <span style="float:right;font-size:26px;opacity:.85">2:04 AM</span>');
 const M=[['u','Hi, are you open today?'],['a','Yes! How can I help?'],['u','Can I book tomorrow at 3 PM?'],['a','Done. Booked for 3 PM ✓']];const b=M.map((m,i)=>{const d=el(ph,(m[0]=='u'?'right:30px;background:#2d2a45;':'left:30px;background:linear-gradient(135deg,#8802f6,#5b21d6);')+'top:'+(130+i*150)+'px;max-width:400px;padding:22px 28px;border-radius:30px;color:#fff;font:600 32px "Space Grotesk",sans-serif;opacity:0',m[1]);return d});
 const ty=el(ph,'left:30px;top:560px;padding:20px 28px;border-radius:30px;background:#2d2a45;color:#c486ff;font:700 40px "Space Grotesk",sans-serif;opacity:0','•••');
 return {r,u(lt){b.forEach((d,i)=>{const a=.2+i*.75,k=E(a,a+.35,lt);d.style.opacity=k;d.style.transform='translateY('+((1-eo(k))*30)+'px) scale('+(.9+.1*sp(k))+')'});ty.style.opacity=0}}})();
// stat
S.stat=(()=>{const r=el(bro,'inset:0;text-align:center');const ring=el(r,'left:420px;top:150px;width:660px;height:660px');ring.innerHTML='<svg width="660" height="660" viewBox="0 0 660 660"><circle cx="330" cy="330" r="290" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="22"/><circle id="sr" cx="330" cy="330" r="290" fill="none" stroke="#c486ff" stroke-width="22" stroke-linecap="round" stroke-dasharray="1822" stroke-dashoffset="1822" transform="rotate(-90 330 330)"/></svg>';
 const n=el(r,'left:0;right:0;top:350px;font:700 190px "Space Grotesk",sans-serif;color:#fff');const l=el(r,'left:0;right:0;top:570px;font:600 36px "Space Grotesk",sans-serif;color:#c486ff;letter-spacing:3px;text-transform:uppercase','messages answered');
 return {r,u(lt,d){const k=eo(E(.1,2.2,lt));n.textContent=Math.round(1248*k).toLocaleString();ring.querySelector('#sr').style.strokeDashoffset=1822*(1-.86*k)}}})();
// bars
S.bars=(()=>{const r=el(bro,'inset:0');el(r,'left:0;right:0;top:130px;text-align:center;font:700 56px "Space Grotesk",sans-serif;color:#fff','Faster replies, more bookings');const H=[260,340,430,540,660];const bs=H.map((h,i)=>{const d=el(r,'left:'+(330+i*170)+'px;bottom:230px;width:120px;height:0;border-radius:18px 18px 0 0;background:linear-gradient(180deg,#c486ff,#6d1bd6);box-shadow:0 0 40px rgba(136,2,246,.6)');el(r,'left:'+(330+i*170)+'px;bottom:170px;width:120px;text-align:center;font:600 28px "Space Grotesk",sans-serif;color:#bfa8e8',['Mon','Tue','Wed','Thu','Fri'][i]);return d});
 const ar=el(r,'left:330px;top:220px;font:700 80px "Space Grotesk",sans-serif;color:#6bffb0;opacity:0','+212%');
 return {r,u(lt){bs.forEach((d,i)=>{d.style.height=(H[i]*eo(E(.1+i*.22,.9+i*.22,lt)))+'px'});ar.style.opacity=E(1.4,1.8,lt)}}})();
// night
S.night=(()=>{const r=el(bro,'inset:0;');const st=[];for(let i=0;i<46;i++)st.push(el(r,'left:'+((i*313)%1500)+'px;top:'+((i*137)%560)+'px;width:'+(3+i%4)+'px;height:'+(3+i%4)+'px;border-radius:50%;background:#fff'));
 el(r,'left:1080px;top:110px;width:150px;height:150px;border-radius:50%;background:#f1e8ff;box-shadow:0 0 90px rgba(196,134,255,.8)');
 const c=el(r,'left:0;right:0;top:300px;text-align:center;font:700 230px "Space Grotesk",sans-serif;color:#fff;text-shadow:0 0 60px rgba(136,2,246,.8)','2:00 AM');
 const N=['New booking ✓','Reply sent ✓','Lead captured ✓'].map((t,i)=>el(r,'left:'+(450+i*30)+'px;top:'+(640+i*120)+'px;padding:22px 40px;border-radius:26px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.3);color:#fff;font:700 40px "Space Grotesk",sans-serif;opacity:0',t));
 return {r,u(lt){st.forEach((s,i)=>s.style.opacity=.3+.7*Math.abs(Math.sin(lt*2+i)));N.forEach((n,i)=>{const k=E(.5+i*.6,.9+i*.6,lt);n.style.opacity=k;n.style.transform='translateX('+((1-eo(k))*-120)+'px)'})}}})();
// flow
S.flow=(()=>{const r=el(bro,'inset:0');const L=['Enquiry','Reply','Booking','Follow-up'];const X=[210,520,830,1140];
 const svg=el(r,'left:0;top:0;width:1500px;height:1080px');svg.innerHTML='<svg width="1500" height="1080"><g stroke="rgba(196,134,255,.7)" stroke-width="6" stroke-dasharray="14 12" fill="none">'+X.slice(0,3).map((x,i)=>'<line x1="'+(x+110)+'" y1="540" x2="'+(X[i+1])+'" y2="540"/>').join('')+'</g></svg>';
 const nd=L.map((t,i)=>{const d=el(r,'left:'+X[i]+'px;top:430px;width:220px;height:220px;border-radius:40px;background:linear-gradient(135deg,#2d1170,#14082c);border:3px solid #c486ff;box-shadow:0 0 50px rgba(136,2,246,.6);color:#fff;font:700 38px "Space Grotesk",sans-serif;text-align:center;line-height:220px;opacity:0',t);return d});
 const dot=el(r,'width:34px;height:34px;border-radius:50%;background:#6bffb0;box-shadow:0 0 30px #6bffb0;top:523px;left:0');
 return {r,u(lt){nd.forEach((d,i)=>{const k=E(.1+i*.3,.5+i*.3,lt);d.style.opacity=k;d.style.transform='scale('+sp(k)+')'});const p=((lt*.55)%1);dot.style.left=(X[0]+110+p*(X[3]-X[0]))+'px'}}})();
// big
S.big=(()=>{const r=el(bro,'inset:0;text-align:center');const rings=[0,1,2].map(i=>el(r,'left:'+(750-300-i*90)+'px;top:'+(540-300-i*90)+'px;width:'+(600+i*180)+'px;height:'+(600+i*180)+'px;border-radius:50%;border:4px solid rgba(196,134,255,'+(.5-i*.12)+')'));
 const t=el(r,'left:0;right:0;top:330px;font:700 300px "Space Grotesk",sans-serif;color:#fff;text-shadow:0 0 80px rgba(136,2,246,.9)','24/7');el(r,'left:0;right:0;top:670px;font:600 52px "Space Grotesk",sans-serif;color:#c486ff;letter-spacing:6px;text-transform:uppercase','always on, always replying');
 return {r,u(lt){rings.forEach((g,i)=>{const k=(lt*.6+i*.33)%1;g.style.transform='scale('+(.7+k*.7)+')';g.style.opacity=1-k});t.style.transform='scale('+(1+.04*Math.sin(lt*5))+')'}}})();
const BG={night:'linear-gradient(180deg,#0b0620,#2a0b52 70%,#07040d)'};const SC={chat:.9,stat:.88,bars:.9,night:.9,flow:.82,big:.88};
window.BROLL=function(show,name,lt,d){bro.style.display=show?'block':'none';if(!show)return;bro.style.background=BG[name]||'radial-gradient(900px 700px at 35% 45%,#2a0b52,#07040d 75%)';S[name].r.style.transformOrigin='750px 540px';S[name].r.style.transform='translateX('+(name=='flow'?-300:-260)+'px) scale('+SC[name]+')';Object.keys(S).forEach(k=>S[k].r.style.display=k==name?'block':'none');S[name].u(lt,d)}
})();
