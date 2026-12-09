// Olio Patrizia · prova della nuova landing: menu, listino Italia/Europa, CTA mobile, comparse allo scorrimento
(function () {
  var body = document.body, doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var en = doc.lang === 'en';

  // header: bordo quando si scorre
  var top = document.querySelector('.top');
  var onScroll = function () { top.classList.toggle('scr', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // menu mobile
  var burger = document.querySelector('.burger');
  var close = function () { body.classList.remove('menu-open'); burger.setAttribute('aria-expanded', 'false'); burger.setAttribute('aria-label', en ? 'Open menu' : 'Apri il menu'); };
  burger.addEventListener('click', function () {
    var open = body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? (en ? 'Close menu' : 'Chiudi il menu') : (en ? 'Open menu' : 'Apri il menu'));
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && body.classList.contains('menu-open')) { close(); burger.focus(); } });
  document.querySelectorAll('#menu a').forEach(function (a) { a.addEventListener('click', close); });

  // listino: prezzo al litro calcolato dal totale
  document.querySelectorAll('.opt').forEach(function (li) {
    var v = Number(li.dataset.totale) / Number(li.dataset.litri);
    var s = v.toFixed(2); if (!en) s = s.replace('.', ',');
    li.querySelector('.perl .v').textContent = s;
  });

  // selettore Italia / Europa (tab accessibili, frecce da tastiera)
  var seg = document.querySelector('.seg');
  var tabs = [].slice.call(seg.querySelectorAll('[role=tab]'));
  var pick = function (tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      var p = document.getElementById(t.getAttribute('aria-controls'));
      p.hidden = !on;
      if (on && !reduce) { p.classList.remove('anim'); void p.offsetWidth; p.classList.add('anim'); }
    });
    seg.classList.toggle('eu', tab.id === 'tab-eu');
    if (focus) tab.focus();
  };
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { pick(t); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); pick(tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length], true); }
    });
  });

  // comparse allo scorrimento
  var els = document.querySelectorAll('.rv, .emo');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: .15, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // CTA persistente su mobile: compare dopo l'hero, sparisce su acquisto e footer
  var sticky = document.querySelector('.sticky');
  if (sticky && 'IntersectionObserver' in window) {
    var hero = document.querySelector('.hero'), buy = document.getElementById('acquista'), foot = document.querySelector('.foot');
    var st = { hero: true, buy: false, foot: false };
    var upd = function () {
      var on = !st.hero && !st.buy && !st.foot;
      sticky.classList.toggle('on', on);
      sticky.setAttribute('aria-hidden', on ? 'false' : 'true');
      sticky.tabIndex = on ? 0 : -1;
    };
    var o2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) { st[e.target === hero ? 'hero' : e.target === buy ? 'buy' : 'foot'] = e.isIntersecting; });
      upd();
    });
    [hero, buy, foot].forEach(function (el) { o2.observe(el); });
    body.classList.add('has-sticky');
  }
})();
