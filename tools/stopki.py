#!/usr/bin/env python3
"""Generator stopek mailowych RKDP (strona rkdp.pl/stopki – ukryta przed wyszukiwarkami).

Uruchom:  python3 tools/stopki.py
Podmienia w stopki/index.html listę osób i wszystkie stopki (od <nav class="people"> do „Jak wstawić”).
Zmiana danych osoby = edycja listy PEOPLE poniżej i ponowne uruchomienie.
"""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "stopki" / "index.html"

IMG = "https://raw.githubusercontent.com/ruszniak/rkdp/main/img/"
SITE = "https://www.rkdp.pl"
BOOK = "https://www.rkdp.pl/#termin"
MAPS = "https://share.google/HB3UjwwB2j1Pz7IOu"
WHATSAPP = "https://wa.me/48883643565"
KIDP_15009 = "https://kidp.pl/doradca/15009"

INK, TEXT, MUTED, FINE = "#1D1A16", "#4A433B", "#6A6157", "#8A8177"
BRONZE, GOLD, LINE = "#7A5A37", "#D9B98E", "#E3D9CA"
FONT = "Montserrat,Arial,Helvetica,sans-serif"

PEOPLE = [
    dict(id="ruszniak", name="Michał Ruszniak", title="Doradca podatkowy", short="doradca podatkowy",
         sub="nr wpisu 15009",
         phone="+48 883 643 565", whatsapp=True, email="michal.ruszniak@rkdp.pl", kidp=False),
    dict(id="jcwynar", name="Jakub Cwynar", title="Specjalista ds. księgowości", short="specjalista ds. księgowości",
         phone="+48 608 094 642", email="jakub.cwynar@rkdp.pl"),
    dict(id="piechota", name="Natalia Piechota", title="Asystentka doradcy podatkowego",
         short="asystentka doradcy podatkowego", phone="", email="natalia.piechota@rkdp.pl"),
    dict(id="pcwynar", name="Patrycja Cwynar", title="Specjalistka ds. księgowości", short="specjalistka ds. księgowości",
         phone="+48 570 756 975", email="patrycja.cwynar@rkdp.pl"),
    dict(id="gliga", name="Weronika Gliga", title="Księgowa", short="księgowa",
         phone="+48 663 366 546", email="weronika.rzepkowska@m2tax.pl"),
    dict(id="krysiewicz", name="Małgorzata Krysiewicz", title="Specjalista ds. kadr i płac",
         short="specjalista ds. kadr i płac", phone="+48 607 881 353", email="gosia.krysiewicz@m2tax.pl"),
    dict(id="kancelaria", name="Zespół Kancelarii", title="Doradztwo podatkowe · Księgowość", short=None,
         phone="+48 883 643 565", whatsapp=True, email="kancelaria@rkdp.pl", greeting="Pozdrawiamy serdecznie,",
         nav="Kancelaria (ogólna)"),
]

LEGAL = ("RKDP spółka doradztwa podatkowego spółka z ograniczoną odpowiedzialnością z siedzibą w Ozorzycach, "
         "ul. Czereśniowa 28d, 55-010 Ozorzyce, zarejestrowana w Rejestrze Przedsiębiorców prowadzonym przez Sąd Rejonowy "
         "dla Wrocławia-Fabrycznej we Wrocławiu, VI Wydział Gospodarczy Krajowego Rejestru Sądowego, pod numerem "
         "KRS 0000812185; kapitał zakładowy 50.000,00 zł, pokryty w całości; REGON 384812329, NIP 8992871126. "
         "Podmiot wpisany do rejestru osób prawnych uprawnionych do świadczenia usług doradztwa podatkowego pod numerem 855.")
SECRECY = ("Wiadomość może zawierać informacje objęte tajemnicą doradcy podatkowego. Jeżeli nie jest Pan/Pani jej adresatem, "
           "prosimy o poinformowanie nadawcy i usunięcie wiadomości. Informacje o przetwarzaniu danych osobowych: "
           f'<a href="{SITE}/polityka-prywatnosci.html" style="color:{BRONZE};">rkdp.pl/polityka-prywatnosci</a>.')


def tel(p):
    return "tel:" + p.replace(" ", "")


def img(file, w, h, alt, extra=""):
    src = IMG + file
    return (f'<img src="{src}" data-abs="{src}" width="{w}" height="{h}" alt="{alt}" '
            f'style="display:block;width:{w}px;height:{h}px;border:0;{extra}">')


def full_classic(p):
    """Poprzedni układ (logo po prawej za pionową kreską) – zachowany w archiwum i do porównań."""
    e = html.escape
    rows = []
    sep = f' &nbsp;<span style="color:{LINE};">|</span>&nbsp; '
    if p["phone"]:
        wa_url = "https://wa.me/" + p["phone"].replace(" ", "").lstrip("+")
        wa = (f'{sep}<a href="{wa_url}" style="color:{BRONZE};'
              f'text-decoration:none;font-weight:600;">WhatsApp</a>')
        rows.append(f'<span style="color:{BRONZE};font-weight:600;">T</span>&nbsp;&nbsp;<a href="{tel(p["phone"])}" '
                    f'style="color:{INK};text-decoration:none;">{e(p["phone"])}</a>{wa}')
    else:
        rows.append(f'<span style="color:{BRONZE};font-weight:600;">T</span>&nbsp;&nbsp;<a href="{WHATSAPP}" '
                    f'style="color:{BRONZE};text-decoration:none;font-weight:600;">WhatsApp kancelarii</a>')
    rows.append(f'<span style="color:{BRONZE};font-weight:600;">E</span>&nbsp;&nbsp;<a href="mailto:{p["email"]}" '
                f'style="color:{INK};text-decoration:none;">{e(p["email"])}</a>')
    rows.append(f'<span style="color:{BRONZE};font-weight:600;">W</span>&nbsp;&nbsp;<a href="{SITE}" '
                f'style="color:{INK};text-decoration:none;">rkdp.pl</a>')
    sub = (f'\n      <div style="font-size:11px;line-height:1.4;color:{MUTED};padding-top:1px;">{e(p["sub"])}</div>'
           if p.get("sub") else "")
    kidp = ""
    if p.get("kidp"):
        kidp = (f'\n      <a href="{KIDP_15009}" target="_blank" style="text-decoration:none;display:block;padding-top:16px;">'
                + img("stopka-kidp.png", 52, 40, "Krajowa Izba Doradców Podatkowych – doradca podatkowy nr 15009",
                      "") + "</a>")
    return f"""<table cellpadding="0" cellspacing="0" border="0" width="560" style="border-collapse:collapse;font-family:{FONT};color:{INK};width:560px;">
  <tr>
    <td width="360" style="width:360px;padding:0 24px 0 0;vertical-align:top;border-right:2px solid {GOLD};">
      <div style="font-size:13px;line-height:1.4;color:{TEXT};padding-bottom:14px;">{e(p.get("greeting", "Pozdrawiam serdecznie,"))}</div>
      <div style="font-size:17px;font-weight:700;letter-spacing:-0.3px;line-height:1.2;color:{INK};">{e(p["name"])}</div>
      <div style="font-size:12px;line-height:1.4;color:{BRONZE};padding-top:3px;">{e(p["title"])}</div>{sub}
      <div style="padding:12px 0 12px 0;"><div style="width:40px;height:2px;line-height:2px;font-size:1px;background:{GOLD};">&nbsp;</div></div>
      <div style="font-size:12px;line-height:1.6;color:{TEXT};">
        {"<br>".join(rows)}
      </div>
      <div style="font-size:12px;line-height:1.4;padding-top:8px;"><a href="{BOOK}" style="color:{BRONZE};text-decoration:none;font-weight:700;">Umów konsultację podatkową &rarr;</a></div>
      <div style="font-size:11px;line-height:1.6;color:{MUTED};padding-top:6px;white-space:nowrap;"><strong style="color:{INK};font-weight:600;">Kancelaria:</strong> <a href="{MAPS}" target="_blank" style="color:{MUTED};text-decoration:none;">ul. Beaty Artemskiej 11/44, 52-234 Wrocław</a>{"" if p["email"] == "kancelaria@rkdp.pl" else f' &nbsp;<span style="color:{GOLD};">|</span>&nbsp; <a href="mailto:kancelaria@rkdp.pl" style="color:{MUTED};text-decoration:none;">kancelaria@rkdp.pl</a>'}</div>
    </td>
    <td align="right" width="200" style="width:200px;padding:0 0 0 24px;vertical-align:middle;text-align:right;">
      <a href="{SITE}" style="text-decoration:none;display:block;">{img("stopka-logo.png", 150, 44, "RKDP spółka doradztwa podatkowego", "margin-left:auto;")}</a>{kidp}
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:18px 0 0 0;">
      <div style="border-top:1px solid {LINE};width:100%;height:1px;line-height:1px;font-size:1px;">&nbsp;</div>
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:10px 0 0 0;font-size:9px;line-height:1.55;color:{FINE};">
      {LEGAL}
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:6px 0 0 0;font-size:9px;line-height:1.55;color:{FINE};">
      {SECRECY}
    </td>
  </tr>
</table>"""


def _parts(p):
    f = full_classic(p)
    a = f.index('border-right:2px solid')
    a = f.index('>', a) + 1
    b = f.index('</td>', a)
    left = f[a:b]
    legal = f[f.index('<tr>\n    <td colspan="2" style="padding:18px'):f.rindex('</table>')]
    g_end = left.index('</div>') + len('</div>')
    line_at = left.index('<div style="padding:12px 0 12px 0;">')
    return left[:g_end].strip(), left[g_end:line_at].strip(), left[line_at:].strip(), legal


def full(p):
    """Główna stopka (od 02.12.2026): logo w nagłówku, na wysokości imienia i nazwiska."""
    g, head, rest, legal = _parts(p)
    logo = (f'<a href="{SITE}" style="text-decoration:none;display:inline-block;">'
            + img("stopka-logo.png", 130, 38, "RKDP spółka doradztwa podatkowego", "margin-left:auto;") + "</a>")
    return f"""<table cellpadding="0" cellspacing="0" border="0" width="480" style="border-collapse:collapse;font-family:{FONT};color:{INK};width:480px;">
  <tr>
    <td colspan="2" style="padding:0;">{g}</td>
  </tr>
  <tr>
    <td style="padding:0;vertical-align:top;">
      {head}
    </td>
    <td align="right" style="padding:0 0 0 20px;vertical-align:top;text-align:right;width:130px;">
      {logo}
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:0;">
      {rest}
    </td>
  </tr>
  {legal}
</table>"""


def short(p):
    e = html.escape
    first = (f'<a href="{tel(p["phone"])}" style="color:{INK};text-decoration:none;">{e(p["phone"])}</a>' if p["phone"]
             else f'<a href="mailto:{p["email"]}" style="color:{INK};text-decoration:none;">{e(p["email"])}</a>')
    return f"""<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:{FONT};">
  <tr>
    <td style="padding:0 0 0 14px;border-left:2px solid {GOLD};font-size:13px;line-height:1.6;color:{TEXT};">
      <span style="color:{TEXT};">Pozdrawiam serdecznie,</span><br>
      <strong style="color:{INK};font-size:14px;">{e(p["name"])}</strong> · <span style="color:{BRONZE};">{e(p["short"])}</span><br>
      {first} · <a href="{SITE}" style="color:{BRONZE};text-decoration:none;font-weight:600;">RKDP · rkdp.pl</a>
    </td>
  </tr>
</table>"""


def block(sig_id, inner, label):
    return f"""  <h3>{label}</h3>
  <div class="preview" id="{sig_id}">
{inner}
  </div>
  <div class="actions">
    <button data-copy="{sig_id}">Kopiuj stopkę</button>
    <button class="alt" data-code="{sig_id}">Kopiuj kod HTML</button>
    <span class="ok" id="ok-{sig_id}"></span>
  </div>
"""


def body():
    nav = "".join(f'<a href="#p-{p["id"]}">{html.escape(p.get("nav", p["name"]))}</a>' for p in PEOPLE)
    out = [f'<nav class="people">{nav}</nav>\n']
    for p in PEOPLE:
        out.append(f'\n  <section class="person" id="p-{p["id"]}">\n  <h2>{html.escape(p["name"])}</h2>\n')
        out.append(block(f'sig-{p["id"]}-full', full(p), "Pełna stopka"))
        if p.get("short"):
            out.append(block(f'sig-{p["id"]}-short', short(p), "Krótka stopka (odpowiedzi)"))
        out.append("  </section>\n")
    out.append("\n  ")
    return "".join(out)


if __name__ == "__main__":
    s = PAGE.read_text(encoding="utf-8")
    a = s.index('<nav class="people">')
    b = s.index("<h2>Jak wstawić</h2>")
    s = s[:a] + body() + s[b:]
    PAGE.write_text(s, encoding="utf-8")
    print("OK:", PAGE)
