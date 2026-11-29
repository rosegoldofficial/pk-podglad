"""Generator sekcji wersji kampanijnej. Uruchom z katalogu repo: python3 tools/kampania/build.py
Treść postulatów: tools/kampania/postulaty.json (z dokumentu „Postulaty: rozwinięcie...").
"""
import json, os, re, html
E = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = os.path.join(ROOT, 'src/sections/kampania')
PG = os.path.join(ROOT, 'src/pages')
os.makedirs(S, exist_ok=True)
P = json.load(open(os.path.join(ROOT, 'tools/kampania/postulaty.json'), encoding='utf-8'))
SL = {'1': 'jawny-ratusz', '2': 'nocny-powrot', '3': 'glos-mlodych', '4': 'bezpieczny-kiedrzyn'}
KOMITET = 'Materiał wyborczy KWW „Czas na referendum - Marcin Nocoń 2027”'
FB = 'https://www.facebook.com/mikolajjakubborawski'
MSG = 'https://m.me/mikolajjakubborawski'

MONO = "font-family: 'JetBrains Mono', monospace"
CARD = 'border: 1px solid var(--line); border-radius: 24px; padding: 28px; background: var(--surface); display: flex; flex-direction: column; gap: 12px'
BTN = 'display: inline-flex; align-items: center; justify-content: center; min-height: 52px; padding: 0 26px; border-radius: 999px; text-decoration: none; font-weight: 600; font: inherit; font-weight: 600; cursor: pointer'
INP = 'min-height: 52px; padding: 0 16px; border-radius: 14px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--ink); font: inherit; font-size: 16px'

def eyebrow(t): return f'<p style="margin: 0; {MONO}; font-size: 13px; color: var(--accent)">{t}</p>'
def h2(t, size=56): return f'<h2 style="margin: 0; font-weight: 600; font-size: {size}px; line-height: 1.02; letter-spacing: -0.04em">{t}</h2>'
def h1(t): return f'<h1 style="margin: 0; font-weight: 600; font-size: 88px; line-height: 0.95; letter-spacing: -0.045em">{t}</h1>'
def lead(t): return f'<p style="margin: 0; max-width: 680px; font-size: 18px; line-height: 1.55; color: var(--ink-muted)">{t}</p>'
def btn(h, t, solid=True, goal=None, ext=False):
    g = f' data-goatcounter-click="{goal}"' if goal else ''
    x = ' target="_blank" rel="noopener"' if ext else ''
    st = 'background: var(--accent); color: var(--on-accent); border: 0' if solid else 'border: 1px solid var(--line-strong); color: var(--ink); background: transparent'
    return f'<a href="{h}" class="btn" style="{BTN}; {st}"{g}{x}>{t}</a>'
def sec(id, inner, rv=True, top=False, tight=False):
    pad = '40px 64px 96px' if top else ('0 64px 16px' if tight else '0 64px 96px')
    return f'<section id="{id}"{" class=\"rv\"" if rv else ""} style="padding: {pad}; display: flex; flex-direction: column; gap: 28px">\n{inner}\n</section>'
def grid(items, min=260): return f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax({min}px, 1fr)); gap: 16px">{"".join(items)}\n  </div>'
def photo(label, ratio='4/5'):
    return f'<figure class="kp-photo" style="margin: 0; aspect-ratio: {ratio}; border: 1px dashed var(--line-strong); border-radius: 20px; display: flex; align-items: flex-end; padding: 16px; background: var(--surface)"><figcaption style="{MONO}; font-size: 12px; color: var(--ink-muted)">[zdjęcie: {label}]</figcaption></figure>'
def anim(s):
    s = s.replace('<div style="display: grid; grid-template-columns: repeat(auto-fit', '<div class="kp-stag" style="display: grid; grid-template-columns: repeat(auto-fit')
    s = s.replace('<div style="border: 1px solid var(--line); border-radius: 24px', '<div class="kp-card" style="border: 1px solid var(--line); border-radius: 24px')
    s = s.replace('<figure style="border: 1px solid var(--line); border-radius: 24px', '<figure class="kp-card" style="border: 1px solid var(--line); border-radius: 24px')
    s = s.replace('<details style="border', '<details class="kp-card" style="border')
    s = s.replace('<article id=', '<article class="rv" id=')
    return s
def w(name, s): open(os.path.join(S, name), 'w', encoding='utf-8').write(anim(s) + '\n')
def has_art(p): return bool(p['art'])

def clean(t):
    """Teksty z FB na język strony."""
    for a, b in [(' Jutro napiszę, co z tym zrobić.', ''), (' Źródła w komentarzu.', ' Źródła pod artykułem.'),
                 ('udostępnij ten post', 'udostępnij tę stronę'), ('Napisz w komentarzu', 'Napisz do mnie'),
                 ('napisz w komentarzu', 'napisz do mnie'), (' albo wyślij zdjęcie', ''), ('Pełny tekst propozycji: mikolajborawski.pl', ''),
                 ('Źródło: archiwum MZD i aktualne rozkłady.', 'Źródło: archiwum MZD i aktualne rozkłady jazdy.')]:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()

SOURCES = {
 '1': [('Rzecznik Praw Obywatelskich: nagrywanie posiedzeń komisji rady gminy, wystąpienie do Sejmu', 'https://bip.brpo.gov.pl/pl/content/rpo-komisje-rady-gminy-nagrywanie-sejm'),
       ('Ministerstwo Finansów: Centralny Rejestr Umów JSFP od 1 lipca 2026 r.', 'https://www.gov.pl/web/finanse/centralny-rejestr-umow-jsfp--kluczowy-etap-1-lipca-2026-r'),
       ('Statut Miasta Częstochowy (uchwała nr 108.VIII.2019 z późn. zm.), § 36', None)],
 '2': [('Archiwum MZD Częstochowa: zawieszenie weekendowej komunikacji nocnej od 20.03.2020 [SPRAWDZIĆ link]', None),
       ('Rozkłady jazdy MZDiT Częstochowa: linia nocna 80 [SPRAWDZIĆ link]', None)],
 '3': [('Uchwała Sejmu RP z 29 maja 2026 r. (M.P. 2026 poz. 568): pierwsza młodzieżowa rada w Polsce w Częstochowie, 1990', 'https://eli.gov.pl/api/acts/MP/2026/568/text/I/M20260568.pdf'),
       ('Uchwała Sejmu RP ustanawiająca 19 września Dniem Młodzieżowych Rad i Sejmików (M.P. 2022 poz. 1276)', 'https://eli.gov.pl/api/acts/MP/2022/1276/text/I/M20221276.pdf'),
       ('Statut Młodzieżowej Rady Miasta Częstochowy (uchwała nr 344.XXV.2020), § 1 ust. 8 i § 4', None)],
 '4': [],
}

# ---------- START ----------
w('dlaczego.html', sec('dlaczego', tight=True, inner= f'''  {eyebrow('~/dlaczego-ja')}
  {h2('Dlaczego ja?')}
  {grid([f"""
    <div style="{CARD}"><span style="{MONO}; color: var(--accent)">01 · referendum</span><h3 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em">Już raz pokazaliśmy, że się da</h3><p style="margin: 0; color: var(--ink-muted); font-size: 17px; line-height: 1.55">Współkoordynowałem zbiórkę podpisów pod referendum. Złożyliśmy 22 441 podpisów, a mieszkańcy 25 października zdecydowali o odwołaniu władz miasta.</p></div>""",
  f"""
    <div style="{CARD}"><span style="{MONO}; color: var(--accent)">02 · kiedrzyn</span><h3 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em">Mieszkam tu od urodzenia</h3><p style="margin: 0; color: var(--ink-muted); font-size: 17px; line-height: 1.55">Znam każde ciemne przejście i dziurawy chodnik na Kiedrzynie. Nie muszę pytać sztabu, co tu trzeba naprawić.</p></div>""",
  f"""
    <div style="{CARD}"><span style="{MONO}; color: var(--accent)">03 · jawność</span><h3 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em">Sprawdzam, zanim uwierzę</h3><p style="margin: 0; color: var(--ink-muted); font-size: 17px; line-height: 1.55">Zajmuję się cyberbezpieczeństwem i jawnymi danymi. Chcę, żeby wydatki miasta i prace komisji dało się sprawdzić w 5 minut.</p></div>"""])}'''))

w('kim.html', sec('kim', f'''  <div style="display: flex; flex-wrap: wrap; gap: 40px; align-items: center">
    <div style="flex: 0 1 300px">{photo('ja na Kiedrzynie, naturalne, nie studyjne', '4/5')}</div>
    <div style="flex: 1 1 420px; display: flex; flex-direction: column; gap: 16px">
      {eyebrow('~/kim-jestem')}
      {h2('Mikołaj, 21 lat, Kiedrzyn.', 48)}
      <p style="margin: 0; font-size: 18px; line-height: 1.65">Urodziłem się i wychowałem w Częstochowie. Przez 11 lat biegałem w CKS Budowlani, startowałem w Mistrzostwach Polski. Bieganie nauczyło mnie jednego: wynik to suma setek nudnych treningów, a nie jednego zrywu.</p>
      <p style="margin: 0; font-size: 18px; line-height: 1.65; color: var(--ink-muted)">Na co dzień pracuję w marketingu, po godzinach uczę się cyberbezpieczeństwa i piszę porady dla mieszkańców, jak nie dać się oszukać. W 2026 roku razem z grupą mieszkańców zebraliśmy podpisy pod referendum. Teraz chcę pilnować miasta od środka.</p>
      <div style="display: flex; gap: 12px; flex-wrap: wrap">{btn('/o-mnie/', 'Więcej o mnie', False)}</div>
    </div>
  </div>'''))

votes = ''.join(f'<button type="button" class="kp-vote pill" data-vote="{E(p["name"])}" style="{BTN}; border: 1px solid var(--line-strong); background: transparent; color: var(--ink); justify-content: flex-start; min-height: 60px; text-align: left">0{p["n"]} · {E(p["name"])}</button>' for p in P)
w('ankieta.html', sec('ankieta', f'''  <div style="{CARD}; padding: 40px; gap: 20px">
    {eyebrow('~/ankieta · 10 sekund')}
    {h2('Który postulat jest dla Ciebie najważniejszy?', 40)}
    <div class="kp-votes" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 10px">{votes}</div>
    <p class="kp-vote-ok" hidden style="margin: 0; color: var(--accent); font-weight: 600">Dzięki! Twój głos pomoże mi ustalić, od czego zacząć.</p>
    <p style="margin: 0; font-size: 13px; color: var(--ink-faint)">Anonimowo: nie zbieram żadnych danych osobowych, tylko wybrany postulat.</p>
  </div>'''))

MEDIA = [
 ('wCzestochowie.pl', 'Budowlani zdobywają medale w nowym sezonie letnim: Mikołaj Borawski, 400 m', 'http://wczestochowie.pl/artykul/37501,budowlani-zdobywaja-juz-medale-w-nowym-sezonie-letnim'),
 ('Gazeta Częstochowska', 'Mistrzostwa w biegach przełajowych 2020: srebrny medal na 2000 m', 'https://gazetacz.com.pl/miedzywojewodzkie-mistrzostwa-u-16-oraz-mistrzostwa-wojewodztwa-u-18-u-20-i-seniorow-w-biegach-przelajowych-konopiska-2020/'),
 ('wCzestochowie.pl', 'Mistrzostwa Polski: 10. miejsce na 1000 m z przeszkodami', 'http://www.wczestochowie.pl/artykul/36055,michal-piatek-zlotym-medalista-mistrzostw-polski-w-biegach-gorskich'),
 ('World Athletics', 'Mistrzostwa Śląska U20, 400 m: 51,29 s', 'https://worldathletics.org/competition/calendar-results/results/7199569'),
]
w('media.html', sec('media', f'''  {eyebrow('~/pisali-o-mnie')}
  {h2('Pisali o mnie', 40)}
  {grid([f"""
    <a href="{u}" target="_blank" rel="noopener" class="card" style="{CARD}; text-decoration: none"><span style="{MONO}; font-size: 13px; color: var(--accent)">{E(s)}</span><span style="font-size: 18px; line-height: 1.4">{E(t)}</span><span class="go" style="margin-top: auto; color: var(--ink-muted)">Czytaj ↗</span></a>""" for s, t, u in MEDIA], 240)}
  <p style="margin: 0; font-size: 14px; color: var(--ink-faint)">[Dopiszę artykuły o referendum, w których pada moje nazwisko, gdy je wskażesz.]</p>'''))

PARENT = [('pierwszy-telefon-dziecka', 'Pierwszy telefon dziecka'), ('gry-online-dziecka', 'Roblox, Fortnite, Discord: co rodzic powinien wiedzieć'),
          ('oszustwa-w-grach', 'Oszustwa w grach online'), ('zakupy-w-grach', 'Zakupy w grach'),
          ('umowa-rodzinna', 'Umowa rodzinna o internecie'), ('zdjecia-dzieci', 'Zdjęcia dzieci w sieci')]
w('rodzice.html', sec('rodzice', f'''  {eyebrow('~/dla-rodzicow')}
  {h2('Dla rodziców', 40)}
  {lead('Dzieci uczą się samorządu w Młodzieżowej Radzie Miasta, a internetu często same. Dla jednego i drugiego mam coś konkretnego.')}
  {grid([f"""
    <a href="/program/#glos-mlodych" class="card" style="{CARD}; text-decoration: none; border-color: var(--accent-line); background: var(--accent-deep)"><span style="{MONO}; font-size: 13px; color: var(--accent)">postulat</span><span style="font-size: 22px; font-weight: 600">Młodzieżowa Rada z własnym budżetem, bez partii</span><span class="go" style="margin-top: auto; color: var(--accent)">Czytaj →</span></a>"""] +
  [f"""
    <a href="/porady/{s}/" class="card" style="{CARD}; text-decoration: none"><span style="{MONO}; font-size: 13px; color: var(--ink-muted)">porada</span><span style="font-size: 20px; font-weight: 600; line-height: 1.25">{E(t)}</span><span class="go" style="margin-top: auto; color: var(--accent)">Czytaj →</span></a>""" for s, t in PARENT], 220)}'''))

w('wkurza.html', sec('wkurza', f'''  <form class="kp-form" data-kind="Kiedrzyn: co wkurza" style="{CARD}; padding: 40px; gap: 16px" novalidate>
    {eyebrow('~/jedno-zdanie')}
    {h2('Co na Kiedrzynie najbardziej Cię wkurza?', 40)}
    {lead('Jedno zdanie wystarczy. Ciemne przejście, dziura, brak kosza, autobus. Zbieram to do listy zgłoszeń.')}
    <div style="display: flex; gap: 10px; flex-wrap: wrap">
      <input name="message" required minlength="5" placeholder="np. brak światła przy przejściu na Ludowej" aria-label="Co Cię wkurza" style="{INP}; flex: 1 1 320px">
      <button type="submit" style="{BTN}; background: var(--accent); color: var(--on-accent); border: 0" data-goatcounter-click="wkurza-wyslij">Wyślij</button>
    </div>
    <p class="kp-ok" hidden style="margin: 0; color: var(--accent); font-weight: 600">Dzięki, mam to. Trafi na listę zgłoszeń.</p>
    <p style="margin: 0; font-size: 13px; color: var(--ink-faint)">Bez imienia i maila: wysyłasz tylko to zdanie.</p>
  </form>'''))

w('pomoc.html', sec('pomoc-cta', f'''  <div style="{CARD}; padding: 40px; flex-direction: row; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
    <div style="flex: 1 1 420px; display: flex; flex-direction: column; gap: 10px">
      {eyebrow('~/pomoc')}
      {h2('Masz godzinę w tygodniu? Pomóż.', 40)}
      {lead('Ulotki na Kiedrzynie, udostępnienie posta, rozmowa z sąsiadem. Każda forma się liczy. A jeśli nie masz czasu, obserwuj mnie, żeby nic Cię nie ominęło.')}
    </div>
    <div style="display: flex; gap: 12px; flex-wrap: wrap">{btn('/kontakt/#pomoc', 'Chcę pomóc', goal='cta-pomoc')}{btn(FB, 'Obserwuj na Facebooku', False, goal='cta-obserwuj', ext=True)}</div>
  </div>'''))

w('kandydat.html', sec('kandydat', f'''  <div style="border: 1px solid var(--accent-line); border-radius: 28px; padding: 40px; background: var(--accent-deep); display: flex; flex-wrap: wrap; gap: 32px; align-items: center; justify-content: space-between">
    <div style="flex: 1 1 480px; display: flex; flex-direction: column; gap: 12px">
      {eyebrow('~/kandydat · wybory 24 stycznia 2027')}
      {h2('Kandyduję do Rady Miasta Częstochowy.', 48)}
      {lead('Okręg nr 1, miejsce 4 na liście KWW „Czas na referendum - Marcin Nocoń 2027”. Głos młodych w radzie miasta, bez partyjnych układów.')}
    </div>
    <div style="display: flex; flex-wrap: wrap; gap: 12px">{btn('/wybory/', 'Jak na mnie zagłosować', goal='cta-glosuj')}{btn('/program/', 'Zobacz program', False, goal='cta-program')}</div>
  </div>'''))

cards = ''.join(f'''
    <a href="/program/#{SL[p['n']]}" class="card" style="{CARD}; text-decoration: none">
      <span style="{MONO}; color: var(--accent)">0{p['n']}</span>
      <span style="font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.15">{E(p['name'])}</span>
      <span style="color: var(--ink-muted); font-size: 16px; line-height: 1.5">{E(p['one'])}</span>
      <span class="go" style="margin-top: auto; color: var(--accent)">Czytaj →</span>
    </a>''' for p in P)
w('program-skrot.html', sec('program', f'''  {eyebrow('~/program')}
  {h2('Od tego zacznę')}
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px">{cards}
  </div>'''))

q = ''.join(f'''
    <figure style="{CARD}; margin: 0">
      <blockquote style="margin: 0; font-size: 20px; line-height: 1.5">„[Cytat do uzupełnienia: prawdziwa osoba, za zgodą]”</blockquote>
      <figcaption style="{MONO}; font-size: 13px; color: var(--ink-muted)">[Imię i nazwisko] · [kim jest / dzielnica]</figcaption>
    </figure>''' for _ in range(3))
w('poparcia.html', '<!-- POPARCIA: tylko prawdziwe cytaty za zgodą autorów. Puste = usuń sekcję przed startem. -->\n' + sec('poparcia', f'''  {eyebrow('~/poparcia')}
  {h2('Kto mnie popiera', 40)}
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">{q}
  </div>'''))

# ---------- PROGRAM ----------
def share(url, title):
    return f'''<div class="kp-share" style="display: flex; gap: 10px; flex-wrap: wrap">
      <a href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmikolajborawski.pl{url}" target="_blank" rel="noopener" class="btn" style="{BTN}; min-height: 44px; padding: 0 18px; border: 1px solid var(--line-strong); color: var(--ink)" data-goatcounter-click="share-fb{url}">Udostępnij na Facebooku</a>
      <button type="button" class="kp-copy" data-url="https://mikolajborawski.pl{url}" style="{BTN}; min-height: 44px; padding: 0 18px; border: 1px solid var(--line-strong); background: transparent; color: var(--ink)" data-goatcounter-click="share-copy{url}">Kopiuj link</button>
    </div>'''

def nopromise(p):
    for x in p['art']:
        if x.startswith('Czego nie obiecuję.'): return x.replace('Czego nie obiecuję. ', '')
    return None

blocks = ''
for p in P:
    s = SL[p['n']]
    parts = ''.join(f'''
      <div style="{CARD}">
        <span style="{MONO}; font-size: 13px; color: var(--accent)">część {E(x['label'])}</span>
        {f'<span style="{MONO}; font-size: 22px; font-weight: 700; color: var(--accent)">{E(x["num"])}</span>' if x['num'] else ''}
        <h3 style="margin: 0; font-size: 22px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.2">{E(x['title'])}</h3>
        <p style="margin: 0; font-size: 16px; line-height: 1.5; color: var(--ink-soft)">{E(x['sub'])}</p>
        <p style="margin: 0; color: var(--ink-muted); font-size: 16px; line-height: 1.6">{E(clean(x['fb']))}</p>
      </div>''' for x in p['parts'])
    np = nopromise(p)
    npb = f'''
    <div style="border-left: 3px solid var(--accent); padding: 6px 0 6px 20px; max-width: 760px"><span style="{MONO}; font-size: 13px; color: var(--accent)">czego nie obiecuję</span><p style="margin: 6px 0 0; font-size: 18px; line-height: 1.55">{E(np)}</p></div>''' if np else ''
    more = btn(f'/aktualnosci/{s}/', 'Przeczytaj całość →', False, goal=f'program-czytaj-{s}') if has_art(p) else ''
    blocks += f'''
  <article id="{s}" style="display: flex; flex-direction: column; gap: 20px; padding-top: 40px; border-top: 1px solid var(--line); scroll-margin-top: 100px">
    <span style="{MONO}; color: var(--accent)">postulat 0{p['n']}</span>
    <h2 style="margin: 0; font-weight: 600; font-size: 48px; letter-spacing: -0.035em; line-height: 1.05">{E(p['name'])}</h2>
    <p style="margin: 0; max-width: 760px; font-size: 21px; line-height: 1.5">{E(p['one'])}</p>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">{parts}
    </div>{npb}
    <div style="display: flex; gap: 12px; flex-wrap: wrap">{more}</div>
  </article>'''
nav = ''.join(f'<a href="#{SL[p["n"]]}" class="pill" style="display: inline-flex; align-items: center; min-height: 40px; padding: 0 16px; border-radius: 999px; border: 1px solid var(--line-strong); text-decoration: none; font-size: 14px">0{p["n"]} {E(p["name"])}</a>' for p in P)
w('program.html', f'''<section id="program-pelny" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 32px">
  {eyebrow('~/program')}
  {h1('Program na Kiedrzyn<br><span style="color: var(--ink-faint)">i całą Częstochowę.</span>')}
  {lead('Cztery postulaty, każdy w czterech częściach: problem, rozwiązanie, dowód i to, co z tego masz. Przy każdym piszę też, czego nie obiecuję.')}
  <nav aria-label="Postulaty" style="display: flex; flex-wrap: wrap; gap: 8px">{nav}</nav>{blocks}
</section>''')

# ---------- AKTUALNOŚCI ----------
items = ''
for p in P:
    if not has_art(p): continue
    s = SL[p['n']]
    items += f'''
    <a href="/aktualnosci/{s}/" class="card" style="{CARD}; padding: 0; overflow: hidden; text-decoration: none">
      <img src="/og/k/{s}.jpg" alt="" width="1200" height="630" loading="lazy" style="width: 100%; height: auto; display: block; border-bottom: 1px solid var(--line)">
      <div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 10px; flex: 1">
        <span style="{MONO}; font-size: 13px; color: var(--ink-muted)">postulat 0{p['n']} · {E(p['name'])}</span>
        <h2 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.15">{E(p['art_title'])}</h2>
        <p style="margin: 0; color: var(--ink-muted); font-size: 16px; line-height: 1.6">{E(p['art'][0][:200])}…</p>
        <span class="go" style="color: var(--accent); margin-top: auto">Czytaj całość →</span>
      </div>
    </a>'''
w('aktualnosci.html', f'''<section id="aktualnosci" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 28px">
  {eyebrow('~/aktualnosci')}
  {h1('Aktualności')}
  {lead('Pełne wersje tego, co wrzucam na Facebooka i Instagrama. Tu mogę się rozpisać, w socialach jest skrót.')}
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px">{items}
  </div>
</section>''')

os.makedirs(os.path.join(S, 'art'), exist_ok=True)
for p in P:
    if not has_art(p): continue
    s = SL[p['n']]
    paras = ''.join(f'\n    <p style="margin: 0; font-size: 19px; line-height: 1.7{"; font-weight: 600; color: var(--accent)" if i == len(p["art"]) - 1 else ""}">{E(x)}</p>' for i, x in enumerate(p['art']))
    src = ''.join(f'<li>{f"<a href={chr(34)}{u}{chr(34)} target={chr(34)}_blank{chr(34)} rel={chr(34)}noopener{chr(34)}>{E(t)}</a>" if u else E(t)}</li>' for t, u in SOURCES[p['n']])
    srcb = f'\n    <div style="padding-top: 16px; border-top: 1px solid var(--line)"><span style="{MONO}; font-size: 13px; color: var(--ink-muted)">źródła</span><ul style="margin: 8px 0 0; padding-left: 20px; color: var(--ink-muted); font-size: 15px; line-height: 1.7">{src}</ul></div>' if src else ''
    w(f'art/{s}.html', f'''<section id="artykul" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 22px; max-width: 860px">
    <a href="/aktualnosci/" style="{MONO}; font-size: 13px; color: var(--ink-muted); text-decoration: none">← aktualności</a>
    {eyebrow('postulat 0' + p['n'] + ' · ' + E(p['name']))}
    <h1 style="margin: 0 0 4px; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">{E(p['art_title'])}</h1>
    <img src="/og/k/{s}.jpg" alt="" width="1200" height="630" style="width: 100%; height: auto; border-radius: 20px; border: 1px solid var(--line)">
    {share(f'/aktualnosci/{s}/', p['art_title'])}{paras}{srcb}
    <a href="/program/#{s}" style="color: var(--accent)">Zobacz postulat w czterech częściach →</a>
    {share(f'/aktualnosci/{s}/', p['art_title'])}
  </section>''')
    d = os.path.join(PG, 'aktualnosci', s); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.astro'), 'w', encoding='utf-8').write(f'''---
import BaseLayout from '../../../layouts/BaseLayout.astro';
import '../../../styles/home.css';
import {{ page }} from '../../../lib/page';
import art from '../../../sections/kampania/art/{s}.html?raw';
import pomoc from '../../../sections/kampania/pomoc.html?raw';
const html = page('/aktualnosci/', [art, pomoc]);
---
<BaseLayout title="{E(p['art_title'])} · Mikołaj Borawski" description="{E(p['one'])}" lang="pl" mountName="home" preloadImage={{false}} type="article" image="/og/k/{s}.jpg">
  <Fragment set:html={{html}} />
</BaseLayout>
''')

# ---------- WYBORY + FAQ ----------
steps = [('01', 'Sprawdź, czy głosujesz w okręgu nr 1', 'Okręg nr 1 to dzielnice: Kiedrzyn, Tysiąclecie, Częstochówka-Parkitka, Śródmieście, Stare Miasto, Trzech Wieszczów i Podjasnogórska. Granice według postanowienia komisarza wyborczego z 2024 r. [SPRAWDZIĆ w obwieszczeniu na 2027 r.]'),
         ('02', 'Znajdź swój lokal wyborczy', 'Adresy lokali poda obwieszczenie prezydenta miasta. Dopiszę je tutaj, gdy zostanie opublikowane. [UZUPEŁNIJ]'),
         ('03', 'Weź dokument ze zdjęciem', 'W lokalu pokażesz dowód osobisty albo inny dokument ze zdjęciem. [SPRAWDZIĆ w wyjaśnieniach PKW]'),
         ('04', 'Postaw jeden znak X', 'Lista KWW „Czas na referendum - Marcin Nocoń 2027”, nr listy [X], miejsce 4: Mikołaj Jakub Borawski. Jeden znak X przy jednym nazwisku.')]
st = [f'''
    <div style="{CARD}"><span style="{MONO}; color: var(--accent)">{n}</span><h3 style="margin: 0; font-size: 22px; font-weight: 600; letter-spacing: -0.02em">{t}</h3><p style="margin: 0; color: var(--ink-muted); font-size: 16px; line-height: 1.6">{d}</p></div>''' for n, t, d in steps]
dz = ['Kiedrzyn', 'Tysiąclecie', 'Częstochówka-Parkitka', 'Śródmieście', 'Stare Miasto', 'Trzech Wieszczów', 'Podjasnogórska']
dzb = ''.join(f'<a href="https://www.google.com/maps/search/{E(x)}+Częstochowa" target="_blank" rel="noopener" class="pill" style="display: inline-flex; align-items: center; min-height: 40px; padding: 0 16px; border-radius: 999px; border: 1px solid var(--line-strong); text-decoration: none; font-size: 14px">{x} ↗</a>' for x in dz)
FAQ = [
 ('Masz 21 lat. Czy dasz radę?', 'Rada miasta to nie egzamin z wieku, tylko z pracy: czytania uchwał, pytania urzędników i pilnowania terminów. W referendum pokazałem, że potrafię zorganizować ludzi i dowieźć efekt. A młodych w radzie dziś praktycznie nie ma, więc ktoś musi zacząć.'),
 ('Z jakiej jesteś partii?', 'Startuję z listy komitetu wyborców „Czas na referendum - Marcin Nocoń 2027”. To komitet mieszkańców, który powstał przy referendum, a nie partia.'),
 ('Kto finansuje Twoją kampanię?', 'Kampanię prowadzi i finansuje komitet wyborczy, zgodnie z Kodeksem wyborczym. Grafiki, filmy i tę stronę robię sam, więc koszty są małe. [SPRAWDZIĆ z pełnomocnikiem finansowym]'),
 ('Dlaczego akurat te cztery postulaty?', 'Bo każdy da się zrobić uchwałą albo wnioskiem radnego i każdy da się sprawdzić. Przy każdym piszę też, czego nie obiecuję.'),
 ('Co zrobisz w pierwszych 100 dniach?', 'Złożę projekt zmiany statutu, żeby komisje rady były nagrywane, wniosek do MZDiT o analizę nocnych linii i pierwsze pisma w sprawie napraw na Kiedrzynie. Każdy krok opiszę tutaj.'),
 ('Jak mogę się z Tobą skontaktować?', 'Napisz przez formularz, na Messengerze albo zadzwoń: 510 684 160. Odpowiadam osobiście.'),
]
faq = ''.join(f'''
    <details style="{CARD}; gap: 8px"><summary style="cursor: pointer; font-size: 20px; font-weight: 600; list-style: none">{E(q)}</summary><p style="margin: 8px 0 0; color: var(--ink-muted); font-size: 17px; line-height: 1.6">{E(a)}</p></details>''' for q, a in FAQ)
w('wybory.html', f'''<section id="wybory" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 28px">
  {eyebrow('~/wybory · 24 stycznia 2027')}
  {h1('Jak na mnie zagłosować?')}
  {lead('Przedterminowe wybory do Rady Miasta Częstochowy odbędą się 24 stycznia 2027. Godziny głosowania i adresy lokali podam z oficjalnych obwieszczeń, gdy zostaną opublikowane.')}
  <div style="display: flex; flex-wrap: wrap; gap: 12px">
    <span style="{CARD}; padding: 18px 24px; flex-direction: row"><b>okręg nr 1</b></span>
    <span style="{CARD}; padding: 18px 24px; flex-direction: row"><b>lista nr [X]</b></span>
    <span style="border: 1px solid var(--accent-line); background: var(--accent-deep); border-radius: 24px; padding: 18px 24px"><b>miejsce 4</b></span>
  </div>
  {grid(st)}
  <div style="display: flex; flex-direction: column; gap: 12px">
    <span style="{MONO}; font-size: 13px; color: var(--ink-muted)">dzielnice okręgu nr 1 (kliknij, żeby zobaczyć na mapie)</span>
    <div style="display: flex; flex-wrap: wrap; gap: 8px">{dzb}</div>
  </div>
  <p style="margin: 0; color: var(--ink-muted); font-size: 14px">Źródła: podział na okręgi z 2024 r. (postanowienie komisarza wyborczego nr 5/2024 z 5 stycznia 2024 r.), Państwowa Komisja Wyborcza (pkw.gov.pl), Urząd Miasta Częstochowy (czestochowa.pl).</p>
  {btn('/kontakt/#przypomnienie', 'Przypomnij mi przed wyborami', goal='cta-przypomnienie')}
</section>
{sec('faq', f"""  {eyebrow('~/pytania')}
  {h2('Pytania, które słyszę najczęściej', 40)}
  <div style="display: flex; flex-direction: column; gap: 10px">{faq}
  </div>""")}''')

# ---------- KONTAKT: pomoc + przypomnienie + messenger ----------
opts = ['Roznoszenie ulotek na Kiedrzynie', 'Udostępnianie postów', 'Grafika lub montaż wideo', 'Rozmowy z sąsiadami', 'Pomoc w dniu wyborów', 'Coś innego']
chk = ''.join(f'<label style="display: flex; gap: 10px; align-items: center; min-height: 44px; font-size: 16px"><input type="checkbox" name="opcje" value="{o}" style="width: 20px; height: 20px; accent-color: var(--accent)">{o}</label>' for o in opts)
RODO = 'Administratorem danych jest Mikołaj Borawski (kontakt@mikolajborawski.pl). Dane wykorzystam tylko w tym celu i usunę najpóźniej 30 dni po wyborach. Szczegóły w <a href="/polityka-prywatnosci/">polityce prywatności</a>.'
w('pomoc-form.html', f'''<span id="pomoc"></span>
<section id="pomoc-form" class="rv" style="padding: 0 64px 96px">
  <form class="kp-form" data-kind="Chcę pomóc" style="{CARD}; padding: 40px; gap: 18px" novalidate>
    {eyebrow('~/chce-pomoc')}
    {h2('Chcę pomóc w kampanii', 40)}
    {lead('Zaznacz, w czym możesz pomóc. Nie musisz mieć doświadczenia ani dużo czasu.')}
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 4px 16px">{chk}</div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px">
      <input name="name" required placeholder="Imię" aria-label="Imię" style="{INP}">
      <input name="contact" required placeholder="Telefon albo e-mail" aria-label="Telefon albo e-mail" style="{INP}">
    </div>
    <label style="display: flex; gap: 10px; align-items: flex-start; font-size: 14px; color: var(--ink-muted)"><input type="checkbox" name="zgoda" required style="width: 20px; height: 20px; margin-top: 2px; accent-color: var(--accent)"><span>Zgadzam się na kontakt w sprawie pomocy w kampanii. {RODO}</span></label>
    <div style="display: flex; gap: 12px; flex-wrap: wrap; align-items: center">
      <button type="submit" style="{BTN}; background: var(--accent); color: var(--on-accent); border: 0" data-goatcounter-click="pomoc-wyslij">Wyślij zgłoszenie</button>
      <a href="{MSG}" target="_blank" rel="noopener" class="btn" style="{BTN}; border: 1px solid var(--line-strong); color: var(--ink)" data-goatcounter-click="messenger">Napisz na Messengerze</a>
    </div>
    <p class="kp-ok" hidden style="margin: 0; color: var(--accent); font-weight: 600">Dzięki! Odezwę się w ciągu kilku dni.</p>
  </form>
</section>''')

w('przypomnienie.html', f'''<span id="przypomnienie"></span>
<section id="przypomnienie-form" class="rv" style="padding: 0 64px 96px">
  <form class="kp-form" data-kind="Przypomnienie o wyborach" style="{CARD}; padding: 40px; gap: 18px; border-color: var(--accent-line); background: var(--accent-deep)" novalidate>
    {eyebrow('~/przypomnienie')}
    {h2('Przypomnę Ci 23 stycznia', 40)}
    {lead('Jedna wiadomość dzień przed wyborami: data, godziny i jak znaleźć lokal. Nic więcej.')}
    <div style="display: flex; gap: 10px; flex-wrap: wrap">
      <input name="contact" required placeholder="Telefon albo e-mail" aria-label="Telefon albo e-mail" style="{INP}; flex: 1 1 280px">
      <button type="submit" style="{BTN}; background: var(--accent); color: var(--on-accent); border: 0" data-goatcounter-click="przypomnienie-wyslij">Przypomnij mi</button>
    </div>
    <label style="display: flex; gap: 10px; align-items: flex-start; font-size: 14px; color: var(--ink-muted)"><input type="checkbox" name="zgoda" required style="width: 20px; height: 20px; margin-top: 2px; accent-color: var(--accent)"><span>Zgadzam się na jedną wiadomość z przypomnieniem o wyborach 24 stycznia 2027. {RODO}</span></label>
    <p class="kp-ok" hidden style="margin: 0; color: var(--accent); font-weight: 600">Zapisane. Odezwę się 23 stycznia.</p>
  </form>
</section>''')

# ---------- UDOSTĘPNIJ ----------
shares = ''.join(f'''
    <div style="{CARD}; padding: 0; overflow: hidden">
      <img src="/udostepnij/{SL[p['n']]}.jpg" alt="Grafika: {E(p['name'])}" width="1080" height="1350" loading="lazy" style="width: 100%; height: auto; display: block">
      <div style="padding: 20px; display: flex; flex-direction: column; gap: 10px">
        <span style="font-weight: 600; font-size: 18px">{E(p['name'])}</span>
        <div style="display: flex; gap: 8px; flex-wrap: wrap">
          <a href="/udostepnij/{SL[p['n']]}.jpg" download class="btn" style="{BTN}; min-height: 44px; padding: 0 16px; background: var(--accent); color: var(--on-accent)" data-goatcounter-click="pobierz-{SL[p['n']]}">Pobierz grafikę</a>
          <button type="button" class="kp-copy" data-text="{E(p['one'])} Więcej: https://mikolajborawski.pl/program/" style="{BTN}; min-height: 44px; padding: 0 16px; border: 1px solid var(--line-strong); background: transparent; color: var(--ink)">Kopiuj opis</button>
        </div>
      </div>
    </div>''' for p in P)
w('udostepnij.html', f'''<section id="udostepnij" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 28px">
  {eyebrow('~/udostepnij')}
  {h1('Podaj dalej.')}
  {lead('Najwięcej głosów daje polecenie od kogoś, komu się ufa. Pobierz grafikę, skopiuj opis i wyślij rodzinie albo wrzuć na swój profil. Grafiki mają już wymagane oznaczenie komitetu.')}
  {share('/', 'Mikołaj Borawski')}
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px">{shares}
  </div>
</section>''')

# ---------- GALERIA ----------
w('galeria.html', sec('galeria', f'''  {eyebrow('~/galeria')}
  {h2('Z bieżni i nie tylko')}
  {grid([photo(f'{i}: bieganie / osiągnięcie') for i in range(1, 7)], 200)}'''))
w('akcja.html', sec('akcja', f'''  {eyebrow('~/w-terenie')}
  {h2('W terenie', 40)}
  {grid([photo('zbiórka podpisów pod referendum', '4/3'), photo('rozmowa z mieszkańcami', '4/3'), photo('spacer po Kiedrzynie', '4/3')], 240)}'''))

print('ok')
