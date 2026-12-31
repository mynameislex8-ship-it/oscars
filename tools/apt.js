// the phone app at real phone sizes: every screen, saving, going back
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const srv = http.createServer((q, r) => { const p = path.join('app', q.url.split('?')[0] === '/' ? 'index.html' : q.url.split('?')[0]); fs.readFile(p, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': 'text/html' }); r.end(d); }); }).listen(0); const U = 'http://127.0.0.1:' + srv.address().port + '/';
  const b = await chromium.launch(), ok = (n, v) => console.log(v ? 'PASS' : 'FAIL', n);
  await Promise.all([[393, 720, 'a'], [375, 600, 'b'], [430, 860, 'c'], [1024, 700, 'd']].map(async ([w, h, t]) => {
    const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: true }), DB = {}; await c.exposeFunction('__get', () => DB); await c.exposeFunction('__put', (k, v) => { DB[k] = v; });
    await c.addInitScript(() => { if (window.top !== window) return; const db = { collection: q => ({ get: async () => ({ metadata: { fromCache: false }, docs: Object.entries(await __get()).filter(([k]) => k.startsWith(q + '/')).map(([k, v]) => ({ data: () => v })) }) }), doc: q => ({ set: v => __put(q, v) }) }; window.claude = { use: async n => n == 'user' ? { id: async () => 'u1' } : n == 'db' ? db : null }; });
    const p = await c.newPage(); p.on('pageerror', e => console.log(t, 'ERR', e.message)); await p.goto(U); await p.waitForTimeout(5500);
    const F = k => p.frames().find(f => f.url().endsWith('/' + k + '.html')), on = async k => p.evaluate(k => document.querySelector('iframe.on').src.endsWith('/' + k + '.html'), k), S = n => p.screenshot({ path: `home/a-${t}${n}.png` }), W = x => p.waitForTimeout(x);
    ok(t + ' all nine screens loaded', p.frames().length >= 10); await S(0);
    await F('home').locator('nav a[href^="Mood"]').tap(); await W(400); ok(t + ' moods', await on('moods')); await S(1);
    await F('moods').locator('nav a[href^="Movies"]').tap(); await W(400); ok(t + ' movies', await on('movies')); await S('m'); const V = F('movies'); await V.locator('.tp[data-f="La Bola Negra"]').first().tap(); await W(900); await V.locator('.sl.me .op').tap(); await W(1400); ok(t + ' movie opens on its poster', await p.evaluate(() => /film.html/.test(document.querySelector('iframe.on').src)) && await p.frames().find(f => f.url().includes('/film.html')).evaluate(() => scr.scrollTop === 0)); await p.frames().find(f => f.url().includes('/film.html')).locator('.bk').tap(); await W(450); ok(t + ' back from any movie', await on('movies'));
    ok(t + ' tape still in hand', await V.evaluate(() => cur) === 'La Bola Negra'); await V.locator('.pl .x').tap(); await W(700); await V.fill('#qq', 'julianne'); await W(200); ok(t + ' finds a person', await V.locator('.tp[data-f="The Debut"]').count() === 1); await V.locator('#cl').tap(); await V.locator('.tp[data-f="The Odyssey"]').first().tap(); await W(900); await V.locator('.sl.me .op').tap(); await W(600); ok(t + ' film page from movies', await on('odyssey')); await F('odyssey').locator('.bk').tap(); await W(500); ok(t + ' back returns to movies', await on('movies'));
    await V.locator('.pl .x').tap(); await W(700); await V.locator('nav a[href^="Mood"]').last().tap(); await W(300); await F('moods').locator('nav a[href^="Soon"]').tap(); await W(1700); ok(t + ' soon', await on('soon')); await S(2);
    await F('soon').locator('a[href^="Debut"]').first().tap(); await W(700); ok(t + ' film from soon', await on('debut')); await S(3);
    ok(t + ' film opens on its poster', await F('debut').evaluate(() => scr.scrollTop) === 0);
    await F('debut').locator('[data-go]').last().tap(); await W(1100); ok(t + ' details', await F('debut').evaluate(() => at === true && scr.scrollTop === 0)); await S(4);
    await F('debut').locator('.ms').tap(); await W(900); await F('debut').locator('[data-r="4"]').tap(); await W(500); ok(t + ' rating saved', JSON.stringify(DB).includes('"rating":4')); await S(5);
    await F('debut').locator('.bk').evaluate(e => e.click()); await W(900); await F('debut').locator('.bk').evaluate(e => e.click()); await W(500); ok(t + ' back returns to soon', await on('soon'));
    await F('soon').locator('nav a[href^="Picks"]').tap(); await W(500); await F('picks').locator('[data-i="3"]').tap(); await W(500); await F('picks').locator('[data-a]').first().tap(); await W(700); ok(t + ' pick saved', !!DB['data/users/u1/actress']); await S(6);
    await F('picks').locator('.x').first().tap(); await W(400); await F('picks').locator('nav a[href^="Main"]').tap(); await W(400); ok(t + ' home', await on('home'));
    await F('home').evaluate(() => { s.scrollTop = cal.offsetTop; }); await W(300); await S(7); await F('home').locator('[data-d="11"]').first().tap(); await W(200); ok(t + ' calendar explains voting', /choose the nominees/.test(await F('home').locator('#now').innerText()));
    await F('home').locator('a[href^="Results"]').evaluate(e => e.click()); await W(500); ok(t + ' shortlists', await on('shortlists')); await S(8);
  })); await b.close(); srv.close();
})();
