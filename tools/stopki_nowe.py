#!/usr/bin/env python3
"""Nowe projekty stopek RKDP – strona testowa rkdp.pl/stopki/nowe/ (ukryta przed wyszukiwarkami).

Uruchom:  python3 tools/stopki_nowe.py
Dane osób bierze z tools/stopki.py (PEOPLE), więc zmiany wystarczy robić w jednym miejscu.
Wygląd strony (style, przyciski kopiowania, instrukcja) kopiuje z stopki/index.html.

Projekty:
  A „Jasna” – układ redakcyjny, pasek marki: logo RKDP | logo KIDP (tylko doradca podatkowy).
  B „Ciemna karta” – jak sekcje strony (#1D1A16 + złoto), przycisk „Umów konsultację”, bez KIDP.
"""
from pathlib import Path
import html
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stopki as base  # noqa: E402

ROOT = base.ROOT
OUT = ROOT / "stopki" / "nowe" / "index.html"
IMG, SITE, BOOK, MAPS, WA_KANC, KIDP_15009 = base.IMG, base.SITE, base.BOOK, base.MAPS, base.WHATSAPP, base.KIDP_15009

INK, TEXT, MUTED, FINE = "#1D1A16", "#4A433B", "#6A6157", "#8A8177"
BRONZE, GOLD, LINE = "#7A5A37", "#D9B98E", "#E3D9CA"
DARK, DARK_LINE, CREAM, CREAM_MUTED = "#1D1A16", "#3A342D", "#F3EBDF", "#A89E91"
FONT = "Montserrat,Arial,Helvetica,sans-serif"
e = html.escape

LEGAL_SHORT = ("RKDP spółka doradztwa podatkowego sp. z o.o., ul. Czereśniowa 28d, 55-010 Ozorzyce · "
               "Sąd Rejonowy dla Wrocławia-Fabrycznej we Wrocławiu, VI Wydział Gospodarczy KRS · KRS 0000812185 · "
               "NIP 8992871126 · REGON 384812329 · kapitał zakładowy 50.000,00 zł, pokryty w całości · "
               "podmiot uprawniony do doradztwa podatkowego nr 855.")
SECRECY = ("Wiadomość może zawierać informacje objęte tajemnicą doradcy podatkowego. Jeżeli nie jest Pan/Pani jej adresatem, "
           "prosimy o poinformowanie nadawcy i usunięcie wiadomości. Informacje o przetwarzaniu danych osobowych: "
           f'<a href="{SITE}/polityka-prywatnosci.html" style="color:{BRONZE};">rkdp.pl/polityka-prywatnosci</a>.')


def wa_url(p):
    return ("https://wa.me/" + p["phone"].replace(" ", "").lstrip("+")) if p["phone"] else WA_KANC


def img(file, w, h, alt):
    src = IMG + file
    return (f'<img src="{src}" data-abs="{src}" width="{w}" height="{h}" alt="{alt}" '
            f'style="display:block;width:{w}px;height:{h}px;border:0;">')


def role(p):
    return p["title"]


def legal(color_link=BRONZE):
    return f"""<tr>
    <td style="padding:14px 0 0 0;font-size:9px;line-height:1.55;color:{FINE};max-width:520px;">
      {LEGAL_SHORT}<div style="height:6px;line-height:6px;font-size:1px;">&nbsp;</div>{SECRECY}
    </td>
  </tr>"""


def greeting(p):
    return (f'<tr><td style="padding:0 0 14px 0;font-size:13px;line-height:1.4;color:{TEXT};">'
            f'{e(p.get("greeting", "Pozdrawiam serdecznie,"))}</td></tr>')


def sub_a(p):
    if not p.get("sub"):
        return ""
    return f'\n      <div style="font-size:11px;line-height:1.4;color:{MUTED};padding-top:1px;">{e(p["sub"])}</div>'


# ---------- A: jasna, redakcyjna, z KIDP ----------
def design_a(p, kidp):
    dot = f'<span style="color:{GOLD};">&nbsp;&nbsp;/&nbsp;&nbsp;</span>'
    line1 = []
    if p["phone"]:
        line1.append(f'<a href="tel:{p["phone"].replace(" ", "")}" style="color:{INK};text-decoration:none;font-weight:600;">{e(p["phone"])}</a>')
    line1.append(f'<a href="{wa_url(p)}" style="color:{BRONZE};text-decoration:none;font-weight:600;">WhatsApp{"" if p["phone"] else " kancelarii"}</a>')
    line2 = (f'<a href="mailto:{p["email"]}" style="color:{INK};text-decoration:none;">{e(p["email"])}</a>{dot}'
             f'<a href="{SITE}" style="color:{INK};text-decoration:none;">rkdp.pl</a>')
    brand = (f'<td style="padding:0 16px 0 0;vertical-align:middle;">'
             f'<a href="{SITE}" style="text-decoration:none;">{img("stopka-logo.png", 116, 34, "RKDP spółka doradztwa podatkowego")}</a></td>')
    if kidp:
        brand += (f'<td style="padding:0 16px;vertical-align:middle;border-left:1px solid {LINE};">'
                  f'<a href="{KIDP_15009}" target="_blank" style="text-decoration:none;">'
                  f'{img("stopka-kidp.png", 44, 34, "Krajowa Izba Doradców Podatkowych – doradca podatkowy nr 15009")}</a></td>')
    brand += (f'<td style="padding:0 0 0 16px;vertical-align:middle;border-left:1px solid {LINE};font-size:11px;line-height:1.55;color:{MUTED};white-space:nowrap;">'
              f'<a href="{MAPS}" target="_blank" style="color:{MUTED};text-decoration:none;">ul. Beaty Artemskiej 11/44<br>52-234 Wrocław</a></td>')
    return f"""<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:{FONT};color:{INK};">
  {greeting(p)}
  <tr>
    <td style="padding:0;">
      <div style="font-size:17px;font-weight:700;letter-spacing:-0.3px;line-height:1.2;color:{INK};">{e(p["name"])}</div>
      <div style="font-size:12px;line-height:1.4;color:{BRONZE};padding-top:3px;">{e(role(p))}</div>{sub_a(p)}
    </td>
  </tr>
  <tr>
    <td style="padding:12px 0 12px 0;">
      <div style="width:40px;height:2px;line-height:2px;font-size:1px;background:{GOLD};">&nbsp;</div>
    </td>
  </tr>
  <tr>
    <td style="font-size:12px;line-height:1.75;color:{TEXT};">
      {dot.join(line1)}<br>
      {line2}<br>
      <a href="{BOOK}" style="color:{BRONZE};text-decoration:none;font-weight:700;">Umów konsultację podatkową</a>
    </td>
  </tr>
  <tr>
    <td style="padding:16px 0 0 0;">
      <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
        <tr>{brand}</tr>
      </table>
    </td>
  </tr>
  <tr>
    <td style="padding:16px 0 0 0;">
      <div style="border-top:1px solid {LINE};width:520px;max-width:100%;height:1px;line-height:1px;font-size:1px;">&nbsp;</div>
    </td>
  </tr>
  {legal()}
</table>"""


# ---------- B: ciemna karta jak na stronie, bez KIDP ----------
def design_b(p):
    def cell(label, value_html, last=False):
        pad = "0" if last else "0 22px 0 0"
        return (f'<td style="padding:{pad};vertical-align:top;">'
                f'<div style="font-size:9px;font-weight:600;letter-spacing:1.4px;text-transform:uppercase;color:{CREAM_MUTED};padding-bottom:3px;">{label}</div>'
                f'<div style="font-size:12px;line-height:1.4;color:{CREAM};white-space:nowrap;">{value_html}</div></td>')
    cells = []
    if p["phone"]:
        cells.append(cell("Telefon", f'<a href="tel:{p["phone"].replace(" ", "")}" style="color:{CREAM};text-decoration:none;">{e(p["phone"])}</a>'))
    cells.append(cell("E-mail", f'<a href="mailto:{p["email"]}" style="color:{CREAM};text-decoration:none;">{e(p["email"])}</a>'))
    cells.append(cell("Kancelaria", f'<a href="{MAPS}" target="_blank" style="color:{CREAM};text-decoration:none;">Wrocław, Jagodno</a>', last=True))
    return f"""<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:{FONT};color:{INK};">
  {greeting(p)}
  <tr>
    <td style="padding:0;">
      <table cellpadding="0" cellspacing="0" border="0" bgcolor="{DARK}" style="border-collapse:separate;background:{DARK};border-radius:14px;width:520px;max-width:100%;">
        <tr>
          <td style="padding:22px 24px 20px 24px;">
            <table cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;">
              <tr>
                <td style="vertical-align:top;">
                  <div style="font-size:17px;font-weight:700;letter-spacing:-0.3px;line-height:1.2;color:{CREAM};">{e(p["name"])}</div>
                  <div style="font-size:10px;font-weight:600;letter-spacing:1.4px;text-transform:uppercase;color:{GOLD};padding-top:5px;">{e(role(p))}</div>{('<div style="font-size:11px;color:' + CREAM_MUTED + ';padding-top:3px;">' + e(p["sub"]) + '</div>') if p.get("sub") else ""}
                </td>
                <td align="right" style="vertical-align:top;text-align:right;">
                  <a href="{SITE}" style="text-decoration:none;display:inline-block;">{img("stopka-logo.png", 122, 36, "RKDP spółka doradztwa podatkowego")}</a>
                </td>
              </tr>
            </table>
            <div style="border-top:1px solid {DARK_LINE};height:1px;line-height:1px;font-size:1px;margin:16px 0 14px 0;">&nbsp;</div>
            <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
              <tr>{"".join(cells)}</tr>
            </table>
            <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin-top:16px;">
              <tr>
                <td bgcolor="{GOLD}" style="background:{GOLD};border-radius:999px;">
                  <a href="{BOOK}" style="display:inline-block;padding:8px 16px;font-size:12px;font-weight:700;color:{DARK};text-decoration:none;white-space:nowrap;">Umów konsultację &rarr;</a>
                </td>
                <td style="padding:0 0 0 16px;font-size:12px;white-space:nowrap;">
                  <a href="{wa_url(p)}" style="color:{GOLD};text-decoration:none;font-weight:600;">WhatsApp</a><span style="color:{DARK_LINE};">&nbsp;&nbsp;|&nbsp;&nbsp;</span><a href="{SITE}" style="color:{GOLD};text-decoration:none;font-weight:600;">rkdp.pl</a>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td>
  </tr>
  {legal()}
</table>"""


# ---------- C i D: obecna stopka, inne położenie logo ----------
def _main_parts(p):
    f = base.full(p)
    a = f.index('border-right:2px solid')
    a = f.index('>', a) + 1
    b = f.index('</td>', a)
    left = f[a:b]
    legal_start = f.index('<tr>\n    <td colspan="2" style="padding:18px')
    legal = f[legal_start:f.rindex('</table>')]
    g_end = left.index('</div>') + len('</div>')
    greeting_html = left[:g_end].strip()
    line_at = left.index('<div style="padding:12px 0 12px 0;">')
    head = left[g_end:line_at].strip()
    rest = left[line_at:].strip()
    return greeting_html, head, rest, legal


def _logo(w, h):
    return f'<a href="{SITE}" style="text-decoration:none;display:inline-block;">{img("stopka-logo.png", w, h, "RKDP spółka doradztwa podatkowego")}</a>'


def design_c(p):
    """Jedna kolumna; na dole logo | złota kreska | „Umów konsultację podatkową”."""
    g, head, rest, legal = _main_parts(p)
    import re
    rest = re.sub(r'\s*<div style="font-size:12px;line-height:1.4;padding-top:8px;"><a href="[^"]*"[^>]*>Umów konsultację podatkową &rarr;</a></div>', "", rest)
    return f"""<table cellpadding="0" cellspacing="0" border="0" width="480" style="border-collapse:collapse;font-family:{FONT};color:{INK};width:480px;">
  <tr>
    <td style="padding:0;vertical-align:top;">
      {g}
      {head}
      {rest}
      <table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin-top:16px;">
        <tr>
          <td style="padding:0 20px 0 0;vertical-align:middle;">{_logo(130, 38)}</td>
          <td style="padding:6px 0 6px 20px;vertical-align:middle;border-left:2px solid {GOLD};font-size:12px;line-height:1.4;white-space:nowrap;">
            <a href="{BOOK}" style="color:{BRONZE};text-decoration:none;font-weight:700;">Umów konsultację podatkową &rarr;</a>
          </td>
        </tr>
      </table>
    </td>
  </tr>
  {legal}
</table>"""


def design_d(p):
    """Propozycja: logo w nagłówku, na wysokości nazwiska – jak na papierze firmowym."""
    g, head, rest, legal = _main_parts(p)
    return f"""<table cellpadding="0" cellspacing="0" border="0" width="480" style="border-collapse:collapse;font-family:{FONT};color:{INK};width:480px;">
  <tr>
    <td colspan="2" style="padding:0;">{g}</td>
  </tr>
  <tr>
    <td style="padding:0;vertical-align:top;">
      {head}
    </td>
    <td align="right" style="padding:0 0 0 20px;vertical-align:top;text-align:right;width:130px;">
      {_logo(130, 38)}
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:0;">
      {rest}
    </td>
  </tr>
  {legal}
</table>"""


def block(sig_id, inner, label, note=""):
    n = f'\n  <p class="note">{note}</p>' if note else ""
    return f"""  <h3>{label}</h3>{n}
  <div class="preview" id="{sig_id}">
{inner}
  </div>
  <div class="actions">
    <button data-copy="{sig_id}">Kopiuj stopkę</button>
    <button class="alt" data-code="{sig_id}">Kopiuj kod HTML</button>
    <span class="ok" id="ok-{sig_id}"></span>
  </div>
"""


ARCHIWUM = ROOT / "tools" / "stopki_archiwum"


def archived_blocks(pid):
    """Zapisane wcześniejsze wersje głównych stopek (tools/stopki_archiwum/RRRR-MM-DD/) – nigdy nie giną."""
    out = []
    if not ARCHIWUM.exists():
        return ""
    for d in sorted((x for x in ARCHIWUM.iterdir() if x.is_dir()), reverse=True):
        data = ".".join(reversed(d.name.split("-")))
        for kind, label in (("full", "pełna"), ("short", "krótka (odpowiedzi)")):
            f = d / f"{pid}-{kind}.html"
            if f.exists():
                out.append(block(f"sig-{pid}-arch-{d.name}-{kind}", f.read_text(encoding="utf-8"),
                                 f"Wersja główna z {data} – {label}"))
    return "".join(out)


def content():
    nav = "".join(f'<a href="#p-{p["id"]}">{e(p.get("nav", p["name"]))}</a>' for p in base.PEOPLE)
    out = [f'<nav class="people">{nav}</nav>\n']
    for p in base.PEOPLE:
        out.append(f'\n  <section class="person" id="p-{p["id"]}">\n  <h2>{e(p["name"])}</h2>\n')
        out.append(archived_blocks(p["id"]))
        if p["id"] == "ruszniak":
            out.append(block(f'sig-{p["id"]}-a-kidp', design_a(p, True), "Projekt A – jasna, z logo KIDP"))
            out.append(block(f'sig-{p["id"]}-a', design_a(p, False), "Projekt A – jasna, bez logo KIDP"))
        else:
            out.append(block(f'sig-{p["id"]}-a', design_a(p, False), "Projekt A – jasna"))
        out.append(block(f'sig-{p["id"]}-c', design_c(p), "Wariant C – obecna stopka, logo pod adresem kancelarii"))
        out.append(block(f'sig-{p["id"]}-d', design_d(p), "Wariant D – obecna stopka, logo w nagłówku obok nazwiska (propozycja)"))
        out.append(block(f'sig-{p["id"]}-b', design_b(p), "Projekt B – ciemna karta (bez KIDP)"))
        out.append("  </section>\n")
    out.append("\n  ")
    return "".join(out)


if __name__ == "__main__":
    src = (ROOT / "stopki" / "index.html").read_text(encoding="utf-8")
    head = src[:src.index("<body>")].replace("<title>Stopki mailowe – RKDP</title>", "<title>Nowe stopki (test) – RKDP</title>")
    tail = src[src.index("<h2>Jak wstawić</h2>"):]
    intro = """<body>
<div class="wrap">
  <h1>Nowe stopki – wersja testowa</h1>
  <p class="lead">Propozycje nowego wyglądu stopek. Przy każdej osobie najpierw są zapisane wersje stopek głównych (archiwum), potem nowe projekty. Obecne stopki są bez zmian na <a href="/stopki/" style="color:var(--bronze)">rkdp.pl/stopki</a>. Projekt A – jasny, z paskiem marki (logo RKDP i – u doradcy – logo KIDP). Projekt B – ciemna karta w stylu strony, z przyciskiem „Umów konsultację”.</p>

  """
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(head + intro + content() + tail, encoding="utf-8")
    print("OK:", OUT)
