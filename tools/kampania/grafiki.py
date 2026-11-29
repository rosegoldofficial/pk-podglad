"""Grafiki kampanii: og:image 1200x630 dla podstron i artykułów oraz grafiki 4:5 do udostępniania.
python3 tools/kampania/grafiki.py   (z katalogu repo)"""
import os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from PIL import Image, ImageDraw
import graphics as G

KOM = 'Materiał wyborczy KWW „Czas na referendum - Marcin Nocoń 2027”'
P = json.load(open(os.path.join(ROOT, 'tools/kampania/postulaty.json'), encoding='utf-8'))
SL = {'1': 'jawny-ratusz', '2': 'nocny-powrot', '3': 'glos-mlodych', '4': 'bezpieczny-kiedrzyn'}
OG = os.path.join(ROOT, 'public/og/k'); SH = os.path.join(ROOT, 'public/udostepnij')
os.makedirs(OG, exist_ok=True); os.makedirs(SH, exist_ok=True)
POR = Image.open(os.path.join(ROOT, 'tools/portret-2x.png')).convert('RGBA')

def base(W, H, gx, gy):
    im = Image.new('RGBA', (W, H), G.BG + (255,))
    G.glow(im, (gx, gy), int(W * 0.38), G.ACC, 110)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 48): d.line((x, 0, x, H), fill=(18, 19, 22))
    for y in range(0, H, 48): d.line((0, y, W, y), fill=(18, 19, 22))
    return im

def portrait(im, h, x):
    p = POR.crop((0, 0, POR.width, int(POR.height * 0.62)))
    p = p.resize((int(p.width * h / p.height), h), Image.LANCZOS)
    im.alpha_composite(p, (x - p.width // 2, im.height - h))

def og(name, kicker, title, sub, por=False):
    W, H = 1200, 630
    im = base(W, H, 980, 220)
    if por: portrait(im, 600, 960)
    d = ImageDraw.Draw(im)
    M = 72; tw = 640 if por else W - 2 * M
    d.text((M, 70), kicker, font=G.font(26, 'Medium', True), fill=G.ACC)
    f, lines, size = G.fit_title(d, title, tw, 3, 76, 46)
    y = 120
    for ln in lines: d.text((M, y), ln, font=f, fill=G.INK); y += int(size * 1.08)
    fs = G.font(26)
    for ln in G.wrap(d, sub, fs, tw)[:3]:
        y += 6; d.text((M, y + 10), ln, font=fs, fill=G.MUTED); y += 34
    G.logo(d, (M, H - 108), 34)
    d.text((M, H - 52), KOM, font=G.font(17), fill=G.FAINT)
    im.convert('RGB').save(os.path.join(OG, name + '.jpg'), quality=84, optimize=True, progressive=True)

def share(p):
    W, H = 1080, 1350
    im = base(W, H, 900, 260)
    d = ImageDraw.Draw(im); M = 84
    d.text((M, 96), f'~/postulat 0{p["n"]}', font=G.font(30, 'Medium', True), fill=G.ACC)
    f, lines, size = G.fit_title(d, p['name'], W - 2 * M, 2, 118, 80)
    y = 170
    for ln in lines: d.text((M, y), ln, font=f, fill=G.INK); y += int(size * 1.05)
    fs = G.font(40)
    y += 30
    for ln in G.wrap(d, p['one'], fs, W - 2 * M)[:6]: d.text((M, y), ln, font=fs, fill=G.MUTED); y += 54
    q = next((x['title'] for x in p['parts'] if x['label'].startswith('4/4')), '')
    if q and '[' not in q:
        fq = G.font(52, 'SemiBold'); y += 40
        for ln in G.wrap(d, q, fq, W - 2 * M)[:4]: d.text((M, y), ln, font=fq, fill=G.ACC); y += 64
    by = H - 400
    d.rounded_rectangle((M, by, W - M, by + 150), radius=28, fill=(26, 15, 10), outline=G.ACC, width=2)
    d.text((M + 36, by + 28), 'Mikołaj Borawski', font=G.font(44, 'Bold'), fill=G.INK)
    d.text((M + 36, by + 88), 'okręg nr 1 · miejsce 4 · 24 stycznia', font=G.font(28, 'Bold', True), fill=G.ACC)
    G.logo(d, (M, H - 200), 42)
    d.text((M, H - 140), 'mikolajborawski.pl/program', font=G.font(28, 'Medium', True), fill=G.MUTED)
    d.text((M, H - 80), KOM, font=G.font(22), fill=G.FAINT)
    im.convert('RGB').save(os.path.join(SH, SL[p['n']] + '.jpg'), quality=88, optimize=True, progressive=True)

PAGES = [
 ('start', '~/kandydat · okręg nr 1 · miejsce 4', 'Głos młodych w radzie miasta.', 'Mikołaj Borawski, 21 lat, Kiedrzyn. Wybory do Rady Miasta Częstochowy 24 stycznia 2027.', True),
 ('program', '~/program', 'Cztery postulaty, które da się sprawdzić.', 'Jawny ratusz, Nocny powrót, Głos młodych, Bezpieczny Kiedrzyn.', True),
 ('aktualnosci', '~/aktualnosci', 'Aktualności z kampanii', 'Pełne wersje wpisów z Facebooka i Instagrama.', True),
 ('wybory', '~/wybory · 24 stycznia 2027', 'Jak na mnie zagłosować?', 'Okręg nr 1: Kiedrzyn, Tysiąclecie, Parkitka, Śródmieście i okolice. Miejsce 4.', True),
 ('o-mnie', '~/o-mnie', 'Poza polityką', 'Bieganie, cyberbezpieczeństwo i projekty, które buduję od lat.', True),
 ('porady', '~/porady-cyfrowe', 'Bezpiecznie w sieci', 'Krótkie porady, jak nie dać się oszukać przez telefon, SMS i internet.', False),
 ('kontakt', '~/kontakt', 'Napisz albo pomóż', 'Pytanie, sprawa z osiedla albo chęć pomocy w kampanii. Odpowiadam osobiście.', True),
 ('udostepnij', '~/udostepnij', 'Podaj dalej', 'Grafiki i opisy programu do wysłania rodzinie i znajomym.', True),
]
for a in PAGES: og(*a)
for p in P:
    share(p)
    if p['art']: og(SL[p['n']], f'~/postulat 0{p["n"]} · {p["name"]}', p['art_title'], p['one'])
print('ok')
