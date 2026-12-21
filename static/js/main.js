document.documentElement.classList.add('js');

/* ---- 3 themes: change automatically, or pick a dot ---- */
const themes = ['black', 'navy', 'green'];
let index = 0, timer;
function setTheme(name) {
  document.documentElement.dataset.theme = name;
  index = themes.indexOf(name);
}
function startAuto() { timer = setInterval(() => setTheme(themes[(index + 1) % 3]), 8000); }
setTheme('black');
startAuto();
document.querySelectorAll('[data-pick]').forEach(btn => {
  btn.addEventListener('click', () => {
    clearInterval(timer);            // stop auto change after a manual pick
    setTheme(btn.dataset.pick);
  });
});

/* ---- custom cursor (mouse devices only) ---- */
if (window.matchMedia('(pointer:fine)').matches) {
  const ring = document.createElement('div');
  ring.className = 'cursor-ring';
  document.body.appendChild(ring);
  let x = 0, y = 0, rx = 0, ry = 0;
  document.addEventListener('mousemove', e => { x = e.clientX; y = e.clientY; });
  (function follow() {
    rx += (x - rx) * 0.18; ry += (y - ry) * 0.18;
    ring.style.transform = `translate(${rx}px, ${ry}px)`;
    requestAnimationFrame(follow);
  })();
  document.querySelectorAll('a, button, input').forEach(el => {
    el.addEventListener('mouseenter', () => ring.classList.add('big'));
    el.addEventListener('mouseleave', () => ring.classList.remove('big'));
  });
}

/* ---- fade in on scroll ---- */
const io = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: 0.15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));