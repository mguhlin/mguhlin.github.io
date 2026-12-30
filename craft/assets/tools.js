'use strict';
const pick=s=>document.querySelector(s);
if(pick('#tools')){
 const list=[...document.querySelectorAll('#items li')], q=pick('#q'), level=pick('#level'), count=pick('#count');
 function filter(){
  const words=q.value.toLowerCase().trim().split(/\s+/);
  const matches=list.filter(li=>{
   li.hidden=(level.value&&li.dataset.level!==level.value)||!words.every(w=>(li.textContent+' '+li.dataset.key).toLowerCase().includes(w));
   return !li.hidden;
  });
  count.textContent=matches.length?matches.length+' of '+list.length+' tools':'No matches. Try a shorter search or select all levels.';
  pick('#random').disabled=!matches.length;
  return matches;
 }
 q.oninput=level.onchange=filter;
 pick('#random').onclick=()=>{const a=filter(); if(a.length)location.href=a[Math.floor(Math.random()*a.length)].querySelector('a').href};
 pick('#reset').onclick=()=>{level.value=q.value='';filter();q.focus()};
 pick('#swap').onclick=()=>{const books=document.querySelectorAll('.spine');[books[0].textContent,books[2].textContent]=[books[2].textContent,books[0].textContent];};
 filter();
}
document.querySelectorAll('[data-copy]').forEach(btn=>btn.onclick=async()=>{
 const source=document.getElementById(btn.dataset.copy);
 try{await navigator.clipboard.writeText(source.textContent);btn.textContent='Copied';}
 catch{const range=document.createRange();range.selectNodeContents(source);const s=getSelection();s.removeAllRanges();s.addRange(range);btn.textContent='Text selected. Use Copy.'}
 setTimeout(()=>btn.textContent='Copy prompt',2500);
});
