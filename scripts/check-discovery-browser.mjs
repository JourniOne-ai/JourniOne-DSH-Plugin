import assert from 'node:assert/strict';
import {readFile, writeFile} from 'node:fs/promises';
import {createRequire} from 'node:module';
import {join} from 'node:path';

const require = createRequire(join(process.env.DSH_RUNTIME, 'package.json'));
const {chromium} = require('playwright');
const report = JSON.parse(await readFile('evidence/discovery-host.json','utf8'));
assert.equal(report.success, true);
const browser = await chromium.launch();
const page = await browser.newPage({viewport:{width:1440,height:1080},locale:'en-US'});
const consoleErrors=[];
page.on('pageerror', error=>consoleErrors.push(String(error)));
try {
  const hostLog = (await readFile('evidence/host.log','utf8')).replace(/\u001b\[[0-9;]*m/g,'');
  const urls = hostLog.match(/http:\/\/127\.0\.0\.1:3080[^\s<>]*/g) || [];
  const launchUrl = urls.find(url=>url.includes('?') || url.includes('#'));
  assert.ok(launchUrl, 'Expected DSH to print an authenticated local launch URL');
  await page.goto(launchUrl, {waitUntil:'domcontentloaded'});
  await page.getByRole('button',{name:'Continue',exact:true}).click({timeout:30000});
  await page.getByRole('button',{name:/^Plugins$/}).first().click({timeout:60000});
  await page.getByRole('tab',{name:/^Discover$/}).click({timeout:30000});
  const title = page.getByText('JourniOne travel planner',{exact:true});
  await title.first().waitFor({timeout:30000});
  await page.screenshot({path:'evidence/discovery-list.png',fullPage:true});
  await title.first().click();
  await page.getByText('From an idea to a plan you can follow',{exact:true}).waitFor({timeout:60000});
  const detailImages = page.locator('img[src*="plugin-market/detail-file"]');
  for (const image of await detailImages.all()) await image.scrollIntoViewIfNeeded();
  await page.waitForFunction(()=>{
    const images=[...document.querySelectorAll('img')].filter(image=>image.src.includes('plugin-market/detail-file'));
    return images.length===5 && images.every(image=>image.complete && image.naturalWidth>0);
  }, null, {timeout:60000});
  await page.screenshot({path:'evidence/discovery-detail.png',fullPage:true});
  await page.getByRole('button',{name:'Install JourniOne travel planner',exact:true}).click();
  await page.getByRole('dialog').getByText(report.commit,{exact:true}).waitFor({timeout:15000});
  await page.screenshot({path:'evidence/discovery-confirmation.png',fullPage:true});
  // Stop at confirmation: this page test never confirms installation.
  report.browser = {success:true,images:5,confirmationCommit:report.commit,consoleErrors};
} catch (error) {
  report.browser = {success:false,error:String(error).replace(/http:\/\/127\.0\.0\.1:3080[^\s]*/g,'http://127.0.0.1:3080/[redacted]'),consoleErrors};
  console.log('BROWSER_BODY '+(await page.locator('body').innerText()).slice(0,14000));
  await page.screenshot({path:'evidence/discovery-browser-failure.png',fullPage:true});
} finally {
  await writeFile('evidence/discovery-result.json',JSON.stringify(report,null,2));
  console.log('DISCOVERY_BROWSER_RESULT '+JSON.stringify(report));
  await browser.close();
}
assert.equal(report.browser.success,true);
