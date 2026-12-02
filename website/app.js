'use strict';
(async()=>{
 const data=await fetch('data/project.json').then(r=>{if(!r.ok)throw Error('Project data unavailable');return r.json()});
 const $=s=>document.querySelector(s), pct=v=>`${Number(v).toFixed(1)}%`, int=v=>Number(v).toLocaleString('en-US');
 const source=path=>`${data.repository}/blob/${data.source_commit}/${path}`;
 document.querySelectorAll('[data-source]').forEach(a=>{a.href=source(a.dataset.source);a.target='_blank';a.rel='noopener'});
 const snapshot=$('#snapshot-link');snapshot.href=`${data.repository}/tree/${data.source_commit}`;snapshot.textContent=data.source_commit.slice(0,7)+' · December 1, 2026';snapshot.target='_blank';snapshot.rel='noopener';
 const windowSelect=$('#window'),adjusted=$('#adjusted');
 const windowNames={all:'all dates',before_2023:'dates before 2023','2023_observed':'observed 2023','2020_2022':'2020–2022','2023_Jan_Apr':'January–April 2023'};
 function renderCountry(){
  const key=windowSelect.value;adjusted.disabled=key!=='all';if(adjusted.disabled)adjusted.checked=false;
  const weighted=adjusted.checked, rows=data.country_order.map(name=>data.country_windows.find(r=>r.geography===name&&r.window===key)).filter(Boolean);
  $('#country-chart-title').textContent=weighted?'Positive share with a common platform mix':'Positive labels among classifiable posts';
  $('#country-chart').replaceChildren();const tbody=$('#country-table tbody');tbody.replaceChildren();
  rows.forEach(r=>{
   const share=weighted?data.adjusted_positive[r.geography]:r.positive_pct;
   const row=document.createElement('div');row.className='country-row';
   row.innerHTML=`<span class="country-name">${r.geography}</span><div class="country-track" aria-hidden="true"><div class="country-fill" style="width:${share}%"></div></div><span class="country-value">${pct(share)}</span><span class="country-support">n = ${int(r.included)} · excluded ${int(r.exclude)}</span>`;
   row.setAttribute('aria-label',`${r.geography}: ${pct(share)} ${weighted?'platform-standardized':'observed'} positive share; ${int(r.included)} classifiable; ${int(r.exclude)} excluded`);$('#country-chart').append(row);
   const tr=document.createElement('tr');tr.innerHTML=`<th scope="row">${r.geography}</th><td>${int(r.positive)}</td><td>${int(r.included)}</td><td>${int(r.exclude)}</td><td>${pct(r.positive_pct)}</td>`;tbody.append(tr);
  });
  $('#country-table-caption').textContent=`Observed counts for ${windowNames[key]}. Positive shares use classifiable posts; weighted chart values do not change these counts.`;
  const max=rows.reduce((a,b)=>a.positive_pct>b.positive_pct?a:b),smallest=Math.min(...rows.map(r=>r.included));
  if(key==='all')$('#country-insight').textContent=weighted?'Using the same main-five platform weights changes each observed positive share by at most 1.19 percentage points. This does not adjust for time coverage or label interpretation.':'USA has 65.0% positive labels versus 50.8% for India. Platform weighting moves any main-country share by at most 1.19 percentage points; alternate AI labels can move a share by up to 3.92 points.';
  else $('#country-insight').textContent=`In ${windowNames[key]}, ${max.geography} has the highest observed positive share among these five groups (${pct(max.positive_pct)}; n = ${int(max.included)}). The smallest classifiable group here has ${int(smallest)} posts. These overlapping, uneven windows are descriptive—not country trends.`;
 }
 windowSelect.addEventListener('change',renderCountry);adjusted.addEventListener('change',renderCountry);renderCountry();
 const labels={majority:'Always positive',logistic:'Logistic regression',linear_svc:'Linear SVM'};
 function renderModel(mode){
  document.querySelectorAll('[data-mode]').forEach(b=>{const active=b.dataset.mode===mode;b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(active))});
  const values=mode==='test'?Object.fromEntries(Object.entries(data.test).map(([k,v])=>[k,v.macro_f1])):data.development_macro_f1;
  const order=mode==='test'?['majority','linear_svc']:['majority','logistic','linear_svc'];
  $('#model-caption').textContent=mode==='test'?'142 reserved posts · pooled macro-F1 · SVM accuracy 78.2% · archived fixed evaluation':'544 development posts · mean macro-F1 across four archived grouped folds · used for selection';
  $('#model-bars').replaceChildren();order.forEach(k=>{const row=document.createElement('div');row.className='model-row';row.innerHTML=`<div><span>${labels[k]}</span><strong>${values[k].toFixed(3)}</strong></div><div class="model-track" aria-hidden="true"><div class="model-fill ${k==='linear_svc'?'winner':''}" style="width:${values[k]*100}%"></div></div>`;row.setAttribute('aria-label',`${labels[k]} macro-F1 ${values[k].toFixed(3)}`);$('#model-bars').append(row)});
 }
 document.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>renderModel(b.dataset.mode)));renderModel('test');
 const classNotes=["Most negative errors became positive: 16 of 43 assigned-negative posts. This does not establish real-world negative-sentiment recall.","Nine neutral posts were predicted positive and two negative. A blog-post announcement was one neutral example predicted positive.","Positive posts are the largest reserved class. Four were misclassified, while many negative and neutral errors also became positive predictions."];
 data.confusion.forEach((row,i)=>{const tr=document.createElement('tr');tr.dataset.class=String(i);const th=document.createElement('th');th.scope='row';const button=document.createElement('button');button.textContent=data.classes[i][0].toUpperCase()+data.classes[i].slice(1);button.type='button';button.addEventListener('click',()=>selectClass(i));th.append(button);tr.append(th);row.forEach(v=>{const td=document.createElement('td');td.textContent=v;td.style.background=`rgba(87,6,140,${.04+v/84*.86})`;if(v>45)td.style.color='white';tr.append(td)});$('#confusion tbody').append(tr)});
 function selectClass(i){document.querySelectorAll('#confusion tbody tr').forEach((r,j)=>{r.classList.toggle('selected',i===j);r.querySelector('button').setAttribute('aria-pressed',String(i===j))});const row=data.confusion[i],n=row.reduce((a,b)=>a+b,0),right=row[i];$('#class-insight').textContent=`${right} of ${n} ${data.classes[i]} posts correctly identified (${pct(right/n*100)} recall). ${classNotes[i]}`;}
 selectClass(1);
 data.model_steps.forEach((step,i)=>{const detail=document.createElement('details');if(i===0)detail.open=true;const summary=document.createElement('summary');summary.textContent=step.title;const body=document.createElement('p');body.textContent=step.detail;const link=document.createElement('a');link.className='text-link';link.textContent='View supporting evidence';link.href=source(step.source);link.target='_blank';link.rel='noopener';detail.append(summary,body,link);$('#workflow-steps').append(detail)});
})().catch(error=>{console.error(error);const msg=document.createElement('p');msg.className='wrap insight';msg.textContent='The project data could not be loaded. Please refresh, or use the GitHub repository links to view the evidence.';document.querySelector('main').prepend(msg)});
