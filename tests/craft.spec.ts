import { test, expect } from '@playwright/test';

test('CRAFT workshop, prompt search and keyboard poetry',async ({page})=>{
  await page.goto('./craft/');
  await page.getByRole('button',{name:'Reverse the poem'}).click();
  await expect(page.locator('.spine').first()).toHaveText('The Dragons Wake');
  await expect(page.locator('#items li')).toHaveCount(19);
  await page.locator('#q').fill('book spine poetry');
  await expect(page.locator('#items li:visible')).toHaveCount(1);
  await page.locator('#items li:visible a').click();
  await expect(page.locator('dt')).toHaveText(['Clarify','Resource','Assemble','Fortify','Transfer']);
  await page.getByRole('link',{name:'Try the tool'}).click();
  for (let i=0;i<3;i++) await page.locator('#shelf .spine').first().press('Enter');
  await page.locator('#stage .spine').last().press('ArrowUp');
  await expect(page.locator('#stage .title-text')).toHaveText(['The Library Sleeps','The Dragons Wake','A Page Turns']);
  await page.locator('#clearBtn').click();
  await expect(page.locator('#stage .spine')).toHaveCount(0);
});

test('CRAFT Studio generates a plan across five steps',async({page})=>{
  await page.goto('./craft/studio/');
  await page.selectOption('#starter','poetry');
  await page.click('#loadExample');
  for (const step of ['Clarify','Resource','Assemble','Fortify','Transfer']) {
    await expect(page.locator('#promptTitle')).toContainText(step);
    await expect(page.locator('#promptText')).toContainText('Book Spine Poetry Maker');
    await page.click('#next');
  }
  await expect(page.locator('#promptTitle')).toContainText('Clarify');
});

test('the web deck has notes, navigation, and a responsive overview',async({page})=>{
  await page.goto('./craft/deck/#6');
  await expect(page.locator('.slide .notes')).toHaveCount(18);
  await expect(page.locator('.slide.current')).toContainText('Fortify');
  await page.keyboard.press('ArrowRight');
  await expect(page.locator('.slide.current h2')).toHaveText('Clarify the learning goal');
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
});
