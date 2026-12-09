(() => {
  'use strict';
  document.documentElement.classList.add('js');
  document.querySelector('.toolbar').hidden=false;
  const cards=[...document.querySelectorAll('.example')];
  document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{
    document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    cards.forEach(card=>card.hidden=button.dataset.filter!=='All seven'&&card.dataset.category!==button.dataset.filter);
    const count=cards.filter(c=>!c.hidden).length;
    document.querySelector('#count').textContent=`${count} ${count===1?'example':'examples'}`;
  }));
  document.querySelector('#collapse').addEventListener('click',()=>{document.querySelectorAll('.prompt').forEach(p=>p.open=false);document.querySelector('#copy-status').textContent='All prompts collapsed.';});
  document.querySelectorAll('.copy').forEach(button=>button.addEventListener('click',async()=>{
    const prompt=document.getElementById(button.dataset.prompt);const text=prompt.textContent;let success=false;
    try{await navigator.clipboard.writeText(text);success=true;}catch{
      const input=document.createElement('textarea');input.value=text;input.style.cssText='position:fixed;left:-9999px';document.body.append(input);input.select();try{success=document.execCommand('copy');}catch{}input.remove();button.focus();
    }
    if(!success){const range=document.createRange();range.selectNodeContents(prompt);const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);}
    button.textContent=success?'Copied!':'Select text and copy';document.querySelector('#copy-status').textContent=success?'Customization prompt copied.':'Clipboard unavailable. The prompt is selected for manual copying.';
    window.setTimeout(()=>button.textContent='Copy prompt',2200);
  }));
  const top=document.querySelector('#back-to-top');window.addEventListener('scroll',()=>top.classList.toggle('visible',window.scrollY>500),{passive:true});
})();
