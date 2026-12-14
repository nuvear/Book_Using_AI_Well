'use strict';
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
const escapeText=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const text=escapeText, storageKey='uaw.author.v1', statuses=['Pending','Approved','Changes requested','Rejected']
let items=[],edition='',state={},kind='All',selected,rows=[],timer,stored=true
const current=()=>state[selected.id],today=()=>new Date().toLocaleDateString('sv-SE'), stamp=()=>new Date().toISOString()
const badge=status=>'<span class="status '+status.split(' ')[0].toLowerCase()+'">'+status+'</span>'
const empty=x=>({version:x.version,status:'Pending',draft:x.proposal,notes:'',evidence:'',date:'',url:x.source?.url||'',history:[]})
function notify(message){$('#toast').textContent=message;clearTimeout(timer);timer=setTimeout(()=>$('#toast').textContent='',3200)}
function save(){
 try{localStorage.setItem(storageKey,JSON.stringify(state))}
 catch{stored=false;$('#local').className='warn';$('#local').textContent='Storage unavailable. Export your review before leaving this page.'}
}
function loadState(data){
 const next={}
 for(const x of items){
  const v=data[x.id]
  if(!v){next[x.id]=empty(x);continue}
  if(!statuses.includes(v.status)||!Array.isArray(v.history)||!['draft','notes','evidence','date','url','version'].every(k=>typeof v[k]==='string')||!v.history.every(h=>h&&typeof h.when==='string'&&typeof h.status==='string'))throw Error('Invalid record')
  next[x.id]=v.version===x.version?{...empty(x),...v}:{...empty(x),history:[...v.history,{...v,history:undefined,when:stamp(),status:'Previous version · '+v.status}]}
  const a=next[x.id],last=a.history.at(-1)
  if(a.status!=='Pending'&&(!last||last.status!==a.status||['draft','date','url','version','evidence'].some(k=>last[k]!==a[k])))a.status='Pending'
 }
 return next
}
function totals(){
 const n=statuses.map(s=>items.filter(x=>state[x.id].status===s).length)
 $('#count').textContent=(items.length-n[0])+' of '+items.length+' reviewed'
 $('#progress').value=items.length-n[0]
 $('#totals').textContent=n[1]+' approved · '+n[2]+' to revise · '+n[3]+' rejected'
}
function list(){
 const q=$('#query').value.trim().toLowerCase(),status=$('#status').value,provider=$('#provider').value
 rows=items.filter(x=>(kind==='All'||x.kind===kind)&&(!provider||provider===x.group)&&(!status||state[x.id].status===status)&&[x.title,x.group,x.before,x.proposal,x.id,x.source?.locator,state[x.id].draft,state[x.id].notes].join(' ').toLowerCase().includes(q))
 $('#matches').textContent=rows.length+' of '+items.length+' items'
 $('#list').innerHTML=rows.map(x=>'<button class="entry" data-id="'+x.id+'" aria-current="'+(selected===x)+'"><span class="line"><small>'+text(x.group)+'</small>'+badge(state[x.id].status)+'</span><b>'+text(x.title)+'</b></button>').join('')||'<p class="empty">No matches. Clear the filters to see all proposals.</p>'
 totals()
}
function choose(x,scroll=false){
 selected=x
 list()
 if(!x){$('#detail').innerHTML='<p>No proposals match these filters.</p>';return}
 history.replaceState(null,'','#'+x.id)
 const d=current(),platform=x.kind==='Platform',i=rows.indexOf(x)
 const refs=(x.id==='preface'?'<button id="followUp">Review Appendix G</button>':'')+Object.entries(x.links).map(([k,u])=>'<a href="'+text(u)+'" target="_blank" rel="noopener">'+text(k)+'</a>').join('')
 $('#detail').innerHTML=`
 <div class="line"><span class="eyebrow">${x.kind} · ${text(x.group)}</span><div class="paging"><button id="prev" ${i<=0?'disabled':''}>Previous</button><span>${i+1} / ${rows.length}</span><button id="next" ${i+1>=rows.length?'disabled':''}>Next</button></div></div>
 <h2>${text(x.title)}</h2><div id="decision">${badge(d.status)}</div><div class="links">${refs}</div>
 <h3>${x.revised?'Previous draft':platform?'First-edition claim':x.id==='drce'||['preface','credits','bio','disclosure'].includes(x.id)?'Placement':'Current passage or treatment'}</h3>${x.revised?'<details><summary>Compare with the earlier wording</summary><div class="context">'+text(x.before)+'</div></details>':'<div class="context">'+text(x.before)+'</div>'}
 ${platform?`<h3>Source and scope</h3><div class="source">${text(x.source.locator)}<small>Edition check · ${text(x.record.checked)} &nbsp; Link check · ${text(x.source.linkChecked)}<br>Revision ${x.record.revision} · Review due ${text(x.record.reviewDue)} · Chapters ${text(x.record.chapters)}</small>${x.source.url?'<a href="'+text(x.source.url)+'" target="_blank" rel="noopener noreferrer">Open provider page</a>':''}</div><p class="hint">Check every part of the claim. A working link alone does not verify it. Edit the text or confirm it unchanged.</p>`:''}
 <div class="line"><h3><label for="draft">Proposed wording</label></h3><button id="original">Restore wording</button></div>
 <textarea class="draft" id="draft" rows="${Math.max(5,Math.min(19,Math.ceil(d.draft.length/73)+d.draft.split('\n').length))}"></textarea>
 ${x.note?'<p class="hint">'+text(x.note)+'</p>':''}
 ${platform?`<label>Evidence URL<input type="url" id="url" placeholder="https://"></label><label>Claim verified on<input id="date" type="date" max="${today()}"></label><label>Evidence and applicable scope<textarea id="evidence" rows="3" placeholder="Record the supporting passage, plan, model, region and any limitations."></textarea></label>`:''}
 <label>Author notes<textarea id="notes" rows="3" placeholder="Leave feedback or explain your decision."></textarea></label>
 <p class="hint" id="feedback" role="status"></p>
 <div class="actions"><button data-choice="Approved" class="approve">Approve</button><button data-choice="Changes requested">Request changes</button><button data-choice="Rejected" class="reject">Reject</button><button data-choice="Pending">Reopen</button></div>
 <details id="audit"><summary>Decision history</summary><div></div></details>`
 for(const k of ['draft','notes','date','evidence','url']){
  const el=$('#'+k);if(!el)continue
  el.value=d[k]
  el.oninput=()=>{
   d[k]=el.value
   let reopened=false
   if(k!=='notes'&&d.status!=='Pending'){
    d.status='Pending';record('Pending');reopened=true;list();notify('Edited proposal reopened for review')
   }
   d.modified=stamp();save();updateStatus(reopened?'Wording or evidence changed. Review again.':stored?'Saved in this browser.':'In memory only.')
  }
 }
 if($('#followUp'))$('#followUp').onclick=()=>{$('#clear').click();choose(items.find(y=>y.id==='drce'),true)}
 $('#original').onclick=()=>{if(d.draft!==x.proposal&&confirm('Restore the original proposal and discard wording edits?')){$('#draft').value=x.proposal;$('#draft').oninput()}}
 $('#prev').onclick=()=>choose(rows[i-1],true)
 $('#next').onclick=()=>choose(rows[i+1],true)
 all('[data-choice]').forEach(b=>b.onclick=()=>decide(b.dataset.choice))
 updateStatus()
 const el=$('.entry[aria-current=true]'),box=$('#list')
 if(el){const top=el.getBoundingClientRect().top-box.getBoundingClientRect().top;if(top<0||top+el.offsetHeight>box.clientHeight)box.scrollTop+=top}
 if(scroll){$('#detail').focus({preventScroll:true});$('#detail').scrollIntoView({block:'start'})}
}
function record(status){
 const d=current()
 d.status=status;d.modified=stamp()
 d.history.push({...d,history:undefined,when:d.modified})
}
function updateStatus(message=''){
 const d=current()
 $('#decision').innerHTML=badge(d.status)
 $('#feedback').textContent=message
 $('#feedback').className='hint'
 all('[data-choice]').forEach(b=>b.disabled=b.dataset.choice===d.status)
 $('#audit summary').textContent='Decision history ('+d.history.length+')'
 $('#audit div').innerHTML=d.history.slice().reverse().map(h=>'<div class="audit"><b>'+text(h.status)+'</b> · '+text(new Date(h.when).toLocaleString())+'<p>'+text(h.draft)+'</p>'+text([h.date,h.url,h.evidence,h.notes].filter(Boolean).join('\n'))+'</div>').join('')||'No decisions yet.'
}
function decide(status){
 const d=current(),x=selected,following=rows[rows.indexOf(x)+1]||rows[rows.indexOf(x)-1]
 function fail(k,m){$('#feedback').textContent=m;$('#feedback').className='warn';$('#'+k).focus();notify(m)}
 if(status==='Approved'){
  if(!d.draft.trim())return fail('draft','Enter proposed wording first.')
  if(x.kind==='Platform'){
   try{if(new URL(d.url).protocol!=='https:')throw Error()}catch{return fail('url','Enter a valid HTTPS evidence URL.')}
   if(!d.date||!$('#date').checkValidity()||d.date>today())return fail('date','Enter a verification date no later than today.')
   if(!d.evidence.trim())return fail('evidence','Record what the source confirms before approving.')
  }
 }
 if(status==='Changes requested'&&!d.notes.trim())return fail('notes','Describe the requested changes in Author notes.')
 record(status);save();list()
 choose(rows.includes(x)?x:rows.includes(following)?following:rows[0],true)
 notify(x.title+' · '+status)
}
function filter(){
 list();choose(rows[0]);$('#list').scrollTop=0
}
function tab(value){
 kind=value;$('#provider').hidden=kind!=='Platform';$('#provider').value=''
 all('[data-kind]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.kind===kind)))
 filter()
}
function download(data,name,type){
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([data],{type}));a.download='Using-AI-Well-'+today()+'-'+name
 a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
}
function backup(){
 const bundle={format:'using-ai-well-review/1',edition,exported:stamp(),decisions:state,proposals:items}
 const report=items.map(x=>{
  const d=state[x.id]
  return [d.status.toUpperCase()+' · '+x.title,x.group+' · '+x.id,'Original',x.before,'Proposed',d.draft,d.url,d.date,d.evidence,d.notes?'Author notes\n'+d.notes:'',d.modified].filter(Boolean).join('\n\n')
 }).join('\n\n────────────────────\n\n')
 $('#pop').innerHTML='<h2>Export review</h2><p>These files contain your private notes. The backup includes all drafts, decisions and their history.</p><button id="json">Download JSON backup</button><button id="report">Download readable report</button>'
 $('#json').onclick=()=>download(JSON.stringify(bundle,null,2),'review.json','application/json')
 $('#report').onclick=()=>download('Using AI Well · '+edition+'\n'+$('#count').textContent+'\n\n'+report,'review.txt','text/plain')
 $('dialog').showModal()
}
async function start(){
 const res=await fetch('queue.json',{cache:'no-store'})
 if(!res.ok)throw Error()
 const data=await res.json();items=data.items;edition=data.edition
 $('#edition').textContent='Private preview · '+edition
 let saved={}
 try{saved=JSON.parse(localStorage.getItem(storageKey)||'{}')}catch{stored=false}
 state=loadState(saved);save()
 $('#provider').innerHTML='<option value="">All providers</option>'+[...new Set(items.filter(x=>x.kind==='Platform').map(x=>x.group))].map(x=>'<option>'+text(x)+'</option>').join('')
 all('[data-kind]').forEach(b=>b.onclick=()=>tab(b.dataset.kind))
 $('#list').onclick=e=>{const el=e.target.closest('[data-id]');if(el)choose(items.find(x=>x.id===el.dataset.id),true)}
 $('#query').oninput=$('#provider').onchange=$('#status').onchange=filter
 $('#clear').onclick=()=>{$('#query').value=$('#status').value='';tab('All')}
 $('#backup').onclick=backup;$('.close').onclick=()=>$('dialog').close()
 $('#restore').onclick=()=>$('#file').click()
 $('#file').onchange=async e=>{
  try{
   const file=e.target.files[0];if(!file)return
   const b=JSON.parse(await file.text())
   if(b.format!=='using-ai-well-review/1'||!b.decisions||!items.some(x=>b.decisions[x.id]))throw Error()
   const next=loadState(b.decisions)
   if(confirm('Replace the review saved in this browser with this backup? Changed proposals will reopen.')){state=next;save();$('#clear').click();notify('Review restored')}
  }catch{notify('Invalid review backup. Nothing was restored.')}finally{e.target.value=''}
 }
 choose(items.find(x=>x.id===location.hash.slice(1))||items[0])
}
start().catch(()=>{$('#detail').innerHTML='<p>Could not load the review. <a href="./">Retry</a> or <a href="../">return to the book</a>.</p>'})
