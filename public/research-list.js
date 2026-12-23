/* Research page: search and filters (one topic, or the computer-assisted papers) over the list. Without this script the full list still works. */
{
const $=id=>document.getElementById(id),fold=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const list=$('plist'),lines=[...list.querySelectorAll('details.pl')],secs=[...list.querySelectorAll('section.cat')],chips=[...$('chips').children];
const text=new Map(lines.map(l=>[l,fold(l.textContent+' '+l.closest('section').querySelector('h2').textContent)]));
let topic='';
function apply(){
 const words=fold($('q').value).split(/\s+/).filter(Boolean),hit=l=>words.every(w=>text.get(l).includes(w)),on=l=>hit(l)&&(topic!=='computer'||'computer' in l.dataset);
 let shown=0;const count={'':0,computer:lines.filter(l=>'computer' in l.dataset&&hit(l)).length};
 secs.forEach(s=>{const ls=lines.filter(l=>s.contains(l)),n=ls.filter(on).length,all=ls.filter(hit).length;count[s.id]=all;count['']+=all;
  s.hidden=!n||(topic&&topic!=='computer'&&s.id!==topic);if(!s.hidden)shown+=n;
  ls.forEach(l=>l.hidden=!on(l));s.querySelector('h2 span').textContent=n});
 for(const col of list.querySelectorAll(':scope>div'))col.hidden=[...col.children].every(s=>s.hidden);
 list.classList.toggle('one',[...list.querySelectorAll(':scope>div')].some(c=>c.hidden));
 chips.forEach(b=>{b.setAttribute('aria-pressed',b.dataset.t===topic);b.querySelector('i').textContent=count[b.dataset.t]});
 $('count').textContent=shown+(shown===1?' paper':' papers');$('none').hidden=shown>0;
}
function reset(){topic='';$('q').value='';apply()}
$('q').addEventListener('input',apply);
$('chips').addEventListener('click',e=>{const b=e.target.closest('button');if(b){topic=b.dataset.t;apply()}});
$('reset').addEventListener('click',()=>{reset();$('q').focus()});
// One line open at a time; the line just clicked stays where it is on the screen.
list.addEventListener('toggle',e=>{const l=e.target;if(!l.matches('details.pl')||!l.open)return;
 const y=l.getBoundingClientRect().top;lines.forEach(o=>{if(o!==l)o.open=false});scrollBy(0,l.getBoundingClientRect().top-y);
 if(location.hash.slice(1)!==l.id)history.replaceState(null,'','#'+l.id)},true);
// Links to #slug (also of a merged paper) open the line.
function go(){const t=location.hash.length>1&&$(decodeURIComponent(location.hash.slice(1))),l=t&&t.closest('details.pl');if(l){if(l.hidden||l.closest('section').hidden)reset();l.open=true;l.scrollIntoView({block:'nearest'})}}
addEventListener('hashchange',go);
$('lbar').hidden=false;go();
}
