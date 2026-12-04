const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
let still = matchMedia('(prefers-reduced-motion: reduce)').matches || !!navigator.connection?.saveData;

// Clips load when they are about to be seen, and play only while they are on screen
const seen = new Set(), clips = $$('main video');
function run(v) {
  const stack = v.closest('.stack'), make = v.closest('.make');
  const want = !still && seen.has(v) && !(stack && !v.classList.contains('on')) && !(make && !make.classList.contains('on'));
  if (!want) return v.pause();
  if (v.dataset.src) { v.src = v.dataset.src; delete v.dataset.src; }
  v.play().catch(() => {});
}
const watch = new IntersectionObserver(es => es.forEach(e => {
  e.isIntersecting ? seen.add(e.target) : seen.delete(e.target);
  run(e.target);
}), { rootMargin: '15%' });
clips.forEach(v => watch.observe(v));

const pause = $('.pause');
function showPause() { pause.textContent = still ? 'Play video' : 'Pause video'; pause.setAttribute('aria-pressed', still); }
pause.onclick = () => { still = !still; showPause(); clips.forEach(run); };
showPause();

// Pick one of a set: the buttons, panels and clips share an order
function picker(root, btns, sets, mark, after) {
  const tabs = mark === 'aria-selected';
  function pick(i) {
    i = (i + btns.length) % btns.length;
    root.at = i;
    btns.forEach((b, k) => { b.setAttribute(mark, k === i); if (tabs) b.tabIndex = k === i ? 0 : -1; });
    sets.forEach(set => set.forEach((e, k) => e.classList.toggle('on', k === i)));
    after?.(i);
    $$('video', root).forEach(run);
  }
  btns.forEach((b, i) => b.onclick = () => pick(i));
  if (tabs) btns[0].parentElement.addEventListener('keydown', e => {
    const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (d) { e.preventDefault(); pick(root.at + d); btns[root.at].focus({ preventScroll: true }); }
  });
  pick(0);
  return pick;
}

const world = $('#world'), strip = $('.strip');
const toPlace = picker(world, $$('.way'), [$$('.bg', world), $$('.place')], 'aria-selected', i => strip.style.setProperty('--at', i));
$('.turn.left').onclick = () => toPlace(world.at - 1);
$('.turn.right').onclick = () => toPlace(world.at + 1);
let x0 = 0;
world.addEventListener('touchstart', e => x0 = e.touches[0].clientX, { passive: true });
world.addEventListener('touchend', e => {
  const d = e.changedTouches[0].clientX - x0;
  if (Math.abs(d) > 60) toPlace(world.at + (d < 0 ? 1 : -1));
});
$('.compass').addEventListener('scroll', e => e.currentTarget.scrollLeft = 0);

picker($('#crafting'), $$('.cat'), [$$('.make')], 'aria-selected');
const travel = $('#travel'), ride = picker(travel, $$('.key'), [$$('.bg', travel), $$('.ride')], 'aria-pressed');
const servers = $('#servers');
picker(servers, $$('.env button'), [$$('.bg', servers), $$('.modes p')], 'aria-pressed', i => servers.dataset.mode = i ? 'pvp' : 'pve');

// 1 to 7, as in the game, while the hotbar is on screen
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey || !/^[1-7]$/.test(e.key) || $('.theatre').open) return;
  const r = travel.getBoundingClientRect();
  if (r.top < innerHeight * .5 && r.bottom > innerHeight * .5) ride(e.key - 1);
});

// The fall, the bar, and the tab of the section you are in
const fall = $('.fall'), lines = $$('.lines p'), bar = $('.bar'), tabs = $$('nav a'), parts = tabs.map(a => $(a.hash));
let tick = 0;
function scrolled() {
  tick = 0;
  bar.classList.toggle('solid', scrollY > innerHeight * .55);
  const r = fall.getBoundingClientRect(), p = -r.top / (r.height - innerHeight);
  const at = p < -.12 ? -1 : Math.max(0, Math.min(2, Math.floor(p * 3)));
  lines.forEach((l, i) => l.classList.toggle('on', i === at));
  fall.classList.toggle('down', p > .5);
  const mid = innerHeight * .45;
  const here = parts.findIndex(s => { const b = s.getBoundingClientRect(); return b.top < mid && b.bottom > mid; });
  tabs.forEach((a, i) => { a.classList.toggle('here', i === here); i === here ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'); });
}
addEventListener('scroll', () => tick ||= requestAnimationFrame(scrolled), { passive: true });
addEventListener('resize', scrolled);
scrolled();

const menu = $('.menu');
function open(o) { bar.classList.toggle('open', o); menu.setAttribute('aria-expanded', o); }
menu.onclick = () => open(!bar.classList.contains('open'));
tabs.forEach(a => a.addEventListener('click', () => open(false)));

// Trailer
const box = $('.theatre'), film = $('video', box);
$$('[data-trailer]').forEach(a => a.onclick = e => {
  e.preventDefault();
  if (!film.src) film.src = a.href;
  box.showModal();
  clips.forEach(v => v.pause());
  film.play().catch(() => {});
});
$('[data-close]').onclick = () => box.close();
box.onclick = e => { if (e.target === box) box.close(); };
box.addEventListener('close', () => { film.pause(); clips.forEach(run); });
