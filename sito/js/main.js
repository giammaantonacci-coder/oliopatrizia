// Olio Patrizia · menù mobile, video, comparsa al scroll
(function () {
  var body = document.body;
  var burger = document.querySelector('.burger');
  if (burger) {
    burger.addEventListener('click', function () {
      var open = body.classList.toggle('menu-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      var en = document.documentElement.lang === 'en';
      burger.setAttribute('aria-label', open ? (en ? 'Close menu' : 'Chiudi il menu') : (en ? 'Open menu' : 'Apri il menu'));
      var top = document.querySelector('.top');
      if (top) document.documentElement.style.setProperty('--hh', top.offsetHeight + 'px');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && body.classList.contains('menu-open')) { body.classList.remove('menu-open'); burger.setAttribute('aria-expanded', 'false'); burger.focus(); }
    });
    document.querySelectorAll('.top nav a').forEach(function (a) {
      a.addEventListener('click', function () { body.classList.remove('menu-open'); burger.setAttribute('aria-expanded', 'false'); });
    });
  }

  // Video: il segnaposto resta visibile finché il file in assets/video/ non c'è o non si carica.
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.media video').forEach(function (v) {
    var box = v.closest('.media');
    v.addEventListener('loadeddata', function () { box.classList.add('playing'); });
    if (reduce) { v.removeAttribute('autoplay'); v.pause(); }
    else { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  });

  // Comparsa morbida delle sezioni
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: .12 });
    document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }
})();
