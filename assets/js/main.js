/* Portfolio Adrien Julien : JavaScript léger, sans dépendance. Chaque langue a son propre menu et sa propre galerie. */
(function () {
  'use strict';
  document.documentElement.classList.add('js');

  /* Menu mobile (un par en-tête) */
  document.querySelectorAll('header.top').forEach(function (hd) {
    var btn = hd.querySelector('.menu-btn'), nav = hd.querySelector('.mainnav');
    if (!btn || !nav) return;
    function close() { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') close(); });
    hd.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { close(); btn.focus(); } });
  });

  /* Galerie : filtres + visionneuse (une instance par langue) */
  document.querySelectorAll('[data-gallery]').forEach(function (g) {
    var figs = Array.prototype.slice.call(g.querySelectorAll('.gallery figure'));
    var filters = g.querySelectorAll('.filters button');
    var live = g.querySelector('.filter-status');
    var tpl = { one: g.getAttribute('data-status-one'), many: g.getAttribute('data-status-many') };
    filters.forEach(function (b) {
      b.addEventListener('click', function () {
        filters.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true');
        var c = b.getAttribute('data-cat');
        figs.forEach(function (f) { f.hidden = !(c === 'all' || f.getAttribute('data-cat') === c); });
        var n = figs.filter(function (f) { return !f.hidden; }).length;
        if (live) live.textContent = (n > 1 ? tpl.many : tpl.one).replace('{n}', n);
      });
    });
    var lb = g.querySelector('dialog.lb');
    if (lb && typeof lb.showModal === 'function') {
      var img = lb.querySelector('img'), cap = lb.querySelector('.lb-cap'), cur = 0, opener = null;
      var visible = function () { return figs.filter(function (f) { return !f.hidden; }); };
      var show = function (i) {
        var v = visible(); if (!v.length) return;
        cur = (i + v.length) % v.length;
        var t = v[cur].querySelector('button.thumb img');
        img.src = t.src; img.alt = t.alt;
        cap.textContent = v[cur].getAttribute('data-title') + ' (' + (cur + 1) + '/' + v.length + ')';
      };
      figs.forEach(function (f) {
        f.querySelector('button.thumb').addEventListener('click', function (e) {
          opener = e.currentTarget; show(visible().indexOf(f)); lb.showModal();
        });
      });
      lb.querySelector('[data-act=prev]').addEventListener('click', function () { show(cur - 1); });
      lb.querySelector('[data-act=next]').addEventListener('click', function () { show(cur + 1); });
      lb.querySelector('[data-act=close]').addEventListener('click', function () { lb.close(); });
      lb.addEventListener('close', function () { if (opener) opener.focus(); });
      lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
      lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    } else {
      g.querySelectorAll('button.thumb').forEach(function (b) { b.style.cursor = 'default'; });
    }
  });

  /* Apparition au défilement (désactivée par le CSS si mouvement réduit) */
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }
})();
