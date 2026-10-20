// Optional integration check: Node 22+ and an existing Chromium executable.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const browserIndex = args.indexOf('--browser');
if (args.includes('--help') || browserIndex < 0 || !args[browserIndex + 1]) {
  console.log('Usage: node tests/check_reading_layout.mjs --browser /path/to/chromium [--no-sandbox]');
  process.exit(args.includes('--help') ? 0 : 2);
}
assert.equal(typeof WebSocket, 'function', 'Use Node 22 or newer with native WebSocket support.');
const template = await readFile(new URL('../assets/reading-chapter-template.html', import.meta.url), 'utf8');
const fragment = await readFile(new URL('./fixtures/reading-chapter.html', import.meta.url), 'utf8');
const expectedCode = (await readFile(new URL('./fixtures/reading-example.txt', import.meta.url), 'utf8')).replace(/\n$/, '');
const headings = [...fragment.matchAll(/<h2 id="([^"]+)">([^<]+)<\/h2>/g)];
assert(headings.length > 1, 'The fixture needs multiple section destinations.');
const slots = {
  LANGUAGE: 'en',
  CHAPTER_TITLE: 'A chapter for reading and practice',
  COURSE_TITLE: 'Reading layout verification',
  EDITION_LABEL: 'Local test fixture',
  CHAPTER_ID: 'fixture-chapter',
  RENDERED_CHAPTER_CONTENT: fragment,
  COURSE_OUTLINE_HTML: '<a class="current-lesson" href="#fixture-chapter" aria-current="page">Current chapter</a><details><summary>Complete course outline</summary><ul><li>Current chapter</li><li>Next chapter (not generated)</li></ul></details>',
  SECTION_NAVIGATION_HTML: `<details class="section-outline"><summary>In this chapter</summary><ol>${headings.map(([, id, title]) => `<li><a href="#${id}">${title}</a></li>`).join('')}</ol></details>`,
  PREVIOUS_NEXT_LINKS_HTML: '',
};
const html = template.replace(/\{\{([A-Z_]+)\}\}/g, (_, name) => {
  assert(Object.hasOwn(slots, name), `Unknown shell slot: ${name}`);
  return slots[name];
});
assert(!/\{\{[A-Z_]+\}\}/.test(html), 'Unfilled shell slot.');
const temporary = await mkdtemp(join(tmpdir(), 'mastery-reading-check-'));
let child;
let socket;
try {
  const pagePath = join(temporary, 'chapter.html');
  await writeFile(pagePath, html);
  child = spawn(args[browserIndex + 1], [
    '--headless=new', '--disable-dev-shm-usage', '--disable-background-networking',
    '--no-first-run', '--no-default-browser-check', '--remote-debugging-address=127.0.0.1',
    '--remote-debugging-port=0', `--user-data-dir=${join(temporary, 'profile')}`,
    ...(args.includes('--no-sandbox') ? ['--no-sandbox'] : []), 'about:blank',
  ], {
    stdio: ['ignore', 'ignore', 'pipe'],
    env: { ...process.env, XDG_CONFIG_HOME: join(temporary, 'config'), XDG_CACHE_HOME: join(temporary, 'cache') },
  });
  const endpoint = await new Promise((resolve, reject) => {
    let output = '';
    const timer = setTimeout(() => reject(new Error('Browser startup timed out.')), 15000);
    function fail(error) { clearTimeout(timer); reject(error); }
    child.once('error', fail);
    child.once('exit', (code, signal) => fail(new Error(`Browser exited: ${code ?? signal}\n${output}`)));
    child.stderr.on('data', chunk => {
      output = (output + chunk).slice(-6000);
      const match = output.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (match) { clearTimeout(timer); resolve(match[1]); }
    });
  });
  socket = new WebSocket(endpoint);
  await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('DevTools connection timed out.')), 15000);
    socket.addEventListener('open', () => { clearTimeout(timer); resolve(); }, { once: true });
    socket.addEventListener('error', () => { clearTimeout(timer); reject(new Error('DevTools connection failed.')); }, { once: true });
  });
  let nextId = 0;
  const pending = new Map();
  const pageErrors = [];
  socket.addEventListener('message', event => {
    const response = JSON.parse(event.data);
    if (response.method === 'Runtime.exceptionThrown') pageErrors.push(response.params.exceptionDetails.text);
    const task = pending.get(response.id);
    if (!task) return;
    pending.delete(response.id);
    clearTimeout(task.timer);
    if (response.error) task.reject(new Error(JSON.stringify(response.error)));
    else task.resolve(response.result);
  });
  function send(method, params = {}, sessionId) {
    return new Promise((resolve, reject) => {
      const id = ++nextId;
      const timer = setTimeout(() => { pending.delete(id); reject(new Error(`Timed out: ${method}`)); }, 15000);
      pending.set(id, { resolve, reject, timer });
      socket.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    });
  }
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  const command = (method, params) => send(method, params, sessionId);
  async function evaluate(expression) {
    const result = await command('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
    assert(!result.exceptionDetails, JSON.stringify(result.exceptionDetails));
    return result.result.value;
  }
  const settle = () => evaluate('new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))');
  await command('Page.enable');
  await command('Runtime.enable');
  let navigation = 0;
  async function navigate(scripts = true) {
    const url = pathToFileURL(pagePath);
    url.searchParams.set('check', String(++navigation));
    await command('Page.navigate', { url: url.href });
    for (let attempt = 0; attempt < 100; attempt++) {
      if (await evaluate(`location.href === ${JSON.stringify(url.href)} && document.readyState === 'complete' && !!document.getElementById('fixture-chapter')`)) {
        if (scripts) await settle();
        return;
      }
      await new Promise(resolve => setTimeout(resolve, 20));
    }
    throw new Error('Fixture navigation timed out.');
  }
  const widths = [390, 768, 975, 976, 984, 990, 991, 992, 993, 994, 1024, 1280];
  for (const width of widths) {
    await command('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: false });
    await navigate();
    const initial = await evaluate(`({
      stacked: matchMedia('(max-width: 62rem)').matches,
      open: document.querySelector('.section-outline').open,
      overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
      code: document.querySelector('pre code').textContent,
      brokenFragments: [...document.querySelectorAll('a[href^="#"]')].filter(a => !document.getElementById(a.hash.slice(1))).map(a => a.hash),
    })`);
    assert.equal(initial.overflow, false, `Page overflow at ${width}px`);
    assert.equal(initial.code, expectedCode, `Code copy fidelity at ${width}px`);
    assert.deepEqual(initial.brokenFragments, [], `Broken chapter links at ${width}px`);
    assert.equal(initial.open, !initial.stacked, `Disclosure disagrees with layout at ${width}px`);
    await evaluate(`document.querySelector('.section-outline').open = true;
      document.querySelector('.section-outline a[href="#worked-material"]').click()`);
    await settle();
    const destination = await evaluate(`(() => {
      const heading = document.getElementById('worked-material');
      const h = heading.getBoundingClientRect();
      const hit = document.elementFromPoint(h.left + 10, h.top + 10);
      return { scrolled: scrollY > 0, headingVisible: h.top >= 0 && h.bottom < innerHeight,
        unobstructed: !!hit && (hit === heading || heading.contains(hit)),
        sidebarPosition: getComputedStyle(document.querySelector('.outline')).position };
    })()`);
    assert(destination.scrolled && destination.headingVisible, `Fragment destination outside viewport at ${width}px: ${JSON.stringify(destination)}`);
    assert(destination.unobstructed, `Navigation covers chapter at ${width}px: ${JSON.stringify(destination)}`);
    console.log(`PASS ${width}px: readable fragment, disclosure, reflow, links, code`);
  }
  await command('Emulation.setScriptExecutionDisabled', { value: true });
  await navigate(false);
  assert(await evaluate(`!!document.querySelector('#worked-material') && !!document.querySelector('details > summary') && !document.querySelector('.section-outline').open && document.querySelector('pre code').textContent === ${JSON.stringify(expectedCode)}`), 'Core reading content unavailable without JavaScript.');
  assert.deepEqual(pageErrors, [], 'Browser JavaScript exceptions.');
  console.log('PASS core content and native disclosures without JavaScript');
  await send('Browser.close');
} finally {
  socket?.close();
  if (child?.pid && child.exitCode === null && child.signalCode === null) {
    const stopped = once(child, 'exit');
    child.kill();
    const killTimer = setTimeout(() => child.kill('SIGKILL'), 2000);
    await stopped;
    clearTimeout(killTimer);
  }
  await rm(temporary, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
}
