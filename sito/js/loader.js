// Caricamento: toglie la schermata a fine animazione (circa 3,3 s), una volta per visita
(function () {
  var ld = document.querySelector('.ld');
  if (!ld) return;
  var force = /[?&]intro\b/.test(location.search) || ld.hasAttribute('data-sempre');
  var seen = false;
  try { seen = sessionStorage.getItem('ld-visto') === '1'; } catch (e) {}
  if ((seen && !force) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { ld.remove(); return; }
  document.documentElement.style.overflow = 'hidden';
  var close = function () {
    ld.classList.add('out');
    document.documentElement.style.overflow = '';
    try { sessionStorage.setItem('ld-visto', '1'); } catch (e) {}
    setTimeout(function () { ld.remove(); }, 700);
  };
  setTimeout(close, 3300);
  ld.addEventListener('click', close);
})();
