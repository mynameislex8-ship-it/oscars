// statue and heart: drag, tap, three views
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 760 }, hasTouch: true }), p = await c.newPage(), k = await c.newCDPSession(p), w = t => p.waitForTimeout(t), ok = (n, v) => console.log(v ? 'PASS' : 'FAIL', n), S = n => p.screenshot({ path: `home/g${n}.png` });
  p.on('pageerror', e => console.log('ERR', e.message)); await p.goto('file://' + process.cwd() + '/home/picks.html'); await w(700);
  const T = (t, x, y) => k.send('Input.dispatchTouchEvent', { type: t, touchPoints: t === 'touchEnd' ? [] : [{ x, y }] });
  const drag = async (tok, row, shot) => { const a = await p.locator('.tok.' + tok).boundingBox(), z = await p.locator('.sheet [data-n]').nth(row).boundingBox(), x0 = a.x + 40, y0 = a.y + 50, x1 = 200, y1 = z.y + z.height / 2 + 30; await T('touchStart', x0, y0); for (let i = 1; i <= 10; i++) { await T('touchMove', x0 + (x1 - x0) * i / 10, y0 + (y1 - y0) * i / 10); await w(16); } if (shot) await S(shot); await T('touchEnd'); await w(300); };
  await p.evaluate(() => { for (const i of [0, 1, 2, 4, 5, 6]) { P[D[i].c] = D[i].p.map(x => K(D[i], x)); P[FK(D[i])] = [K(D[i], D[i].p[[2, 0, 1, 0, 2, 1][i % 6]])]; } P['Actress'] = D[3].p.map(i => K(D[3], i)); list(); });
  await S(0); await p.locator('[data-i="3"]').first().tap(); await w(500);
  await drag('f', 1, 1); ok('heart dropped on second', await p.evaluate(() => P['Favorite: Actress'][0].startsWith('Olivia')));
  await drag('w', 2); ok('statue dropped on third makes it first', await p.evaluate(() => P['Actress'][0].startsWith('Inde') && P['Actress'].length === 5)); await S(2);
  await p.locator('.tok.f').tap(); await w(500); ok('heart opens my own list', await p.evaluate(() => sh.classList.contains('ro') && document.querySelectorAll('.mv').length === 1));
  const win = await p.evaluate(() => P['Actress'].join()); for (let i = 0; i < 4; i++) { await p.locator('.sheet [data-a]').first().tap(); await w(120); } ok('favorites filled, will win untouched', await p.evaluate(x => P['Favorite: Actress'].length === 5 && P['Actress'].join() === x, win)); await S(6);
  const one = await p.evaluate(() => P['Favorite: Actress'][1]); await p.locator('.gp').nth(1).focus(); await p.keyboard.press('ArrowUp'); await w(200); ok('order changes only here', await p.evaluate(([o, x]) => P['Favorite: Actress'][0] === o && P['Actress'].join() === x, [one, win]));
  await p.locator('.x').first().tap(); await w(400); await p.locator('[data-m="f"]').tap(); await w(300); await S(3); ok('favorites counted', /1 of 24/.test(await p.innerText('.ct')));
  await p.locator('[data-m="b"]').tap(); await w(300); await S(4); ok('both: ' + await p.innerText('.agr'), /agree on \d of 7/.test(await p.innerText('.agr'))); await p.evaluate(() => { s.scrollTop = 900; }); await w(200); await S(5);
  await b.close();
})();
