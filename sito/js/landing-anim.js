// Landing Olio Patrizia: animazioni allo scorrimento (tabella, parallasse)
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // Tabella nutrizionale: ritardo a cascata sulle righe e numeri che salgono da zero
  var tab = document.querySelector('.nutri');
  if (tab) {
    var rows = tab.querySelectorAll('tbody tr');
    rows.forEach(function (r, i) { r.style.transitionDelay = (i * 0.06) + 's'; });
    var cells = [].slice.call(tab.querySelectorAll('td')).map(function (td) { return { el: td, txt: td.textContent }; });
    var done = false;
    var run = function () {
      if (done) return; done = true;
      var t0 = performance.now(), dur = 1400;
      var step = function (now) {
        var k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
        cells.forEach(function (c) {
          c.el.textContent = c.txt.replace(/\d+(?:,\d+)?/g, function (n) {
            var v = parseFloat(n.replace(',', '.'));
            return k < 1 ? String(Math.round(v * e)) : n;
          });
        });
        if (k < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { run(); io.disconnect(); } }, { threshold: .3 });
      io.observe(tab);
    }
  }

  // Foto "Solo olive": si muove più lenta dello scorrimento
  var ph = document.querySelector('.split .photo');
  if (ph) {
    var img = ph.querySelector('img'), tick = false;
    var upd = function () {
      tick = false;
      var r = ph.getBoundingClientRect(), vh = window.innerHeight;
      if (r.bottom < 0 || r.top > vh) return;
      var p = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2); // -1..1
      img.style.setProperty('--py', (p * r.height * -0.06).toFixed(1) + 'px');
    };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  }
})();
