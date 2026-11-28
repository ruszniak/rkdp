/* rkdp.pl – zgoda na pliki cookies Google Ads (Consent Mode v2) i pomiar kontaktu z reklam.
   Tag Google (AW-18536853935) jest wczytywany w <head>; domyślnie wszystkie zgody są „denied”.
   Konwersja „Kontakt – telefon / WhatsApp / e-mail (rkdp.pl)” liczona jest przy kliknięciu
   linku tel:, WhatsApp lub mailto:. */
(function () {
  var KEY = 'rkdp-zgoda';
  var SEND_TO = 'AW-18536853935/w0IPCLjNrMEdEK_jh4dF';           // Kontakt – telefon / WhatsApp / e-mail
  var SEND_TO_BOOKING = 'AW-18536853935/dQ0LCN7HscEdEK_jh4dF';   // Rezerwacja konsultacji (rkdp.pl)

  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function apply(v) {
    var g = v === 'tak' ? 'granted' : 'denied';
    if (typeof window.gtag === 'function') {
      gtag('consent', 'update', { ad_storage: g, ad_user_data: g, ad_personalization: g, analytics_storage: g });
    }
  }

  var CSS = '#zgoda-bar{position:fixed;left:16px;bottom:16px;z-index:2147483000;max-width:520px;' +
    'background:#1D1A16;color:#EDE6DB;border:1px solid rgba(201,162,92,.45);border-radius:16px;' +
    'padding:18px 20px;box-shadow:0 12px 40px rgba(0,0,0,.35);font:14px/1.5 "Plus Jakarta Sans",system-ui,sans-serif}' +
    '#zgoda-bar p{margin:0 0 12px}#zgoda-bar a{color:#C9A25C}' +
    '#zgoda-bar .zb{display:flex;gap:10px;flex-wrap:wrap}' +
    '#zgoda-bar button{flex:1 1 160px;cursor:pointer;border-radius:999px;padding:10px 16px;font-family:inherit;font-size:14px;font-weight:600;line-height:1.2;' +
    'border:1px solid #C9A25C;background:transparent;color:#EDE6DB}' +
    '#zgoda-bar button:hover,#zgoda-bar button:focus-visible{background:#C9A25C;color:#1D1A16}' +
    '@media (max-width:640px){#zgoda-bar{left:8px;right:8px;bottom:84px;max-width:none}}';

  function bar() {
    if (document.getElementById('zgoda-bar')) return;
    if (!document.getElementById('zgoda-css')) {
      var st = document.createElement('style'); st.id = 'zgoda-css'; st.textContent = CSS; document.head.appendChild(st);
    }
    var d = document.createElement('div');
    d.id = 'zgoda-bar'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Zgoda na pliki cookies');
    d.innerHTML = '<p>Za Twoją zgodą używamy plików cookies Google Ads, żeby sprawdzać, czy nasze reklamy działają ' +
      '(np. czy ktoś zadzwonił po kliknięciu reklamy). Bez zgody strona działa tak samo. ' +
      '<a href="/polityka-prywatnosci.html#strona">Polityka prywatności</a></p>' +
      '<div class="zb"><button type="button" data-v="nie">Tylko niezbędne</button>' +
      '<button type="button" data-v="tak">Zgadzam się</button></div>';
    d.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-v]');
      if (!b) return;
      var v = b.getAttribute('data-v'); save(v); apply(v); d.remove();
    });
    document.body.appendChild(d);
  }

  // Pomiar kontaktu (konwersja Google Ads) i otwarcia kalendarza
  var last = 0;
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest || typeof window.gtag !== 'function') return;
    var a = t.closest('a[href]');
    var h = a ? a.getAttribute('href') || '' : '';
    var kind = /^tel:/i.test(h) ? 'telefon' : /wa\.me|whatsapp/i.test(h) ? 'whatsapp' : /^mailto:/i.test(h) ? 'email' : null;
    if (kind) {
      var now = Date.now();
      if (now - last < 1500) return;
      last = now;
      gtag('event', 'conversion', { send_to: SEND_TO, value: 1.0, currency: 'PLN' });
      gtag('event', 'kontakt_' + kind);
    } else if (t.closest('[data-booking-open], a[href*="/umow/"]')) {
      gtag('event', 'umow_otwarcie');
    }
  }, true);

  var lastBooked = 0;
  // Potwierdzona rezerwacja w kalendarzu (app.ruszniak.io w okienku) – konwersja „Rezerwacja konsultacji (rkdp.pl)”
  window.addEventListener('message', function (e) {
    if (e.origin !== 'https://app.ruszniak.io' || !e.data || e.data.type !== 'rkdp-umow-booked') return;
    if (typeof window.gtag !== 'function') return;
    var now = Date.now();
    if (now - lastBooked < 5000) return; // ten sam sygnał wysłany ponownie – licz raz
    lastBooked = now;
    var kwota = Number(e.data.kwota) > 0 ? Number(e.data.kwota) : 1.0;
    gtag('event', 'conversion', { send_to: SEND_TO_BOOKING, value: kwota, currency: 'PLN' });
    gtag('event', 'umow_rezerwacja');
  });

  // „Ustawienia cookies” – ponowne otwarcie paska
  document.addEventListener('click', function (e) {
    var o = e.target && e.target.closest && e.target.closest('[data-zgoda-open]');
    if (!o) return;
    e.preventDefault(); bar();
  });

  if (!get()) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bar); else bar();
  }
})();
