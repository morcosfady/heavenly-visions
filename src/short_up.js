// Pre-K Shorts uploader. Paste in the YouTube Studio page (Content > Videos) with the javascript tool.
// Progress is in localStorage.hvsh (ids "1.1.1"), lesson ids in localStorage.hvpk. Needs branch yt-up-preks.
// Run: LOG=[];runS(0,155)   then keep calling: await hold(42000)   (the page only moves while a call is attached)
window.slp=ms=>new Promise(r=>setTimeout(r,ms));
window.q=(s,r=document)=>r.querySelector(s);
window.qa=(s,r=document)=>[...r.querySelectorAll(s)];
window.isV=e=>{if(!e)return false;const b=e.getBoundingClientRect();return b.width>2&&b.height>2};
window.vis=(s,r=document)=>qa(s,r).filter(isV);
window.nt=s=>(s||'').replace(/\s+/g,' ').trim();
window.wt=async(f,ms,name)=>{ms=name==='share'?300000:name==='pl row'?120000:ms*2;const t=Date.now();while(Date.now()-t<ms){let v;try{v=await f()}catch(e){}if(v)return v;await slp(300)}throw Error('timeout '+name)};
window.BASE='https://raw.githubusercontent.com/morcosfady/heavenly-visions/yt-up-preks/';
window.S=await (await fetch(BASE+'smeta.json')).json();
window.LIDS=JSON.parse(localStorage.hvpk||'{}');
window.SD=JSON.parse(localStorage.hvsh||'{}');
window.LOG=[];window.STP='';
window.setB=async(sel,txt)=>{const e=await wt(()=>vis(sel)[0],40000,'box '+sel.slice(1,8));for(let k=0;k<4;k++){e.focus();document.execCommand('selectAll');document.execCommand('insertText',false,txt);await slp(700);if(nt(e.innerText).slice(0,30)===nt(txt).slice(0,30))return;await slp(1000)}throw Error('box text')};
window.btn=(re,r=document)=>vis('ytcp-button,tp-yt-paper-button,button',r).find(b=>re.test(nt(b.innerText)));
window.front=async i=>{const s=S[i],id=s.n+'.'+s.k;
 if(!LIDS[s.n])throw Error('no lesson id');
 STP=id+' file';const blob=await (await fetch(BASE+encodeURIComponent(s.file))).blob();if(blob.size<300000)throw Error('small file');
 const f=new File([blob],s.file,{type:'video/mp4'});
 STP=id+' open';
 if(!vis('ytcp-uploads-file-picker')[0]){const c=await wt(()=>vis('.ytcpAppHeaderCreateIcon button')[0]||vis('#create-icon')[0],20000,'create');c.click();const it=await wt(()=>vis('tp-yt-paper-item').find(x=>/^Upload videos?/.test(nt(x.innerText))),10000,'upload item');it.click()}
 const inp=await wt(()=>q('ytcp-uploads-file-picker input[type=file]'),20000,'input');await slp(600);
 const dt=new DataTransfer();dt.items.add(f);inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
 STP=id+' title';await wt(()=>vis('#title-textarea #textbox')[0],60000,'details');await slp(2500);
 const lim=vis('ytcp-uploads-dialog .error-short,.error-area').map(e=>nt(e.innerText)).join(' ');if(/limit/i.test(lim))throw Error('LIMIT '+lim.slice(0,80));
 await setB('#title-textarea #textbox',s.title);
 await setB('#description-textarea #textbox',s.desc.replace('{URL}',LIDS[s.n]));
 STP=id+' playlist';
 const tr=await wt(()=>vis('ytcp-video-metadata-playlists ytcp-text-dropdown-trigger')[0],15000,'pl');tr.click();
 const cb=await wt(()=>qa('ytcp-playlist-dialog li, ytcp-playlist-dialog label, ytcp-playlist-dialog .row').filter(isV).find(r=>nt(r.innerText).startsWith('Faith in Action')&&q('ytcp-checkbox-lit',r)),25000,'pl row');
 const ck=q('ytcp-checkbox-lit',cb);const on=()=>q('#checkbox',ck)?.getAttribute('aria-checked')==='true'||ck.hasAttribute('checked');
 if(!on()){(q('#checkbox',ck)||ck).click();await slp(600)}
 if(!on())throw Error('pl not on');
 (await wt(()=>vis('ytcp-playlist-dialog .done-button')[0],8000,'pl done')).click();await slp(900);
 if(!/Faith/.test(nt(tr.innerText)))throw Error('pl text');
 STP=id+' kids';
 (await wt(()=>q('[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]'),10000,'kids')).click();await slp(400);
 if(!vis('input#text-input[aria-label=Tags]')[0]){(await wt(()=>vis('#toggle-button')[0],10000,'more')).click();}
 const ti=await wt(()=>vis('input#text-input[aria-label=Tags]')[0],15000,'tags');
 const ai=await wt(()=>q('[name=VIDEO_HAS_ALTERED_CONTENT_NO]'),10000,'ai');ai.click();await slp(300);
 STP=id+' tags';const want=s.tags.split(',').length;const bar=ti.closest('ytcp-form-input-container')||ti.closest('ytcp-free-text-chip-bar');const nc=()=>qa('ytcp-chip',bar).length;
 for(let k=0;k<4&&nc()<want;k++){ti.focus();document.execCommand('selectAll');document.execCommand('insertText',false,s.tags+',');ti.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true}));await slp(700);ti.blur();await slp(900)}
 if(nc()<want)throw Error('tags '+nc())};
window.fin=async i=>{const s=S[i],id=s.n+'.'+s.k;
 STP=id+' next';
 for(let k=0;k<12&&!vis('#second-container-expand-button')[0];k++){const n=vis('ytcp-uploads-dialog #next-button')[0];if(n)(q('button',n)||n).click();await slp(1300)}
 (await wt(()=>vis('#second-container-expand-button')[0],5000,'sched')).click();await slp(1200);
 STP=id+' time';
 for(let k=0;k<6;k++){const z=vis('#timezone-select-button')[0];if(z&&/Chicago|Central|CST|CDT/i.test(nt(z.innerText)))break;if(!z){await slp(800);continue}z.click();await slp(2500);const c=vis('tp-yt-paper-item').find(x=>/Chicago/.test(x.innerText));if(c){c.click();await slp(1200);break}document.body.click();await slp(600)}
 const dp=await wt(()=>vis('#datepicker-trigger')[0],15000,'dp');
 for(let k=0;k<4&&!nt(dp.innerText).includes(s.date);k++){dp.click();const di=await wt(()=>vis('input[aria-label="Enter date"]')[0],8000,'date in');di.focus();di.select();document.execCommand('insertText',false,s.date);di.dispatchEvent(new Event('change',{bubbles:true}));di.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true}));await slp(1000)}
 if(!nt(dp.innerText).includes(s.date))throw Error('date '+nt(dp.innerText));
 const tm=()=>vis('#second-container input').find(x=>/[AP]M$/.test(nt(x.value)));
 for(let k=0;k<4&&nt(tm()?.value)!=='6:00 PM';k++){const t=await wt(tm,8000,'time in');t.focus();t.click();await slp(900);const o=vis('tp-yt-paper-item').find(x=>nt(x.innerText)==='6:00 PM');if(o)o.click();await slp(900)}
 if(nt(tm()?.value)!=='6:00 PM')throw Error('time');
 STP=id+' upload';
 await wt(()=>{const d=vis('ytcp-video-upload-progress,.progress-label').map(e=>nt(e.innerText)).join(' ');return d&&!/^Uploading|Uploading \d/.test(d)},240000,'upl');
 STP=id+' done';
 const db=await wt(()=>{const b=vis('#done-button')[0];return b&&nt(b.innerText)==='Schedule'&&b},20000,'done label');
 if(!nt(dp.innerText).includes(s.date)||nt(tm().value)!=='6:00 PM')throw Error('recheck');
 (q('button',db)||db).click();await shr(i)};
// "Video published" + raw file name in the pop-up is a display glitch: the Short is still Scheduled (checked Jan 1). Verify in the list anyway.
window.shr=async i=>{const s=S[i],id=s.n+'.'+s.k,key=nt(s.title).slice(0,20),fk=s.file.replace('.mp4','').replace(/[._]/g,' ');
 const sh=await wt(()=>{const g=btn(/^Got it$/);if(g)g.click();return qa('ytcp-video-share-dialog,ytcp-uploads-still-processing-dialog').filter(d=>vis('tp-yt-paper-dialog,#dialog',d).length).find(d=>{const t=nt(d.innerText);return (/will be (set to )?public|Video published/i.test(t)&&t.includes(key))||(/Video published/.test(t)&&t.includes(fk))})},60000,'share');
 await slp(800);const x=vis('#close-button,#close-icon-button',sh)[0]||btn(/^Close$/,sh);if(x)(q('button',x)||x).click();
 await slp(1800);SD[id]=1;localStorage.hvsh=JSON.stringify(SD);LOG.push(id+' scheduled '+s.date)};
window.clr=async()=>{for(const sh of qa('ytcp-video-share-dialog').filter(d=>vis('tp-yt-paper-dialog,#dialog',d).length)){const x=vis('#close-button,#close-icon-button',sh)[0]||btn(/^Close$/,sh);if(x){(q('button',x)||x).click();await slp(500)}}};
window.runS=async(a,b)=>{let bad=0;for(let i=a;i<=b;i++){if(SD[S[i].n+'.'+S[i].k])continue;await clr();await slp(1200);try{await front(i);await fin(i);bad=0}catch(e){LOG.push('ERR '+STP+' '+String(e.message).slice(0,70));if(/ (file|open)$/.test(STP)&&++bad<3){await clr();await slp(3000);i--;continue}break}}LOG.push('END')};
window.hold=async(ms=40000)=>{const t=Date.now();while(Date.now()-t<ms){await slp(400);if(/END/.test(LOG[LOG.length-1]||''))break}return [LOG[LOG.length-1]||'',STP,Object.keys(SD).length]};
[S.length,Object.keys(SD).length]
