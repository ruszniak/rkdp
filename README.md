# rkdp.pl – strona RKDP spółka doradztwa podatkowego

Strona internetowa kancelarii RKDP spółka doradztwa podatkowego sp. z o.o. (www.rkdp.pl), publikowana na **Vercelu**.
Strona jest w pełni statyczna – nie wymaga żadnych zmiennych środowiskowych ani kroku budowania.

| Ścieżka | Opis |
|---|---|
| `index.html` | Strona główna; fragmenty między `<!-- gen:... -->` uzupełnia generator |
| `<slug>/index.html` | 16 podstron usługowych i lokalnych (generowane) |
| `zespol/`, `cennik/` | Zakładki Zespół i Cennik (generowane z `tools/partials/`) |
| `css/site.css` | Wspólne style podstron |
| `polityka-prywatnosci.html`, `aml.html` | RODO i informacje AML |
| `img/`, `dokumenty/` | Obrazy i dokumenty PDF |
| `sitemap.xml`, `robots.txt` | Mapa strony (generowana) i plik dla wyszukiwarek |
| `tools/` | Generator i treści podstron (nie są publikowane – `.vercelignore`) |

## Jak edytować treści

1. Teksty podstron są w `tools/content_doradztwo.py`, `tools/content_ksiegowosc.py`, `tools/content_lokalne.py`, `tools/content_extra.py`.
2. Po zmianie uruchom `python3 tools/build.py` – przebuduje podstrony, Zespół, Cennik, sitemapę oraz menu, kafelki i stopkę na stronie głównej.
3. Pełne karty zespołu i cennika są w `tools/partials/zespol.html` i `tools/partials/cennik.html` (strona główna ma ich skrócone wersje).

## Wersja strony w stopce
Stopka pokazuje „wersja 1.N z DD.MM.RRRR”, gdzie N to numer kolejnej zmiany w repozytorium.
Przed każdym commitem uruchom `python3 tools/build.py` – generator wpisze aktualną wersję na wszystkich stronach.

## Google Ads i zgoda na cookies
- Tag Google Ads `AW-18536853935` jest wstawiany w `<head>` wszystkich stron przez `tools/build.py` (stała `GTAG_HEAD`; strony pisane ręcznie – `index.html`, `polityka-prywatnosci.html`, `aml.html` – między znacznikami `<!-- gen:gtag -->`).
- Tryb zgody Google (Consent Mode v2): domyślnie wszystko „denied”; pasek zgody i zapamiętanie wyboru (`localStorage: rkdp-zgoda`) są w `js/zgoda.js`. Link „Ustawienia cookies” (`data-zgoda-open`) otwiera pasek ponownie.
- Konwersja „Kontakt – telefon / WhatsApp / e-mail (rkdp.pl)” (`send_to` w `js/zgoda.js`) liczy kliknięcia linków `tel:`, WhatsApp i `mailto:`.
- Konwersja „Rezerwacja konsultacji (rkdp.pl)” – po potwierdzeniu rezerwacji kalendarz z app.ruszniak.io (repo rkdp-rozliczenia, `public/umow/umow.js`) wysyła `postMessage({type: "rkdp-umow-booked"})`; `js/zgoda.js` przyjmuje go tylko z originu https://app.ruszniak.io.
