/* Portfolio Adrien Julien : JavaScript léger, sans dépendance. Chaque langue a son propre menu et sa propre galerie. */
(function () {
  'use strict';
  /* Tolérant aux vieux navigateurs : le contenu reste visible même si une partie du script échoue */
  var each = function (list, fn) { Array.prototype.forEach.call(list || [], fn); };
  var safe = function (fn) { try { fn(); } catch (e) { /* on continue */ } };
  if ('IntersectionObserver' in window) document.documentElement.classList.add('js');
  setTimeout(function () { each(document.querySelectorAll('.reveal'), function (el) { el.classList.add('in'); }); }, 2500);

  /* Menu mobile (un par en-tête) */
  safe(function(){ each(document.querySelectorAll('header.top'), function (hd) {
    var btn = hd.querySelector('.menu-btn'), nav = hd.querySelector('.mainnav');
    if (!btn || !nav) return;
    function close() { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') close(); });
    hd.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { close(); btn.focus(); } });
  }); });

  /* Galerie : filtres + visionneuse (une instance par langue) */
  safe(function(){ each(document.querySelectorAll('[data-gallery]'), function (g) {
    var figs = Array.prototype.slice.call(g.querySelectorAll('.gallery figure'));
    var filters = g.querySelectorAll('.filters button');
    var live = g.querySelector('.filter-status');
    var tpl = { one: g.getAttribute('data-status-one'), many: g.getAttribute('data-status-many') };
    each(filters, function (b) {
      b.addEventListener('click', function () {
        each(filters, function (x) { x.setAttribute('aria-pressed', 'false'); });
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
        img.src = t.getAttribute('data-full') || t.src; img.alt = t.alt;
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
      each(g.querySelectorAll('button.thumb'), function (b) { b.style.cursor = 'default'; });
    }
  }); });

  /* Apparition au défilement (désactivée par le CSS si mouvement réduit) */
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    each(items, function (el) { io.observe(el); });
  } else { each(items, function (el) { el.classList.add('in'); }); }
})();
