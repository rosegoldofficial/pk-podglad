// Wersja kampanijna: każda podstrona składa się z nagłówka, wybranych sekcji home.html i stopki.
import markup from '../sections/home.html?raw';
import { withBase } from './base';
import { poradyBody, modals } from './blocks';
import { searchIndex } from './posts';

const NAV: [string, string][] = [
  ['/', 'Start'], ['/program/', 'Program'], ['/aktualnosci/', 'Aktualności'], ['/wybory/', 'Wybory'],
  ['/o-mnie/', 'Poza polityką'], ['/porady/', 'Porady'], ['/kontakt/', 'Kontakt'],
];
export const KOMITET = 'Materiał wyborczy KWW „Czas na referendum - Marcin Nocoń 2027”';

const gated = markup.replace(/<!--NC-->[\s\S]*?<!--\/NC-->/g, '').replace(/<!--\/?C-->/g, '');

function navHtml(active: string) {
  const pill = (h: string, t: string) => `<a href="${h}" class="pill nav-link${h === active ? ' is-active' : ''}"${h === active ? ' aria-current="page"' : ''} style="display: inline-flex; align-items: center; min-height: 36px; padding: 0 14px; border-radius: 999px; text-decoration: none; font-size: 14px; color: ${h === active ? 'var(--ink)' : 'var(--ink-muted)'}${h === active ? '; background: var(--surface-raised)' : ''}">${t}</a>`;
  return NAV.map(([h, t]) => pill(h, t)).join('\n      ');
}
function mobileHtml() {
  return NAV.map(([h, t]) => `<a href="${h}" class="row" style="display: flex; justify-content: space-between; min-height: 48px; align-items: center; padding: 0 8px; text-decoration: none; font-size: 20px">${t} <span class="arr">→</span></a>`).join('\n        ');
}

const header = (active: string) => {
  let h = gated.slice(0, gated.indexOf('</header>') + '</header>'.length);
  h = h.replace(/(<nav class="hdr-nav"[^>]*>(?:<span class="nav-ind"[^>]*><\/span>)?)[\s\S]*?(<\/nav>)/, `$1\n      ${navHtml(active)}\n    $2`);
  h = h.replace(/(<div class="mmenu"[^>]*>)[\s\S]*?(<div style="display: flex; gap: 8px; padding-top: 12px)/, `$1\n        ${mobileHtml()}\n        $2`);
  h = h.replace(/href="#kontakt" class="btn"([^>]*)>Kontakt</, 'href="/kontakt/#pomoc" class="btn"$1>Chcę pomóc<');
  return h;
};

const footer = () => {
  const i = gated.indexOf('<footer id="kontakt"');
  let f = gated.slice(i);
  f = f.replace(/href="#o-mnie"/g, 'href="/"').replace(/href="#program"/g, 'href="/program/"').replace(/href="#quiz"/g, 'href="/porady/#quiz"')
       .replace(/href="#poza-polityka"/g, 'href="/o-mnie/"').replace(/href="#porady"/g, 'href="/porady/"').replace(/href="#zapytaj"/g, 'href="/kontakt/"');
  f = f.replace('© 2026 Mikołaj Borawski. Wszelkie prawa zastrzeżone.', `${KOMITET}. © 2026 Mikołaj Borawski.`);
  return f.replace('<!--MODALS-->', modals(true));
};

export function section(id: string) {
  const re = new RegExp(`<section id="${id}"[\\s\\S]*?</section>`);
  const m = gated.match(re);
  if (!m) throw new Error('brak sekcji ' + id);
  return m[0];
}

const fixLinks = (s: string) => s
  .replace(/href="#program"(?! data-modal)/g, 'href="/program/"').replace(/href="#zapytaj"/g, 'href="/kontakt/"')
  .replace(/href="#porady"/g, 'href="/porady/"').replace(/href="#poza-polityka"/g, 'href="/o-mnie/"');

export function page(active: string, parts: string[]) {
  let body = parts.join('\n\n');
  body = body.includes('<!--PORADY-->') ? body.replace('<!--PORADY-->', poradyBody()) : body + `\n<script type="application/json" id="porady-data">${searchIndex()}</script>`;
  return withBase(fixLinks(header(active) + '\n\n' + body + '\n\n' + footer()));
}
