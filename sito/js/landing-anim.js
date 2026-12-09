// Landing Olio Patrizia: animazioni allo scorrimento (righe della tabella, parallasse)
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // Tabella nutrizionale: ritardo a cascata sulle righe (numeri fermi)
  var tab = document.querySelector('.nutri');
  if (tab) {
    var rows = tab.querySelectorAll('tbody tr');
    rows.forEach(function (r, i) { r.style.transitionDelay = (i * 0.06) + 's'; });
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
