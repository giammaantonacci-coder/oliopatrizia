// Landing Olio Patrizia: animazioni allo scorrimento (righe della tabella, parallasse)
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // Tabella nutrizionale: ritardo a cascata sulle righe (numeri fermi)
  var tab = document.querySelector('.nutri');
  if (tab) {
    var rows = tab.querySelectorAll('tbody tr');
    rows.forEach(function (r, i) { r.style.transitionDelay = (i * 0.06) + 's'; });
  }

  // Foglia vegana: quando si scorre si piega come al vento e poi torna, con un piccolo rimbalzo
  var vento = document.querySelector('.vegan .leaf .vento');
  if (vento) {
    var ang = 0, vel = 0, spinta = 0, lastY = window.scrollY, attivo = false, visibile = false, t = 0;
    var passo = function () {
      var y = window.scrollY, dy = y - lastY; lastY = y;
      spinta = spinta * 0.9 + Math.max(-40, Math.min(40, dy)) * 0.1;      // velocità di scorrimento ammorbidita
      t += 0.35;
      var target = Math.max(-30, Math.min(30, -spinta * 1.3)) + Math.sin(t) * Math.min(5, Math.abs(spinta) * 0.3); // piega + fremito
      vel = (vel + (target - ang) * 0.09) * 0.86;                           // molla smorzata
      ang += vel;
      vento.style.setProperty('--vento', ang.toFixed(2) + 'deg');
      if (Math.abs(ang) < 0.05 && Math.abs(vel) < 0.05 && Math.abs(spinta) < 0.05) { attivo = false; vento.style.setProperty('--vento', '0deg'); return; }
      requestAnimationFrame(passo);
    };
    var sveglia = function () { if (visibile && !attivo) { attivo = true; requestAnimationFrame(passo); } };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { visibile = es[0].isIntersecting; if (visibile && !attivo) lastY = window.scrollY; }).observe(vento.closest('.badge'));
    }
    window.addEventListener('scroll', sveglia, { passive: true });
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
