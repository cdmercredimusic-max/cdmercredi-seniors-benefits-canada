'use strict';
const $=id=>document.getElementById(id);
const money=n=>n.toLocaleString('en-CA',{style:'currency',currency:'CAD'});
const cpp=(base,age)=>base*(age<65?1-(65-age)*12*.006:1+(age-65)*12*.007);
const oas=(base,age)=>base*(1+(age-65)*12*.006);
function node(tag,text,cls){const el=document.createElement(tag);if(text)el.textContent=text;if(cls)el.className=cls;return el}
function link(a){const el=node('a','Read official government source','source');el.href=a.url;return el}
function showFeatured(){const day=Math.floor(Date.now()/86400000);const epoch=Date.UTC(2026,11,26)/86400000;const n=((day-epoch)%articles.length+articles.length)%articles.length;const a=articles[n];$('featured').replaceChildren(node('div',new Date().toLocaleDateString('en-CA',{dateStyle:'long'})+' · '+a.category,'category'),node('h3',a.title),node('p',a.body),link(a))}
function render(){const q=$('search').value.toLowerCase().trim(),c=$('category').value;const matches=articles.filter(a=>(!c||a.category===c)&&(!q||[a.title,a.body,a.category].join(' ').toLowerCase().includes(q)));$('count').textContent=matches.length+' of '+articles.length+' guides';$('library').replaceChildren();for(const a of matches){const d=node('details');const inner=node('div');inner.append(node('p',a.body),link(a));d.append(node('summary',a.title),inner);$('library').append(d)}if(!matches.length)$('library').append(node('p','No guides match. Try another search or category.'))}
for(const c of new Set(articles.map(a=>a.category))){const o=node('option',c);o.value=c;$('category').append(o)}
$('search').addEventListener('input',render);$('category').addEventListener('change',render);render();showFeatured();setInterval(showFeatured,60000);
for(const [id,min] of [['cppage',60],['oasage',65]])for(let age=min;age<=70;age++){const o=node('option',String(age));o.value=age;o.selected=age===65;$(id).append(o)}
function read(id){return Number($(id).value)}
function calcCpp(){$('cppresult').textContent=money(cpp(read('cppbase'),read('cppage')))+' per month'}
function calcOas(){$('oasresult').textContent=money(oas(read('oasbase'),read('oasage')))+' per month'}
function calcTotal(){const n=['incpp','inoas','ingis','inother'].reduce((sum,id)=>sum+read(id),0);$('totalresult').textContent=money(n)+' monthly · '+money(n*12)+' yearly'}
for(const [id,fn] of [['cppform',calcCpp],['oasform',calcOas],['totalform',calcTotal]]){$(id).addEventListener('submit',e=>{e.preventDefault();fn()});fn()}
$('font').addEventListener('click',()=>{const large=document.documentElement.style.fontSize==='22px';document.documentElement.style.fontSize=large?'18px':'22px';$('font').textContent=large?'A+ Text':'A− Text'});
fetch('source-status.json',{cache:'no-store'}).then(r=>{if(!r.ok)throw Error();return r.json()}).then(s=>{$('monitor').textContent='Official links checked '+s.checked+' (UTC): '+s.ok+' of '+s.total+' reachable. '+s.changed+' changed fingerprint(s); changes require human review. This is not a fact-check or rate update.'}).catch(()=>{});
