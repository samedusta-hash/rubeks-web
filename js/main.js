// Mobil menü
(function () {
  var btn = document.querySelector('.menu-ac');
  var menu = document.getElementById('menu');
  if (btn && menu) {
    btn.addEventListener('click', function () {
      var acik = menu.classList.toggle('acik');
      btn.setAttribute('aria-expanded', acik ? 'true' : 'false');
      btn.setAttribute('aria-label', acik ? btn.dataset.kapat : btn.dataset.ac);
    });
  }

  // Ana sayfa: menü açılışta sahneye karışır, kaydırınca açık renkli şerit olur
  var kok = document.documentElement;
  if (kok.classList.contains('acilis')) {
    var kay = function () { kok.classList.toggle('kaydi', window.scrollY > 40); };
    window.addEventListener('scroll', kay, { passive: true }); kay();
  }

  // Alt bilgideki yıl
  document.querySelectorAll('[data-yil]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Ürün/hizmet sayfasından gelindiyse formda ilgili seçeneği işaretle
  var sec = document.getElementById('urun');
  if (sec) {
    var p = new URLSearchParams(location.search);
    var v = p.get('urun') || p.get('konu');
    if (v) sec.value = v;
  }
})();
