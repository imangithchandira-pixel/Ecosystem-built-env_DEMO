// Category tabs on the index + a full-resolution lightbox for every gallery image.
import { prefetch } from 'astro:prefetch';

// Phones have no hover, so start loading a page as soon as a finger touches its link.
document.addEventListener('touchstart', function (e) {
  var a = e.target.closest && e.target.closest('a[href^="/"]');
  if (a) prefetch(a.href);
}, { passive: true });

(function () {
  // --- Tabs -------------------------------------------------------------
  var tabs = document.querySelectorAll('.tabs button');
  var items = document.querySelectorAll('.grid [data-cat]');
  function show(cat) {
    tabs.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === cat)); });
    items.forEach(function (li) { li.hidden = !(cat === 'all' || li.dataset.cat === cat); });
  }
  tabs.forEach(function (b) {
    b.addEventListener('click', function () {
      show(b.dataset.filter);
      history.replaceState(null, '', b.dataset.filter === 'all' ? location.pathname : '#' + b.dataset.filter);
    });
  });
  if (tabs.length) {
    var start = location.hash.slice(1);
    show(document.querySelector('.tabs [data-filter="' + start + '"]') ? start : 'all');
  }

  // --- Lightbox ---------------------------------------------------------
  var imgs = Array.prototype.slice.call(document.querySelectorAll('.row img, .split img, .globe img'));
  if (!imgs.length) return;
  var box = document.createElement('div');
  box.className = 'lightbox';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-modal', 'true');
  box.setAttribute('aria-label', 'Image viewer');
  box.innerHTML = '<button class="x" type="button">Close</button>' +
    '<button class="prev" type="button" aria-label="Previous image">&larr;</button>' +
    '<img alt=""><p></p>' +
    '<button class="next" type="button" aria-label="Next image">&rarr;</button>';
  document.body.appendChild(box);
  var big = box.querySelector('img'), cap = box.querySelector('p'), idx = 0, last = null;

  function open(i) {
    idx = (i + imgs.length) % imgs.length;
    var src = imgs[idx];
    big.src = src.dataset.full || src.currentSrc || src.src;
    big.alt = src.alt;
    var fc = src.closest('figure') && src.closest('figure').querySelector('figcaption');
    cap.textContent = fc ? fc.textContent : src.alt;
    if (!box.classList.contains('open')) { last = document.activeElement; }
    box.classList.add('open');
    document.body.style.overflow = 'hidden';
    box.querySelector('.x').focus();
  }
  function close() {
    box.classList.remove('open');
    document.body.style.overflow = '';
    if (last) last.focus();
  }
  imgs.forEach(function (im, i) {
    im.tabIndex = 0;
    im.addEventListener('click', function () { open(i); });
    im.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(i); } });
  });
  box.querySelector('.x').addEventListener('click', close);
  box.querySelector('.prev').addEventListener('click', function () { open(idx - 1); });
  box.querySelector('.next').addEventListener('click', function () { open(idx + 1); });
  box.addEventListener('click', function (e) { if (e.target === box) close(); });
  // Touch: swipe left/right for next/previous, swipe down to close.
  var sx = 0, sy = 0;
  box.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) open(idx + (dx < 0 ? 1 : -1));
    else if (dy > 80 && Math.abs(dy) > Math.abs(dx)) close();
  }, { passive: true });
  document.addEventListener('keydown', function (e) {
    if (!box.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') open(idx - 1);
    if (e.key === 'ArrowRight') open(idx + 1);
  });
})();
