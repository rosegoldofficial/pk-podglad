// Wersja kampanijna: każda podstrona składa się z nagłówka, wybranych sekcji home.html i stopki.
import markup from '../sections/home.html?raw';
import { withBase } from './base';
import { poradyBody, modals } from './blocks';
import { posts } from './posts';
const LIVE = new Set(posts.map((p: any) => p.slug));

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
  h = h.replace(/href="#kontakt" class="btn"([^>]*)>Kontakt</, 'href="/kontakt/#pomoc" class="btn" data-goatcounter-click="hdr-pomoc"$1>Chcę pomóc<');
  // EN ukryte na czas kampanii
  h = h.replace(/<div class="hdr-hide"[^>]*>\s*<span[^>]*>PL<\/span>\s*<a href="\/en\/"[^>]*>EN<\/a>\s*<\/div>/, '');
  h = h.replace(/<a href="\/en\/"[^>]*>EN<\/a>/g, '');
  return h;
};

const footer = () => {
  const i = gated.indexOf('<footer id="kontakt"');
  let f = gated.slice(i);
  f = f.replace(/href="#o-mnie"/g, 'href="/"').replace(/href="#program"/g, 'href="/program/"').replace(/href="#quiz"/g, 'href="/porady/#quiz"')
       .replace(/href="#poza-polityka"/g, 'href="/o-mnie/"').replace(/href="#porady"/g, 'href="/porady/"').replace(/href="#zapytaj"/g, 'href="/kontakt/"');
  f = f.replace('© 2026 Mikołaj Borawski. Wszelkie prawa zastrzeżone.', `${KOMITET}. © 2026 Mikołaj Borawski.`);
  f = f.replace(/(<a href="\/program\/" class="lnk"[^>]*>Program<\/a>)/, '$1\n        <a href="/aktualnosci/" class="lnk" style="text-decoration: none; color: var(--ink-soft)">Aktualności</a>\n        <a href="/wybory/" class="lnk" style="text-decoration: none; color: var(--ink-soft)">Wybory 24 stycznia</a>\n        <a href="/udostepnij/" class="lnk" style="text-decoration: none; color: var(--ink-soft)">Udostępnij</a>');
  f = f.replace(/(<a href="\/kontakt\/" class="lnk"[^>]*>Zapytaj mnie<\/a>)/, '$1\n        <a href="/kontakt/#pomoc" class="lnk" style="text-decoration: none; color: var(--ink-soft)">Chcę pomóc</a>');
  return f.replace('<!--MODALS-->', modals(false));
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
  body = body.replace('<!--PORADY-->', poradyBody());
  // każda podstrona ma dokładnie jeden h1
  if (!body.includes('<h1')) body = body.replace(/<h2([^>]*)>([\s\S]*?)<\/h2>/, '<h1$1>$2</h1>');
  // linki do porad, które jeszcze nie są opublikowane, znikają same
  body = body.replace(/\s*<a href="\/porady\/([a-z0-9-]+)\/" class="card"[\s\S]*?<\/a>/g, (m, slug) => (LIVE.has(slug) ? m : ''));
  if (!body.includes('id="tresc"')) body = '<span id="tresc" tabindex="-1"></span>\n' + body;
  return withBase(fixLinks(header(active) + '\n\n' + body + '\n\n' + footer()) + STICKY) + SCRIPT;
}

const STICKY = `<nav class="kp-sticky" aria-label="Szybkie akcje"><a href="/wybory/" data-goatcounter-click="sticky-glosuj">Jak głosować</a><a href="/kontakt/#pomoc" class="kp-sticky__main" data-goatcounter-click="sticky-pomoc">Chcę pomóc</a></nav>`;

const SCRIPT = `<script>(function(){if(window.__kp)return;window.__kp=1;
var KEY='4c83b60c-cab0-44a3-9356-4e12f9210e64';
function send(d){return fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(Object.assign({access_key:KEY,from_name:'mikolajborawski.pl'},d))}).then(function(r){return r.json()}).catch(function(){return{success:false}})}
document.addEventListener('submit',function(e){var f=e.target.closest&&e.target.closest('.kp-form');if(!f)return;e.preventDefault();
 var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(i){return i.type==='checkbox'?!i.checked:!i.value.trim()||(i.minLength>0&&i.value.trim().length<i.minLength)});
 f.querySelectorAll('[required]').forEach(function(i){i.style.borderColor=bad.indexOf(i)>-1?'#ff5b5b':''});if(bad.length){bad[0].focus();return}
 var d={subject:'Strona: '+f.dataset.kind};f.querySelectorAll('input,textarea,select').forEach(function(i){if(i.type==='checkbox'){if(i.name==='opcje'&&i.checked)d.opcje=(d.opcje?d.opcje+', ':'')+i.value;if(i.name==='zgoda')d.zgoda=i.checked?'tak':'nie'}else if(i.name)d[i.name]=i.value});
 var b=f.querySelector('[type=submit]');if(b){b.disabled=true;b.style.opacity=.6}
 send(d).then(function(j){var ok=f.querySelector('.kp-ok');if(j.success){if(ok)ok.hidden=false;f.querySelectorAll('input').forEach(function(i){i.type==='checkbox'?i.checked=false:i.value=''})}else{alert('Nie udało się wysłać. Napisz proszę na kontakt@mikolajborawski.pl')}if(b){b.disabled=false;b.style.opacity=1}})});
document.addEventListener('click',function(e){var v=e.target.closest&&e.target.closest('.kp-vote');
 if(v){var box=v.closest('section');try{if(localStorage.getItem('kpVote'))return}catch(x){}
  box.querySelectorAll('.kp-vote').forEach(function(x){x.disabled=true;x.style.opacity=x===v?1:.45});v.style.borderColor='var(--accent)';
  var ok=box.querySelector('.kp-vote-ok');if(ok)ok.hidden=false;try{localStorage.setItem('kpVote',v.dataset.vote)}catch(x){}
  send({subject:'Ankieta: '+v.dataset.vote,message:v.dataset.vote});if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'ankieta-'+v.dataset.vote,event:true});return}
 var c=e.target.closest&&e.target.closest('.kp-copy');if(c){var t=c.dataset.url||c.dataset.text;var l=c.textContent;
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){c.textContent='Skopiowano ✓';setTimeout(function(){c.textContent=l},1800)}).catch(function(){prompt('Skopiuj:',t)})}});
function mark(){try{var v=localStorage.getItem('kpVote');if(!v)return;document.querySelectorAll('.kp-vote').forEach(function(x){x.disabled=true;x.style.opacity=x.dataset.vote===v?1:.45;if(x.dataset.vote===v)x.style.borderColor='var(--accent)'});document.querySelectorAll('.kp-vote-ok').forEach(function(o){o.hidden=false})}catch(x){}}
mark();document.addEventListener('astro:page-load',mark);})();</script>`;
