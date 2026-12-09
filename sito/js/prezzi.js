// Olio Patrizia · selettore Italia/Europa nella sezione prezzi
(function () {
  var seg = document.querySelector('.seg');
  if (!seg) return;
  var tabs = [].slice.call(seg.querySelectorAll('[role="tab"]'));
  function sel(i, focus) {
    tabs.forEach(function (b, j) {
      var on = i === j, panel = document.getElementById(b.getAttribute('aria-controls'));
      b.setAttribute('aria-selected', on ? 'true' : 'false');
      b.tabIndex = on ? 0 : -1;
      panel.hidden = !on;
      if (on) { panel.classList.remove('swap'); void panel.offsetWidth; panel.classList.add('swap', 'in'); }
    });
    seg.classList.toggle('eu', i === 1);
    if (focus) tabs[i].focus();
  }
  tabs.forEach(function (b, i) {
    b.addEventListener('click', function () { sel(i); });
    b.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); sel(i === 0 ? 1 : 0, true); }
    });
  });
})();
