const {chromium: pw} = require('playwright');
const chromium = require('@sparticuz/chromium');
const fs = require('fs'), path=require('path'), http=require('http');
const assert=require('assert/strict');
const root=__dirname;
async function main(){
 const server=http.createServer((req,res)=>{
 const name=decodeURIComponent(req.url.split('?')[0]).replace(/^\//,'');
 if(!['browserprobe-anschluss-2026-12-24.html','Anschlussprobe-2026-12-24.py'].includes(name)){res.statusCode=404;res.end();return;}
 let f=path.join(root,name);
 if(fs.existsSync(f)&&fs.statSync(f).isFile()){res.setHeader('content-type',f.endsWith('.html')?'text/html; charset=utf-8':'text/plain; charset=utf-8');res.end(fs.readFileSync(f));}
 else {res.statusCode=404;res.end();}
 }).listen(0,'127.0.0.1');
 let browser;
 try {
 browser=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args,headless:true});
 const ctx=await browser.newContext({viewport:{width:390,height:844}});
 const routes=[];
 await ctx.route('https://cdn.jsdelivr.net/pyodide/v0.27.7/full/**',async route=>{
 const name=new URL(route.request().url()).pathname.split('/').pop();
 const file=path.join(root,'node_modules','pyodide',name);
 if(!fs.existsSync(file)){console.log('missing pyodide',name);await route.continue();return;}
 routes.push(name);await route.fulfill({path:file,headers:{'access-control-allow-origin':'*','content-type':name.endsWith('.wasm')?'application/wasm':name.endsWith('.js')?'application/javascript':name.endsWith('.json')?'application/json':'application/octet-stream'}});
 });
 await ctx.route('https://raw.githubusercontent.com/dcgrosi/GroTeckMathe/a15f303a624ef85ffe5f1c299db5508bdc642bfc/GroCode/**',async route=>{
 const n=new URL(route.request().url()).pathname.split('/').pop();const f=path.join(root,n==='GroDenKiBeziehungsSuchkern.py'?'werkstatt':'',n);
 if(fs.existsSync(f)){routes.push(n);await route.fulfill({path:f,headers:{'access-control-allow-origin':'*','content-type':'text/plain; charset=utf-8'}});}
 else await route.abort();
 });
 const pg=await ctx.newPage();pg.on('pageerror',e=>console.log('PAGEERROR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 pg.on('requestfailed',r=>console.log('FAILED',r.url(),r.failure()));
 await pg.goto('http://127.0.0.1:'+server.address().port+'/browserprobe-anschluss-2026-12-24.html');
 const click=async selector=>{await pg.locator(selector).click();await pg.waitForFunction(()=>!document.getElementById('start').disabled,{},{timeout:100000});return await pg.locator('#ausgabe').innerText();};
 await pg.locator('[data-ziel="1"]').click(); await pg.locator('#eingabe').fill('DRUCKE 2+3.'); let out=await click('#start');console.log('01:',out);assert.match(out,/^5/m);
 await pg.locator('[data-ziel="2"]').click();out=await click('#wegprobe');console.log('02:',out);assert.match(out,/Ergebnis: FUND/);assert.match(out,/A → AB → B → BC → C/);
 await pg.locator('#wegstart').selectOption('C');await pg.locator('#wegziel').selectOption('A');out=await click('#wegprobe');assert.match(out,/C → BC → B → AB → A/);console.log('02 Rückweg PASS');
 await pg.locator('#erlaubtprobe').uncheck();out=await click('#wegprobe');assert.match(out,/VORLEGEN/);console.log('02 Sperre PASS');
 await pg.locator('#erlaubtprobe').check();await pg.locator('#wurzelprobe').uncheck();out=await click('#wegprobe');assert.match(out,/STOPP:WURZEL/);console.log('02 Wurzel PASS');
 await pg.locator('#wurzelprobe').check();await pg.locator('#wegziel').selectOption('D');out=await click('#wegprobe');assert.match(out,/LUECKE/);console.log('02 Lücke PASS');
 await pg.locator('#moda').fill('FUNKTION doppelt(x):GIB x+x.');await pg.locator('#modb').fill('DRUCKE doppelt(4).');out=await click('#verbinden');assert.match(out,/^8/m);console.log('02 Freie Modulverbindung PASS');
 await pg.locator('[data-ziel="3"]').click();await pg.locator('summary').filter({hasText:'Materialbedarf'}).click();await pg.locator('summary').filter({hasText:'Bestandsabgleich'}).click();await pg.locator('#bedarf').fill('2*4');await pg.locator('#fehl').fill('Bedarf-3');out=await click('#bedarfgleich');assert.match(out,/^8/m);out=await click('#fehlgleich');assert.match(out,/^5/m);out=await click('#ueben');console.log('03:',out);assert.match(out,/^8\n5/m);
 await pg.locator('[data-ziel="1"]').click();assert.equal(await pg.locator('#eingabe').inputValue(),'DRUCKE 2+3.');assert.match(await pg.locator('#ausgabe').innerText(),/^5/m);console.log('Rückweg, Eingabe- und Ausgabenerhalt PASS');
 await pg.locator('[data-ziel="4"]').click();
 const erwartet=[4,1,0,1,0,1,3,1,4,1,0,1,6,1,0,1,4,1,3,1,0,1,0,1];
 const ring=[2,3,5,8,4,3,7,1,8,9,8,8,7,6,4,1,5,6,2,8,1,9,1,1];
 for(let k=0;k<24;k++){
   await pg.locator('#drehung').fill(String(k));
   const j=JSON.parse(await pg.locator('#kizettel').textContent());
   assert.deepEqual(j.ring,ring); assert.deepEqual(j.drehtabelle,erwartet);assert.deepEqual(j.achsen_nullbasiert,[3,9]);assert.equal(j.ringschluss,true);assert.equal(j.drehung,k);assert.equal(j.trefferpositionen.length,erwartet[k]);
 }
 console.log('04: 24/24 Drehstellungen, Ringwerte, Achsen und Ringschluss wie Lean-Original PASS');
 await pg.locator('[data-ziel="5"]').click();
 const j=JSON.parse(await pg.locator('#kizettel').innerText());assert.equal(j.drehung,23);
 const download=pg.waitForEvent('download');await pg.locator('#kieport').click();const dl=await download;const fn=await dl.path();assert.deepEqual(JSON.parse(fs.readFileSync(fn,'utf8')),j);
 console.log('05: gemeinsam genutzte Ringdaten und identischer JSON-Export PASS');
 await pg.locator('#heim').click();assert.equal(await pg.locator('#startseite').isVisible(),true);
 for(let k=1;k<=5;k++){await pg.locator('[data-ziel="'+k+'"]').click();assert.equal(await pg.locator('[data-seite="'+k+'"]').isVisible(),true);}
 await pg.locator('[data-ziel="1"]').click();
 for(const [index,expected] of [[0,/381\.966/],[1,/14994/],[2,/1\n2\n3/],[3,/Teilen durch 0/]]){
 await pg.locator('#beispiel').selectOption(String(index));let result=await click('#start');assert.match(result,expected);
 }
 await pg.locator('#eingabe').fill('DRUCKE 1/5.');assert.match(await click('#start'),/0\.2/);
 console.log('00–05 Navigation, vier 01-Beispiele und Rechnen nach Fehler PASS');
 console.log('Quellen:',[...new Set(routes)]);
 } finally {if(browser)await browser.close();server.close();}
}
main().catch(e=>{console.error(e);process.exit(1)});
