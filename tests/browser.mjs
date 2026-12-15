// Run with npm test. CHROME_BIN can point to an existing Chromium executable.
import {chromium} from 'playwright-core';
import axe from 'axe-core';
import {strict as assert} from 'node:assert';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {resolve, sep, extname} from 'node:path';

const root = resolve(process.env.SITE_DIR || 'docs');
const types = {'.html':'text/html', '.css':'text/css', '.svg':'image/svg+xml', '.woff2':'font/woff2'};
const server = createServer(async (req,res) => {
  const relative = new URL(req.url, 'http://localhost').pathname;
  const name = resolve(root, relative.slice('/Discovery/'.length) || 'index.html');
  if (!relative.startsWith('/Discovery/') || !name.startsWith(root+sep) || !types[extname(name)]) {
    res.writeHead(404).end();
    return;
  }
  try {
    const data = await readFile(name);
    res.writeHead(200, {'Content-Type':types[extname(name)]}).end(data);
  } catch {
    res.writeHead(404).end();
  }
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const host = 'http://127.0.0.1:'+server.address().port;
const browser = await chromium.launch(process.env.CHROME_BIN
  ? {executablePath:process.env.CHROME_BIN} : {channel:'chrome'}).catch(error=>{
  server.close();
  throw error;
});
let audits = 0, layouts = 0;
const errors = [];
try {
  console.log('Chromium', browser.version(), 'axe-core', axe.version);
  for (const [lang, file] of [['pl','index.html'],['en','en.html']]) {
    const page = await browser.newPage({reducedMotion:'reduce'});
    await page.route('**/*', route => {
      if (new URL(route.request().url()).origin === host) return route.continue();
      errors.push('External request '+route.request().url());
      return route.abort();
    });
    page.on('pageerror',err=>errors.push(err.message));
    page.on('response',resp=>{ if(resp.status()>=400) errors.push(resp.url()); });
    const url = host+'/Discovery/'+file;
    await page.goto(url);
    await page.evaluate(()=>document.fonts.ready);
    assert.equal(await page.locator('html').getAttribute('lang'), lang);
    assert.equal(await page.getByRole('main').count(),1);
    assert.equal(await page.getByRole('heading',{level:1}).count(),1);
    assert.equal(await page.locator('img').evaluateAll(imgs=>imgs.every(x=>x.complete&&x.naturalWidth>0)),true);
    assert.equal(await page.locator('a[href*="template=idea.yml"]').count(),1);
    await page.keyboard.press('Tab');
    assert(await page.locator('.skip:focus-visible').count());
    await page.keyboard.press('Enter');
    assert(await page.locator('main:focus').count());
    await page.keyboard.press('Tab');
    assert(await page.locator('a[href="#odkrycia"]:focus').count());
    await page.keyboard.press('Enter');
    assert.equal(new URL(page.url()).hash,'#odkrycia');
    await page.keyboard.press('Tab');
    assert(await page.locator('.stages summary:focus-visible').count());
    await page.addScriptTag({content:axe.source});
    for (const open of [false,true]) {
      for (const w of [320,360,390,768,820,1024,1280,1440]) {
        await page.setViewportSize({width:w,height:820});
        await page.evaluate(expanded=>{
          document.querySelectorAll('details').forEach(el=>{el.open=expanded;});
        },open);
        for (const size of [100,200]) {
          const bad=await page.evaluate(scale=>{
            document.documentElement.style.fontSize=scale+'%';
            const test=['body','a','h1','h2','h3','p','li','summary','.card','.trial','.join'];
            return [...document.querySelectorAll(test.join(','))].filter(el=>
              el.clientWidth && el.scrollWidth-el.clientWidth>2 && el.getBoundingClientRect().width
            ).map(el=>el.tagName+'.'+el.className+':'+el.scrollWidth+'/'+el.clientWidth);
          },size);
          if(bad.length) errors.push([lang,w,open,size,bad].join(' '));
          layouts++;
        }
        await page.evaluate(()=>document.documentElement.style.fontSize='');
        if (w===390 || w===1280) {
          const result = await page.evaluate(async () => {
            const {violations} = await window.axe.run(document,{runOnly:{type:'tag',
              values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}});
            return violations.map(v=>[v.id,v.nodes.map(n=>[n.target,n.failureSummary])]);
          });
          if(result.length) errors.push({lang,w,open,result});
          audits++;
        }
      }
    }
    await page.emulateMedia({forcedColors:'active'});
    for (const summary of await page.locator('summary').all()) {
      await summary.focus();
      await page.keyboard.press('Space');
      assert(!await summary.evaluate(s=>s.parentElement.open));
      await page.keyboard.press('Enter');
      assert(await summary.evaluate(s=>s.parentElement.open));
      assert(await summary.evaluate(s=>getComputedStyle(s).outlineStyle!=='none'));
    }
    for (let i=1;i<=3;i++) {
      const content = page.locator('#case-'+i+' p');
      assert(await content.isVisible());
      assert((await content.innerText()).length>40);
    }
    const sw=page.locator('a[hreflang]');
    await sw.click();
    assert.equal(await page.locator('html').getAttribute('lang'),lang==='pl'?'en':'pl');
    await page.close();
    const mobile = await browser.newPage({
      viewport:{width:390,height:832},isMobile:true,hasTouch:true,javaScriptEnabled:false
    });
    await mobile.goto(url);
    const header = await mobile.locator('header').ariaSnapshot();
    assert(header.includes('PL — Polski') && header.includes('EN — English'));
    for (let i=1;i<=3;i++) {
      await mobile.locator('#case-'+i+' summary').tap();
      assert(await mobile.locator('#case-'+i+' p').isVisible());
    }
    await mobile.close();
  }
  console.log(audits,'axe scans,',layouts,'layout checks. Keyboard, images, language switch, touch without JavaScript and requests checked.');
  if (errors.length) {
    console.error(JSON.stringify(errors,null,2));
    process.exitCode=1;
  }
} finally {
  await browser.close();
  server.close();
}
