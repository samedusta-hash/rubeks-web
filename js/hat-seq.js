// Rubeks ana sayfa: önceden çizilmiş 3D hat.
// Hat sabit durur; sürükleyince önceden çizilmiş karelerle döner (tarayıcı 3D hesaplamaz).
// Makineye dokununca o makineye yaklaşır ve yakın çekime geçer.
(() => {
  const kap = document.getElementById('hat3d');
  if (!kap) return;
  const KOK = kap.dataset.kok || 'img/hat/';
  const { yazi: Y, makineler: MAKINELER } = JSON.parse(document.getElementById('hat-veri').textContent);  // dile göre metinler, build.py yazar
  const $ = id => document.getElementById(id);
  const tel = matchMedia('(max-width: 600px)').matches;
  const SET = tel ? 'tel' : 'masa', VARSAYILAN_AZ = tel ? -1.2 : -0.78;

  const cv = document.createElement('canvas'), ctx = cv.getContext('2d');
  const yakin = document.createElement('img');
  cv.className = 'hat-kare'; yakin.className = 'hat-yakin'; yakin.alt = '';
  kap.prepend(yakin); kap.prepend(cv);
  const ipucu = document.createElement('div');
  ipucu.className = 'hat-ipucu'; ipucu.textContent = Y.ipucu;
  kap.appendChild(ipucu);

  let meta = null, yakinMeta = null, kareler = [], kare = 0, secili = null, hover = -1;

  // ---- çizim: tuval yalnız kare değişince boyanır
  let cizilen = -1;
  function boyut() {
    const dpr = Math.min(devicePixelRatio || 1, 2), w = kap.clientWidth, h = kap.clientHeight;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); cizilen = -1; }
    ciz(); pinleriKoy();
  }
  function yerlesim() {
    const cw = kap.clientWidth, ch = kap.clientHeight, s = Math.min(cw / meta.w, ch / meta.h);
    return { s, ox: (cw - meta.w * s) / 2, oy: (ch - meta.h * s) / 2 };
  }
  function ciz() {
    if (!meta) return;
    let i = Math.round(kare);
    if (!kareler[i]) {            // henüz inmediyse en yakın inmiş kare
      for (let d = 1; d < meta.n; d++) { if (kareler[i - d]) { i -= d; break; } if (kareler[i + d]) { i += d; break; } }
      if (!kareler[i]) return;
    }
    if (i === cizilen) return;
    cizilen = i;
    const L = yerlesim(), dpr = cv.width / kap.clientWidth;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#f3f5f7'; ctx.fillRect(0, 0, cv.width, cv.height);
    ctx.drawImage(kareler[i], L.ox * dpr, L.oy * dpr, meta.w * L.s * dpr, meta.h * L.s * dpr);
    pinleriKoy();
  }

  // ---- pinler
  const pinKap = $('pinler');
  const pinler = MAKINELER.map((m, i) => {
    const b = document.createElement('button');
    b.className = 'pin gizli'; b.type = 'button';
    b.setAttribute('aria-label', `${m.ad}: ${Y.incele}`);
    b.innerHTML = `<i>${i + 1}</i><span>${m.ad}</span>`;
    b.addEventListener('click', e => { e.stopPropagation(); turDurdur(); sec(i); });
    pinKap.appendChild(b); return b;
  });
  function pinleriKoy() {
    if (!meta) return;
    const L = yerlesim(), k = meta.kare[Math.round(kare)];
    pinler.forEach((p, i) => {
      const [x, y] = k.pin[MAKINELER[i].id];
      p.classList.toggle('gizli', secili !== null);
      p.style.transform = `translate(${L.ox + x * L.s}px, ${L.oy + y * L.s}px) translate(-13px,-50%)`;
    });
  }

  // ---- yakınlaşma: hattaki makine kutusu yakın çekimdeki kutusuna büyür, sonra yakın çekim belirir
  const kart = $('kart'), liste = [...document.querySelectorAll('[data-makine]')];
  let yakinZaman = 0;
  function donustur(i) {
    const L = yerlesim(), fb = meta.kare[Math.round(kare)].kutu[MAKINELER[i].id], sb = yakinMeta[MAKINELER[i].id];
    const k = Math.min((sb[2] - sb[0]) / (fb[2] - fb[0]), (sb[3] - sb[1]) / (fb[3] - fb[1]));
    const fc = [(fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2], sc = [(sb[0] + sb[2]) / 2, (sb[1] + sb[3]) / 2];
    const tx = L.ox + L.s * sc[0] - k * (L.ox + L.s * fc[0]), ty = L.oy + L.s * sc[1] - k * (L.oy + L.s * fc[1]);
    return `translate(${tx}px, ${ty}px) scale(${k})`;
  }
  function sec(i) {
    if (!meta || !yakinMeta) return;
    const ilk = secili === null;
    secili = i; const m = MAKINELER[i];
    $('k-no').textContent = `${i + 1} / ${MAKINELER.length}`;
    $('k-ad').textContent = m.ad; $('k-metin').textContent = m.metin; $('k-link').href = m.link;
    kart.classList.add('acik'); kap.classList.add('yakin'); kart.parentElement.classList.add('odak');
    pinler.forEach(p => p.classList.add('gizli'));
    liste.forEach(b => b.classList.toggle('aktif', +b.dataset.makine === i));
    clearTimeout(yakinZaman);
    const goster = () => { yakin.src = `${KOK}${SET}-yakin-${m.id}.webp`; yakin.alt = m.ad;
      (yakin.decode ? yakin.decode() : Promise.resolve()).catch(() => {}).then(() => { if (secili === i) yakin.classList.add('gor'); }); };
    if (ilk) {
      cv.style.transform = donustur(i);
      yakinZaman = setTimeout(goster, 420);
    } else { yakin.classList.remove('gor'); yakinZaman = setTimeout(goster, 220); }
    const r = kap.getBoundingClientRect();
    if (r.top < 0 || r.bottom > innerHeight * 0.75) kap.scrollIntoView({ behavior: 'smooth', block: tel ? 'start' : 'center' });
  }
  function genel() {
    if (secili === null) return;
    secili = null; clearTimeout(yakinZaman);
    yakin.classList.remove('gor'); kap.classList.remove('yakin'); kart.classList.remove('acik'); kart.parentElement.classList.remove('odak');
    liste.forEach(b => b.classList.remove('aktif'));
    yakinZaman = setTimeout(() => { cv.style.transform = ''; setTimeout(pinleriKoy, 650); }, 180);
  }
  liste.forEach(b => b.addEventListener('click', () => { turDurdur(); sec(+b.dataset.makine); }));
  $('kapat').onclick = () => { turDurdur(); genel(); };
  $('onceki').onclick = () => { turDurdur(); sec((secili + MAKINELER.length - 1) % MAKINELER.length); };
  $('sonraki').onclick = () => { turDurdur(); sec((secili + 1) % MAKINELER.length); };
  addEventListener('keydown', e => { if (e.key === 'Escape') { turDurdur(); genel(); } });

  // ---- hattı gez
  let tur = null; const turBtn = $('tur');
  function turDurdur() { if (tur) { clearInterval(tur); tur = null; if (turBtn) turBtn.textContent = Y.gez; } }
  if (turBtn) turBtn.onclick = () => {
    if (tur) { turDurdur(); genel(); return; }
    sec(0); turBtn.textContent = Y.dur;
    tur = setInterval(() => secili === MAKINELER.length - 1 ? (turDurdur(), genel()) : sec(secili + 1), 5000);
  };

  // ---- dokunma: makine bul
  function makineBul(x, y) {
    if (!meta) return -1;
    const L = yerlesim(), k = meta.kare[Math.round(kare)], fx = (x - L.ox) / L.s, fy = (y - L.oy) / L.s;
    let en = -1, enD = 1e9;
    MAKINELER.forEach((m, i) => {
      const [x0, y0, x1, y1] = k.kutu[m.id];
      if (fx < x0 || fx > x1 || fy < y0 || fy > y1) return;
      const d = Math.hypot(fx - (x0 + x1) / 2, fy - (y0 + y1) / 2) / Math.sqrt((x1 - x0) * (y1 - y0));
      if (d < enD) { enD = d; en = i; }
    });
    return en;
  }

  // ---- sürükleyince çevir (ataletli)
  cv.style.touchAction = 'pan-y';
  let surukle = null, hiz = 0, atalet = 0;
  const kareAdim = () => meta.n / (kap.clientWidth * 1.1);
  function atal(t0) {
    atalet = requestAnimationFrame(t => {
      const dt = Math.min(40, t - t0);
      hiz *= Math.pow(0.92, dt / 16);
      kare = Math.max(0, Math.min(meta.n - 1, kare + hiz * dt));
      ciz();
      if (Math.abs(hiz) > 0.0006 && kare > 0 && kare < meta.n - 1) atal(t);
    });
  }
  kap.addEventListener('pointerdown', e => {
    if (!meta || e.target.closest('.pin, .kart')) return;
    cancelAnimationFrame(atalet);
    surukle = { x: e.clientX, k: kare, hareket: false, sonX: e.clientX, sonT: performance.now() };
  });
  kap.addEventListener('pointermove', e => {
    if (surukle) {
      const dx = e.clientX - surukle.x;
      if (!surukle.hareket && Math.abs(dx) < 6) return;
      if (secili !== null) return;                       // yakın çekimde çevirme yok
      if (!surukle.hareket) { surukle.hareket = true; turDurdur(); ipucu.classList.add('gizli'); kap.setPointerCapture?.(e.pointerId); }
      const t = performance.now();
      hiz = -(e.clientX - surukle.sonX) * kareAdim() / Math.max(8, t - surukle.sonT);
      surukle.sonX = e.clientX; surukle.sonT = t;
      kare = Math.max(0, Math.min(meta.n - 1, surukle.k - dx * kareAdim()));
      ciz();
    } else if (e.pointerType === 'mouse' && secili === null && meta) {
      const r = kap.getBoundingClientRect(), i = makineBul(e.clientX - r.left, e.clientY - r.top);
      if (i !== hover) { hover = i; kap.classList.toggle('uzerinde', i >= 0); pinler.forEach((p, k) => p.classList.toggle('ust', k === i)); }
    }
  });
  kap.addEventListener('pointerup', e => {
    if (!surukle) return;
    const s = surukle; surukle = null;
    if (s.hareket) { if (performance.now() - s.sonT < 80) atal(performance.now()); return; }
    if (e.target.closest('.pin, .kart')) return;
    turDurdur();
    if (secili !== null) { genel(); return; }
    const r = kap.getBoundingClientRect(), i = makineBul(e.clientX - r.left, e.clientY - r.top);
    if (i >= 0) sec(i);
  });
  kap.addEventListener('pointercancel', () => { surukle = null; });
  kap.addEventListener('pointerleave', () => { if (hover >= 0) { hover = -1; kap.classList.remove('uzerinde'); pinler.forEach(p => p.classList.remove('ust')); } });

  // ---- yükleme: önce görünen kare, sonra ondan dışa doğru; bölüme yaklaşınca başlar
  new IntersectionObserver(([e], o) => {
    if (!e.isIntersecting) return;
    o.disconnect();
    fetch(`${KOK}${SET}-yakin.json`).then(r => r.json()).then(m => { yakinMeta = m; });
    fetch(`${KOK}${SET}.json`).then(r => r.json()).then(m => {
      meta = m;
      kare = Math.round((VARSAYILAN_AZ - m.az[0]) / (m.az[1] - m.az[0]) * (m.n - 1));
      const sira = [kare];
      for (let d = 1; d < m.n; d++) { if (kare + d < m.n) sira.push(kare + d); if (kare - d >= 0) sira.push(kare - d); }
      const sonraki = () => {
        const i = sira.shift(); if (i === undefined) return;
        const im = new Image(); im.decoding = 'async';
        im.onload = () => { kareler[i] = im; if (Math.abs(i - Math.round(kare)) < 2) { cizilen = -1; ciz(); } sonraki(); };
        im.onerror = sonraki;
        im.src = `${KOK}${SET}/${String(i).padStart(2, '0')}.webp`;
      };
      for (let k = 0; k < 4; k++) sonraki();     // aynı anda 4 indirme
      boyut();
    });
  }, { rootMargin: '60% 0px' }).observe(kap);
  new ResizeObserver(() => { if (!meta) return; boyut(); if (secili !== null) cv.style.transform = donustur(secili); }).observe(kap);
})();
