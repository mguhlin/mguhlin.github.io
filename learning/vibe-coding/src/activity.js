(() => {
  'use strict';
  const app = document.querySelector('#activity');
  const data = JSON.parse(document.querySelector('#activity-data').textContent);
  const status = document.querySelector('#status');
  const el = (tag, text, cls) => { const n=document.createElement(tag); if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n; };
  const button = (text, fn, cls) => {const b=el('button',text,cls);b.type='button';b.addEventListener('click',fn);return b;};
  const art = (svg) => {const n=el('div',undefined,'art');n.innerHTML=svg;return n;};
  const progress = (value, max, text) => {const box=el('div');box.append(el('div',text,'progress-label'));const p=el('progress');p.max=max;p.value=value;p.setAttribute('aria-label',text);box.append(p);return box;};
  const announce = text => {status.textContent=text;};
  if(data.type==='quiz'){
    let current=0; const answers=Array(data.questions.length).fill(null);let reflection='';
    function render(focus=false){
      app.replaceChildren();
      app.append(progress(current,data.questions.length,`Question ${current+1} of ${data.questions.length}`));
      const q=data.questions[current];app.append(art(q.art));
      const heading=el('h2',q.question);heading.tabIndex=-1;app.append(heading);
      const choices=el('div',undefined,'choices');const feedback=el('div',undefined,'feedback');feedback.setAttribute('role','status');
      const next=button(current===data.questions.length-1?'See results':'Next',()=>{if(current<data.questions.length-1){current++;render(true);}else finish();});
      next.disabled=answers[current]===null;
      q.options.forEach((option,index)=>{
        const b=button(option,()=>{answers[current]=index;next.disabled=false;update();},'choice');
        choices.append(b);
      });
      function update(){choices.querySelectorAll('button').forEach((b,i)=>{b.setAttribute('aria-pressed',String(answers[current]===i));b.classList.toggle('correct',answers[current]===i&&i===q.answer);b.classList.toggle('incorrect',answers[current]===i&&i!==q.answer);});feedback.textContent=answers[current]===null?'':(answers[current]===q.answer?'That’s right. ':'Try another choice. ')+q.explanation;}
      update();app.append(choices,feedback);
      const actions=el('div',undefined,'actions');const back=button('Back',()=>{current--;render(true);},'secondary');back.disabled=current===0;
      actions.append(back,next,button('Restart',restart,'secondary'));app.append(actions);if(focus)heading.focus();
    }
    function restart(){current=0;answers.fill(null);reflection='';render(true);announce('Activity restarted.');}
    function finish(){app.replaceChildren();const score=answers.filter((a,i)=>a===data.questions[i].answer).length;
      const heading=el('h2',`${score} of ${data.questions.length} correct`);heading.tabIndex=-1;app.append(heading);
      app.append(el('p','You can revisit any question and revise your thinking.'));
      const list=el('ol');data.questions.forEach((q,i)=>{const row=el('li');row.append(el('strong',q.question),el('p',`Your answer: ${q.options[answers[i]]}. ${q.explanation}`));list.append(row);});app.append(list);
      const label=el('label',data.reflection);label.htmlFor='reflection';const input=el('textarea');input.id='reflection';input.value=reflection;input.addEventListener('input',()=>{reflection=input.value;});app.append(label,input,el('p','Optional reflection stays in this tab and clears when you reload. It is not scored.','hint'));
      const actions=el('div',undefined,'actions');actions.append(button('Review answers',()=>{current=0;render(true);}),button('Restart',restart,'secondary'));app.append(actions);heading.focus();announce('Results ready.');
    }
    render();
  }else if(data.type==='sort'){
    let entries=[...data.entries];let selects=[];
    function render(){app.replaceChildren();selects=[];let p=progress(0,entries.length,`0 of ${entries.length} cards sorted`);app.append(p);
      const grid=el('div',undefined,'sort-grid');
      entries.forEach((entry,i)=>{const card=el('div',undefined,'sort-card');const picture=el('div');picture.innerHTML=entry.art;const label=el('label',entry.text);label.htmlFor=`sort-${i}`;const select=el('select');select.id=label.htmlFor;select.append(new Option('Choose a category',''));data.categories.forEach((c,j)=>select.append(new Option(c,String(j))));const feedback=el('div',undefined,'feedback');
        select.addEventListener('change',()=>{feedback.textContent='';const count=selects.filter(s=>s.select.value!=='').length;p.replaceWith(progress(count,entries.length,`${count} of ${entries.length} cards sorted`));const updated=app.firstChild;p=updated;result.textContent='';});
        card.append(picture,label,select,feedback);grid.append(card);selects.push({select,feedback,entry});});
      app.append(grid);const result=el('div',undefined,'feedback');result.setAttribute('role','status');const actions=el('div',undefined,'actions');
      actions.append(button('Check my sort',()=>{let score=0;selects.forEach(({select,feedback,entry})=>{const correct=select.value===String(entry.category);if(correct)score++;feedback.textContent=select.value===''?'Choose a category first.':`${correct?'Correct.':'Revisit this one.'} ${entry.explanation}`;});result.textContent=`${score} of ${entries.length} correct. ${score===entries.length?'All sorted! Explain one choice to a partner.':'Use the feedback, adjust your choices, and check again.'}`;}),button('Reset',()=>{render();announce('Sort reset.');},'secondary'),button('Shuffle',()=>{for(let i=entries.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[entries[i],entries[j]]=[entries[j],entries[i]];}render();announce('Cards shuffled; choices cleared.');},'secondary'));app.append(actions,result);
    }
    render();
  }else if(data.type==='check'){
    app.append(art(data.art));const progressBox=el('div');app.append(progressBox);const checks=[];
    const update=()=>{const n=checks.filter(c=>c.checked).length;progressBox.replaceChildren(progress(n,checks.length,`${n} of ${checks.length} checkpoints complete`));announce(n===checks.length?'All checkpoints complete. Explain one improvement you made.':`${n} of ${checks.length} checkpoints complete.`);};
    data.steps.forEach((step,i)=>{const row=el('div',undefined,'check-row');const label=el('label');const check=el('input');check.type='checkbox';check.id=`check-${i}`;label.append(check,el('span',step.title));check.addEventListener('change',update);checks.push(check);const details=el('details');details.append(el('summary','Show example'),el('p',step.example));row.append(label,details);app.append(row);});
    const printNote=el('p','Name: ____________________  My next step: ____________________','print-only');const actions=el('div',undefined,'actions');actions.append(button('Print blank checklist',()=>{const previous=checks.map(c=>c.checked);checks.forEach(c=>c.checked=false);update();window.print();checks.forEach((c,i)=>c.checked=previous[i]);update();}),button('Reset',()=>{checks.forEach(c=>c.checked=false);app.querySelectorAll('details').forEach(d=>d.open=false);update();},'secondary'));app.append(printNote,actions);update();
  }else if(data.type==='habitat'){
    app.append(el('p','You have 12 planning tokens. Spend 1 per flower patch, 2 per shrub, and 3 per water dish. Try including all three habitat features within your budget.'));
    const layout=el('div',undefined,'habitat-layout');const controls=el('div');const picture=art(data.art);layout.append(controls,picture);const inputs=[];
    [['Flower patches',1,6],['Shrubs',2,4],['Water dishes',3,2]].forEach(([name,cost,max],i)=>{const row=el('div',undefined,'range-row');const label=el('label');label.htmlFor=`feature-${i}`;const output=el('output');output.htmlFor=label.htmlFor;const slider=el('input');slider.type='range';slider.id=label.htmlFor;slider.min=0;slider.max=max;slider.value=0;label.append(`${name} (${cost} ${cost===1?'token':'tokens'} each): `,output);slider.addEventListener('input',update);row.append(label,slider);controls.append(row);inputs.push({slider,output,cost});});
    const budget=el('p',undefined,'metric');const feedback=el('div',undefined,'feedback');feedback.setAttribute('role','status');app.append(layout,budget,feedback);
    function update(){let spent=0;inputs.forEach(({slider,output,cost},i)=>{output.value=slider.value;spent+=Number(slider.value)*cost;picture.querySelectorAll(`[data-feature="${i}"]`).forEach((n,j)=>{n.style.display=j<Number(slider.value)?'':'none';});});budget.textContent=`${spent} / 12 tokens`;const diversity=inputs.filter(({slider})=>Number(slider.value)>0).length;feedback.textContent=spent>12?`Over budget by ${spent-12} ${spent-12===1?'token':'tokens'}. Reduce a feature to try another plan.`:diversity===3?`Your plan includes flowers, shelter, and water with ${12-spent} tokens remaining. What tradeoff did you make?`:`${12-spent} tokens left. Your plan includes ${diversity} of 3 feature types. What could you add?`;}
    app.append(el('p','This is a simplified planning model, not a prediction of wildlife numbers. In a real project, research local native plants and ask an adult about site access, water care, and safe placement.','hint'));const label=el('label','Explain your plan: Which feature would you prioritize, and why?');label.htmlFor='plan';const input=el('textarea');input.id='plan';app.append(label,input);const actions=el('div',undefined,'actions');actions.append(button('Reset plan',()=>{inputs.forEach(({slider})=>slider.value=0);input.value='';update();announce('Plan reset.');}));app.append(actions);update();
  }
})();
