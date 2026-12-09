import { test, expect } from '@playwright/test';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const root = '/learning/vibe-coding/';
const ids = ['shadow-detective','fraction-garden','matter-sort','source-sense','fieldwork-ready','revision-studio','habitat-planner'];

test('toolkit has seven examples, usable filters, prompts, and downloads', async ({ page }) => {
  await page.goto(root);
  await expect(page.locator('.example')).toHaveCount(7);
  const photos=page.locator('.example-art img');
  await expect(photos).toHaveCount(7);
  expect(new Set(await photos.evaluateAll(images=>images.map(image=>image.getAttribute('src')))).size).toBe(7);
  await photos.evaluateAll(images=>images.forEach(image=>(image as HTMLImageElement).loading='eager'));
  await expect.poll(()=>photos.evaluateAll(images=>images.every(image=>(image as HTMLImageElement).complete&&(image as HTMLImageElement).naturalWidth>0))).toBe(true);
  for (const [name,count] of [['Exit tickets',2],['Sorting',2],['Checklists',2],['Simulation',1]] as const) {
    await page.getByRole('button',{name,exact:true}).click();
    await expect(page.locator('.example:visible')).toHaveCount(count);
  }
  await page.getByRole('button',{name:'All seven',exact:true}).click();
  const card=page.locator('.example').first();
  await card.locator('summary').click();
  await expect(card.locator('pre')).toContainText('Shadow Detective');
  // Force the fallback path too: browsers differ in clipboard permission support.
  await page.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('Test fallback'))},configurable:true}));
  await card.getByRole('button',{name:'Copy prompt'}).click();
  await expect(page.locator('#copy-status')).toContainText(/copied|selected/);
  await page.getByRole('button',{name:'Collapse prompts'}).click();
  await expect(card.locator('details')).not.toHaveAttribute('open','');
  const download=page.waitForEvent('download');
  await card.getByRole('link',{name:'Download HTML'}).click();
  expect((await download).suggestedFilename()).toBe('shadow-detective.html');
  const zip=await page.request.get(root+'vibe-coding-classroom.zip');
  expect(zip.ok()).toBe(true);
  expect((await zip.body()).subarray(0,2).toString()).toBe('PK');
});

test('exit tickets give feedback, retain answers on Back, score and restart',async({page})=>{
  for(const [id,answers] of [['shadow-detective',[1,0,2]],['fraction-garden',[0,1,2]]] as const){
    await page.goto(root+`examples/${id}.html`);
    await expect(page.getByRole('button',{name:'Next',exact:true})).toBeDisabled();
    await page.locator('.choice').nth(answers[0]).click();
    await expect(page.locator('.feedback')).toContainText('That’s right.');
    await page.getByRole('button',{name:'Next',exact:true}).click();
    await page.getByRole('button',{name:'Back',exact:true}).click();
    await expect(page.locator('.choice').nth(answers[0])).toHaveAttribute('aria-pressed','true');
    await page.getByRole('button',{name:'Next',exact:true}).click();
    await page.locator('.choice').nth(answers[1]).click();
    await page.getByRole('button',{name:'Next',exact:true}).click();
    await page.locator('.choice').nth(answers[2]).click();
    await page.getByRole('button',{name:'See results'}).click();
    await expect(page.getByRole('heading',{name:'3 of 3 correct'})).toBeVisible();
    await page.locator('textarea').fill('My evidence stays in this tab.');
    await page.getByRole('button',{name:'Review answers'}).click();
    await page.getByRole('button',{name:'Restart',exact:true}).click();
    await expect(page.locator('.choice[aria-pressed=true]')).toHaveCount(0);
    await expect(page.getByRole('button',{name:'Next',exact:true})).toBeDisabled();
  }
});

test('both sorts update progress, explain wrong answers, allow corrections and reset',async({page})=>{
  for(const [id,correct] of [['matter-sort',[0,1,2,0,1,2]],['source-sense',[0,1,2,0,1,2]]] as const){
    await page.goto(root+`examples/${id}.html`);
    await page.getByRole('button',{name:'Check my sort'}).click();
    await expect(page.locator('.sort-card .feedback').first()).toHaveText('Choose a category first.');
    for(let i=0;i<correct.length;i++)await page.locator('select').nth(i).selectOption(String((correct[i]+1)%3));
    await expect(page.locator('.progress-label')).toHaveText('6 of 6 cards sorted');
    await page.getByRole('button',{name:'Check my sort'}).click();
    await expect(page.locator('.feedback[role=status]')).toContainText('0 of 6 correct');
    for(let i=0;i<correct.length;i++)await page.locator('select').nth(i).selectOption(String(correct[i]));
    await page.getByRole('button',{name:'Check my sort'}).click();
    await expect(page.locator('.feedback[role=status]')).toContainText('6 of 6 correct');
    await page.getByRole('button',{name:'Shuffle',exact:true}).click();
    await expect(page.locator('.progress-label')).toHaveText('0 of 6 cards sorted');
    await expect(page.locator('select')).toHaveCount(6);
    await page.getByRole('button',{name:'Reset',exact:true}).click();
    await expect(page.locator('select').first()).toHaveValue('');
  }
});

test('checklists reveal examples, complete, print blank, and reset',async({page})=>{
  for(const id of ['fieldwork-ready','revision-studio']){
    await page.goto(root+`examples/${id}.html`);
    await page.locator('summary').first().click();
    await expect(page.locator('details').first()).toHaveAttribute('open','');
    for(const checkbox of await page.getByRole('checkbox').all())await checkbox.check();
    await expect(page.locator('.progress-label')).toHaveText('5 of 5 checkpoints complete');
    await page.evaluate(()=>{(window as any).printedChecks=-1;window.print=()=>{(window as any).printedChecks=document.querySelectorAll('input:checked').length;};});
    await page.getByRole('button',{name:'Print blank checklist'}).click();
    expect(await page.evaluate(()=>(window as any).printedChecks)).toBe(0);
    await expect(page.locator('input:checked')).toHaveCount(5);
    await page.getByRole('button',{name:'Reset',exact:true}).click();
    await expect(page.locator('input:checked')).toHaveCount(0);
    await expect(page.locator('.progress-label')).toHaveText('0 of 5 checkpoints complete');
  }
});

test('habitat budget and SVG respond to keyboard changes and reset',async({page})=>{
  await page.goto(root+'examples/habitat-planner.html');
  const sliders=page.getByRole('slider');
  await sliders.nth(0).focus();await page.keyboard.press('End'); // six flower patches
  await sliders.nth(1).focus();await page.keyboard.press('End'); // four shrubs
  await expect(page.locator('.metric')).toHaveText('14 / 12 tokens');
  await expect(page.locator('.feedback')).toContainText('Over budget by 2 tokens');
  await sliders.nth(1).focus();await page.keyboard.press('Home');await page.keyboard.press('ArrowRight');
  await sliders.nth(2).focus();await page.keyboard.press('ArrowRight');
  await expect(page.locator('.metric')).toHaveText('11 / 12 tokens');
  await expect(page.locator('.feedback')).toContainText('flowers, shelter, and water');
  await expect(page.locator('[data-feature="0"]:visible')).toHaveCount(6);
  await page.locator('textarea').fill('A mix of features offers different resources.');
  await page.getByRole('button',{name:'Reset plan'}).click();
  await expect(page.locator('.metric')).toHaveText('0 / 12 tokens');
  await expect(page.locator('[data-feature]:visible')).toHaveCount(0);
  await expect(page.locator('textarea')).toHaveValue('');
});

test('every downloaded HTML runs from disk, makes no network requests, and fits a phone',async({browser})=>{
  const context=await browser.newContext({viewport:{width:320,height:850}});
  const page=await context.newPage();const errors:string[]=[];const external:string[]=[];
  page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url());});
  for(const id of ids){
    await page.goto(pathToFileURL(resolve(`learning/vibe-coding/examples/${id}.html`)).href);
    await expect(page.getByRole('heading',{level:1})).toBeVisible();
    await expect(page.locator('#activity')).not.toBeEmpty();
    const photo=page.locator('.activity-photo img');
    await expect(photo).toHaveAttribute('src',/^data:image\/webp;base64,/);
    await expect.poll(()=>photo.evaluate(image=>(image as HTMLImageElement).complete&&(image as HTMLImageElement).naturalWidth>0)).toBe(true);
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
    const text=readFileSync(resolve(`learning/vibe-coding/examples/${id}.html`),'utf8');
    expect(text).not.toMatch(/last (updated|modified|reviewed|checked)|generated on/i);
  }
  expect(errors).toEqual([]);expect(external).toEqual([]);await context.close();
});

test('toolkit remains usable without JavaScript and has no overflow',async({browser,baseURL,page})=>{
  for(const width of [320,768,1440]){
    await page.setViewportSize({width,height:1000});await page.goto(root);
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  }
  const context=await browser.newContext({javaScriptEnabled:false});const staticPage=await context.newPage();
  await staticPage.goto(new URL(root,baseURL).href);await expect(staticPage.locator('.example')).toHaveCount(7);
  await staticPage.locator('summary').first().click();await expect(staticPage.locator('pre').first()).toBeVisible();
  await expect(staticPage.locator('.copy').first()).toBeHidden();await context.close();
});
