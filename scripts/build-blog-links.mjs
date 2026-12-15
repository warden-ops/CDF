/**
 * Related articles, breadcrumbs, llms.txt catalog and sitemap lastmod
 * for the blog. Server-rendered HTML only. Run: npm run build:links
 *
 * An article is article-*.html or guide-*.html. Related links are chosen
 * by city cluster or topic. The list is 3 to 5 links. A balance pass adds
 * a link until every article has at least 3 inbound internal links from
 * other pages (blog index, region pages, service pages, and these blocks).
 */
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const ORIGIN = 'https://chiassondefrancesco.ca';
const RELATED_START = '<!-- RELATED:START -->';
const RELATED_END = '<!-- RELATED:END -->';
const LLMS_START = '<!-- BLOG-ARTICLES:START -->';
const LLMS_END = '<!-- BLOG-ARTICLES:END -->';

const SKIP_DIRS = new Set(['.git', 'node_modules', '.cursor', '.agents', 'public', 'emails']);

const CLUSTERS = [
  ['sherbrooke', 'les-nations', 'fleurimont', 'lennoxville', 'rock-forest', 'mont-bellevue', 'brompton'],
  ['magog', 'orford', 'austin', 'eastman', 'north-hatley', 'ayers-cliff', 'hatley', 'stanstead'],
  ['bromont', 'sutton', 'lac-brome'],
  ['coaticook', 'compton', 'waterville'],
  ['cookshire-eaton', 'windsor', 'richmond', 'lac-megantic', 'val-des-sources'],
];

const FORBIDDEN = /\b(meilleures?|meilleurs?|garantir|garantit|maximiser|experts?|gratuites?|gratuits?|incontournables?)\b/i;
const MONTHS = [
  'janvier', 'février', 'mars', 'avril', 'mai', 'juin',
  'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre',
];

export function isBlogArticle(name) {
  return (name.startsWith('article-') || name.startsWith('guide-')) && name.endsWith('.html');
}

export function cityOf(href) {
  const match = /^article-vendre-acheter-(.+)\.html$/.exec(href);
  return match ? match[1] : '';
}

export function topicsOf(href) {
  const topics = new Set();
  if (cityOf(href)) topics.add('ville');
  if (href.startsWith('article-documents-vente-') || href.includes('copropriete') || href.includes('declaration')) topics.add('documents');
  if (href.includes('condo') || href.includes('copropriete')) topics.add('condo');
  if (href.includes('plex') || href.includes('investir')) topics.add('plex');
  if (/taxe|taxes|frais-caches|droits-mutation|credit-impot/.test(href)) topics.add('fiscal');
  if (/offre|notaire|declaration|contre-offre/.test(href)) topics.add('transaction');
  if (/^guide-acheteur|premiere|schl|eviter|acheteur-fetes|frais-caches|condo-sherbrooke/.test(href)) topics.add('achat');
  if (/^guide-vendeur|courtier-ou|evaluation|delai|photos|home-staging|prix-affiche|previsions|vendre-hiver|declaration|vendre-condo|vendre-plex/.test(href)) topics.add('vente');
  if (/bord-de-lac|location-courte|inspection|terrain/.test(href)) topics.add('lieu');
  if (/magog-ou|bromont-ou|navette/.test(href)) topics.add('comparer');
  if (href.includes('zonage')) topics.add('commercial');
  if (topics.size === 0) topics.add('general');
  return topics;
}

function clusterOf(city) {
  return CLUSTERS.find((group) => group.includes(city)) || null;
}

export function topicScore(source, candidate) {
  if (source.href === candidate.href) return -1;
  let score = 0;
  if (source.city && candidate.city) {
    const same = clusterOf(source.city);
    if (same && same === clusterOf(candidate.city)) score += 8;
    else score += 2;
  }
  if (source.city && candidate.href.startsWith('guide-')) score += 4;
  if (candidate.city && source.href.startsWith('guide-')) score += 4;
  for (const topic of source.topics) {
    if (candidate.topics.has(topic)) score += 5;
  }
  return score;
}

function ringCities(city) {
  const cluster = clusterOf(city);
  if (!cluster) return [];
  const index = cluster.indexOf(city);
  const picks = [];
  for (let step = 1; step < cluster.length && picks.length < 3; step += 1) {
    picks.push(cluster[(index + step) % cluster.length]);
  }
  return picks;
}

function linkedCount(href, chosen, existingInbound) {
  const sources = new Set(existingInbound.get(href) || []);
  for (const [source, list] of chosen) {
    if (list.includes(href)) sources.add(source);
  }
  return sources.size;
}

export function chooseRelated(posts, existingInbound) {
  const byHref = new Map(posts.map((post) => [post.href, post]));
  const chosen = new Map();
  for (const post of posts) {
    let picks = [];
    if (post.city) {
      for (const slug of ringCities(post.city)) {
        const href = `article-vendre-acheter-${slug}.html`;
        if (byHref.has(href)) picks.push(href);
      }
      const extras = posts.indexOf(post) % 2 === 0
        ? ['guide-acheteur-estrie.html', 'guide-vendeur-estrie.html', 'article-vendre-acheter-sherbrooke.html']
        : ['guide-vendeur-estrie.html', 'guide-acheteur-estrie.html', 'article-courtier-ou-vente-libre.html'];
      for (const href of extras) {
        if (picks.length >= 4) break;
        if (href !== post.href && byHref.has(href) && !picks.includes(href)) picks.push(href);
      }
    } else {
      const ranked = posts
        .filter((other) => other.href !== post.href)
        .map((other) => ({ href: other.href, score: topicScore(post, other) }))
        .sort((a, b) => {
          if (b.score !== a.score) return b.score - a.score;
          const aAfter = a.href > post.href ? 0 : 1;
          const bAfter = b.href > post.href ? 0 : 1;
          if (aAfter !== bAfter) return aAfter - bAfter;
          return a.href < b.href ? -1 : 1;
        });
      picks = ranked.filter((item) => item.score > 0).slice(0, 4).map((item) => item.href);
      if (picks.length < 3) {
        for (const item of ranked) {
          if (picks.length >= 3) break;
          if (!picks.includes(item.href)) picks.push(item.href);
        }
      }
    }
    chosen.set(post.href, picks.slice(0, 5));
  }

  const count = (href) => linkedCount(href, chosen, existingInbound);

  for (let guard = 0; guard < posts.length * 8; guard += 1) {
    const needy = posts
      .filter((post) => count(post.href) < 3)
      .sort((a, b) => count(a.href) - count(b.href) || (a.href < b.href ? -1 : 1));
    if (needy.length === 0) break;
    const target = needy[0];
    let best = null;
    for (const source of posts) {
      if (source.href === target.href) continue;
      const list = chosen.get(source.href);
      if (list.includes(target.href) || list.length >= 5) continue;
      const score = topicScore(source, target);
      if (!best || score > best.score || (score === best.score && source.href < best.href)) {
        best = { href: source.href, score };
      }
    }
    if (!best) break;
    chosen.get(best.href).push(target.href);
  }
  return chosen;
}

function decode(text) {
  return text
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

function escText(text) {
  return text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function escAttr(text) {
  return escText(text).replace(/"/g, '&quot;');
}

function walkJson(node, visit) {
  if (!node || typeof node !== 'object') return;
  if (Array.isArray(node)) {
    node.forEach((item) => walkJson(item, visit));
    return;
  }
  visit(node);
  Object.values(node).forEach((value) => walkJson(value, visit));
}

export function articleMeta(html) {
  const scripts = html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g);
  for (const script of scripts) {
    let data;
    try {
      data = JSON.parse(script[1]);
    } catch {
      continue;
    }
    let found = null;
    walkJson(data, (node) => {
      if (found) return;
      const types = [].concat(node['@type'] || []);
      if (!types.includes('Article') || !node.dateModified) return;
      found = {
        datePublished: String(node.datePublished || ''),
        dateModified: String(node.dateModified).slice(0, 10),
      };
    });
    if (found) return found;
  }
  return null;
}

function field(html, pattern) {
  const match = html.match(pattern);
  if (!match) return '';
  return decode(match[1].replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim();
}

export function loadPost(href, html) {
  const h1 = field(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
  const title = field(html, /<title>([^<]*)<\/title>/i);
  const description = field(html, /<meta\s+name="description"\s+content="([^"]*)"/i)
    || field(html, /<meta\s+content="([^"]*)"\s+name="description"/i);
  const anchor = (h1 || title || href).replace(FORBIDDEN, '').replace(/\s+/g, ' ').trim();
  const summary = (description || h1 || title || anchor).replace(/\s+/g, ' ').trim();
  return {
    href,
    city: cityOf(href),
    topics: topicsOf(href),
    anchor,
    summary: summary.length > 220 ? `${summary.slice(0, 217).replace(/\s+\S*$/, '')}…` : summary,
    dateModified: (articleMeta(html) || {}).dateModified || '',
    html,
  };
}

function listHtmlFiles(root) {
  const files = [];
  const walk = (dir, prefix) => {
    for (const name of readdirSync(dir, { withFileTypes: true })) {
      if (SKIP_DIRS.has(name.name)) continue;
      const rel = prefix ? `${prefix}/${name.name}` : name.name;
      if (name.isDirectory()) walk(join(dir, name.name), rel);
      else if (name.name.endsWith('.html')) files.push(rel);
    }
  };
  walk(root, '');
  return files;
}

function normalizeHref(href, src) {
  const raw = href.trim();
  if (!raw || /^(mailto:|tel:|javascript:|sms:)/i.test(raw)) return '';
  let path = raw;
  if (/^https?:/i.test(path)) {
    if (!path.includes('chiassondefrancesco.ca')) return '';
    path = path.replace(/^https?:\/\/(www\.)?chiassondefrancesco\.ca/i, '');
  }
  path = path.split('#')[0].split('?')[0];
  if (!path || path.startsWith('//')) return '';
  if (!path.startsWith('/')) {
    const parent = src.includes('/') ? src.slice(0, src.lastIndexOf('/')) : '';
    path = parent ? `${parent}/${path}` : path;
  }
  const parts = [];
  for (const part of path.split('/')) {
    if (part === '..') parts.pop();
    else if (part && part !== '.') parts.push(part);
  }
  let cleaned = parts.join('/');
  if (cleaned.endsWith('/')) cleaned += 'index.html';
  if (!cleaned) cleaned = 'index.html';
  return cleaned;
}

function stripRelated(html) {
  return html.replace(/<!-- RELATED:START -->[\s\S]*?<!-- RELATED:END -->/g, '');
}

export function inboundSources(root, articles) {
  const wanted = new Set(articles);
  const inbound = new Map(articles.map((href) => [href, new Set()]));
  const hrefRe = /href=["']([^"'#]+)["']/gi;
  for (const file of listHtmlFiles(root)) {
    const html = stripRelated(readFileSync(join(root, file), 'utf8'));
    const seen = new Set();
    for (const match of html.matchAll(hrefRe)) {
      const target = normalizeHref(match[1], file);
      if (!wanted.has(target) || target === file || seen.has(target)) continue;
      seen.add(target);
      inbound.get(target).add(file);
    }
  }
  return inbound;
}

function relatedBlock(post, picks, byHref) {
  const items = picks.map((href) => {
    const target = byHref.get(href);
    const label = target ? target.anchor : href;
    if (FORBIDDEN.test(label) || /cliquez ici/i.test(label)) {
      throw new Error(`Forbidden anchor for ${href}: ${label}`);
    }
    return `    <li><a class="text-brand-navy font-medium hover:text-brand-red" href="${escAttr(href)}">${escText(label)}</a></li>`;
  });
  return `${RELATED_START}
<section aria-labelledby="a-lire-aussi">
  <h2 id="a-lire-aussi" class="font-heading text-2xl font-bold text-brand-navy mt-10 mb-4">À lire aussi</h2>
  <ul class="list-disc pl-5 space-y-2 text-gray-600 mb-6">
${items.join('\n')}
  </ul>
</section>
${RELATED_END}`;
}

function upsertRelated(html, block) {
  if (html.includes(RELATED_START)) {
    return html.replace(/<!-- RELATED:START -->[\s\S]*?<!-- RELATED:END -->/, block);
  }
  const main = html.lastIndexOf('</main>');
  if (main < 0) throw new Error('Article has no </main>');
  return `${html.slice(0, main)}\n${block}\n${html.slice(main)}`;
}

function breadcrumbScript(post) {
  const data = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Accueil', item: `${ORIGIN}/` },
      { '@type': 'ListItem', position: 2, name: 'Blogue', item: `${ORIGIN}/blog.html` },
      { '@type': 'ListItem', position: 3, name: post.anchor, item: `${ORIGIN}/${post.href}` },
    ],
  };
  return `<script type="application/ld+json">\n${JSON.stringify(data, null, 2)}\n</script>\n`;
}

function ensureBreadcrumb(html, post) {
  if (html.includes('BreadcrumbList')) return html;
  const head = html.lastIndexOf('</head>');
  if (head < 0) throw new Error(`No </head> in ${post.href}`);
  return `${html.slice(0, head)}${breadcrumbScript(post)}${html.slice(head)}`;
}

const BARE_PUBLISHER = `"publisher": {
        "@id": "https://chiassondefrancesco.ca/#organization"
      }`;
const NAMED_PUBLISHER = `"publisher": {
        "@type": "Organization",
        "@id": "https://chiassondefrancesco.ca/#organization",
        "name": "Équipe Chiasson De Francesco",
        "url": "https://chiassondefrancesco.ca/"
      }`;

function ensurePublisher(html) {
  if (!html.includes(BARE_PUBLISHER)) return html;
  return html.replace(BARE_PUBLISHER, NAMED_PUBLISHER);
}

function guardStable(before, after, href) {
  const grab = (html, re) => (html.match(re) || []).join('\n');
  if (grab(before, /<link rel="canonical"[^>]*>/g) !== grab(after, /<link rel="canonical"[^>]*>/g)) {
    throw new Error(`canonical changed on ${href}`);
  }
  if (grab(before, /<meta name="robots"[^>]*>/g) !== grab(after, /<meta name="robots"[^>]*>/g)) {
    throw new Error(`meta robots changed on ${href}`);
  }
  if (grab(before, /tel:[^"'\s]+/g) !== grab(after, /tel:[^"'\s]+/g)) {
    throw new Error(`phone link changed on ${href}`);
  }
}

export function weaveRegionLead(html, articleHref) {
  const match = html.match(/vendeurs et les acheteurs de ([A-ZÀ-Ö][^,<.]{1,40})/);
  if (!match) return html;
  const phrase = match[0];
  const index = html.indexOf(phrase);
  const before = html.slice(Math.max(0, index - 300), index);
  if (/<a\b[^>]*>[^<]*$/.test(before)) return html;
  const link = `<a href="/${articleHref}">${phrase}</a>`;
  return `${html.slice(0, index)}${link}${html.slice(index + phrase.length)}`;
}

function llmsSection(posts) {
  const lines = posts
    .slice()
    .sort((a, b) => (a.href < b.href ? -1 : 1))
    .map((post) => {
      const summary = post.summary.replace(FORBIDDEN, '').replace(/\s+/g, ' ').trim();
      return `- [${post.anchor.replace(/\]/g, '')}](${ORIGIN}/${post.href}): ${summary}`;
    });
  return `${LLMS_START}\n## Articles du blogue\n\nChaque article a un auteur nommé, une date et des liens vers des textes du même sujet.\n\n${lines.join('\n')}\n${LLMS_END}`;
}

function upsertLlms(text, section) {
  if (text.includes(LLMS_START)) {
    return text.replace(/<!-- BLOG-ARTICLES:START -->[\s\S]*?<!-- BLOG-ARTICLES:END -->/, section);
  }
  const optional = text.indexOf('\n## Optional\n');
  if (optional < 0) return `${text.trim()}\n\n${section}\n`;
  return `${text.slice(0, optional)}\n\n${section}${text.slice(optional)}`;
}

export function frenchDate(iso) {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (!match) return iso || '';
  const day = Number(match[3]);
  const month = MONTHS[Number(match[2]) - 1];
  if (!month) return iso;
  return `${day === 1 ? '1er' : String(day)} ${month} ${match[1]}`;
}

export function contentFingerprint(html) {
  return html
    .replace(/<!-- RELATED:START -->[\s\S]*?<!-- RELATED:END -->/g, '')
    .replace(/<script[\s\S]*?<\/script>/gi, '')
    .replace(/<style[\s\S]*?<\/style>/gi, '')
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/<meta[^>]*article:modified_time[^>]*>/gi, '')
    .replace(/Information à jour le [^.<]+/g, 'Information à jour le')
    .replace(/Mis à jour le [^.<]+/g, 'Mis à jour le')
    .replace(/\s+/g, ' ')
    .trim();
}

function gitShow(root, rev, file) {
  try {
    return execFileSync('git', ['show', `${rev}:${file}`], {
      cwd: root,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    });
  } catch {
    return '';
  }
}

export function lastContentDate(root, file) {
  const log = execFileSync('git', ['log', '--format=%H %cs', '--', file], {
    cwd: root,
    encoding: 'utf8',
  }).trim();
  if (!log) return '';
  const commits = log.split('\n').map((line) => {
    const space = line.indexOf(' ');
    return { rev: line.slice(0, space), day: line.slice(space + 1) };
  });
  for (let i = 0; i < commits.length; i += 1) {
    const current = contentFingerprint(gitShow(root, commits[i].rev, file));
    const previous = i + 1 < commits.length
      ? contentFingerprint(gitShow(root, commits[i + 1].rev, file))
      : '';
    if (current !== previous) return commits[i].day;
  }
  return commits[commits.length - 1].day;
}

export function applyModifiedDate(html, from, to) {
  if (!from || !to || from === to) return html;
  const fromFr = frenchDate(from);
  const toFr = frenchDate(to);
  let next = html.replace(
    /("dateModified"\s*:\s*")(\d{4}-\d{2}-\d{2})(")/g,
    (full, open, date, close) => (date === from ? `${open}${to}${close}` : full),
  );
  next = next.replace(
    /(property="article:modified_time"\s+content=")(\d{4}-\d{2}-\d{2})(")/g,
    (full, open, date, close) => (date === from ? `${open}${to}${close}` : full),
  );
  next = next.replaceAll(`Information à jour le ${fromFr}`, `Information à jour le ${toFr}`);
  next = next.replaceAll(`Mis à jour le ${fromFr}`, `Mis à jour le ${toFr}`);
  return next;
}

export function gitFileDate(root, repoPath) {
  if (!repoPath) return '';
  try {
    const out = execFileSync('git', ['log', '-1', '--format=%cs', '--', repoPath], {
      cwd: root,
      encoding: 'utf8',
    }).trim();
    return /^\d{4}-\d{2}-\d{2}$/.test(out) ? out : '';
  } catch {
    return '';
  }
}

function locToRepo(loc) {
  let path = loc.replace(ORIGIN, '').replace(/^\//, '');
  if (!path) return 'index.html';
  if (path.endsWith('/')) path += 'index.html';
  return path;
}

export function refreshSitemapDates(xml, root) {
  return xml.replace(/<loc>([^<]+)<\/loc>(\s*)<lastmod>[^<]+<\/lastmod>/g, (full, loc, space) => {
    const repoPath = locToRepo(loc);
    const name = repoPath.split('/').pop();
    let date = '';
    if (isBlogArticle(name)) {
      try {
        const html = readFileSync(join(root, repoPath), 'utf8');
        date = (articleMeta(html) || {}).dateModified || '';
      } catch {
        date = '';
      }
    }
    if (!date) date = gitFileDate(root, repoPath);
    if (!date) return full;
    return `<loc>${loc}</loc>${space}<lastmod>${date}</lastmod>`;
  });
}

export function updateSitemapLastmod(xml, posts) {
  let next = xml;
  for (const post of posts) {
    if (!post.dateModified) throw new Error(`No dateModified for ${post.href}`);
    const loc = `${ORIGIN}/${post.href}`;
    const pattern = new RegExp(`(<loc>${loc.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}</loc>\\s*<lastmod>)([^<]+)(</lastmod>)`);
    if (!pattern.test(next)) throw new Error(`Sitemap missing ${loc}`);
    next = next.replace(pattern, `$1${post.dateModified}$3`);
  }
  return next;
}

export function planLinks(root = ROOT) {
  const names = readdirSync(root).filter(isBlogArticle).sort();
  const posts = names.map((name) => loadPost(name, readFileSync(join(root, name), 'utf8')));
  const existing = inboundSources(root, names);
  const related = chooseRelated(posts, existing);
  return { posts, existing, related };
}

function assertPlan(plan) {
  for (const post of plan.posts) {
    const picks = plan.related.get(post.href) || [];
    if (picks.length < 3 || picks.length > 5) {
      throw new Error(`${post.href} has ${picks.length} related links`);
    }
    if (new Set(picks).size !== picks.length || picks.includes(post.href)) {
      throw new Error(`Bad related list for ${post.href}`);
    }
  }
  const short = plan.posts
    .map((post) => [post.href, linkedCount(post.href, plan.related, plan.existing)])
    .filter(([, count]) => count < 3);
  if (short.length) {
    throw new Error(`Under 3 inbound: ${short.map(([href, count]) => `${href} (${count})`).join(', ')}`);
  }
}

export function rebuildLinks(root = ROOT) {
  const plan = planLinks(root);
  assertPlan(plan);
  const byHref = new Map(plan.posts.map((post) => [post.href, post]));
  const dateChanges = [];
  for (const post of plan.posts) {
    const contentDate = lastContentDate(root, post.href);
    if (contentDate && post.dateModified && contentDate > post.dateModified) {
      dateChanges.push({ href: post.href, from: post.dateModified, to: contentDate });
      post.dateModified = contentDate;
    }
  }
  let articlesChanged = 0;
  for (const post of plan.posts) {
    const path = join(root, post.href);
    const before = readFileSync(path, 'utf8');
    const change = dateChanges.find((item) => item.href === post.href);
    let after = change ? applyModifiedDate(before, change.from, change.to) : before;
    after = ensurePublisher(after);
    after = ensureBreadcrumb(after, post);
    after = upsertRelated(after, relatedBlock(post, plan.related.get(post.href), byHref));
    guardStable(before, after, post.href);
    if (after !== before) {
      writeFileSync(path, after);
      articlesChanged += 1;
    }
  }

  let regionsChanged = 0;
  for (const post of plan.posts) {
    if (!post.city) continue;
    const regionPath = join(root, 'regions', `${post.city}.html`);
    try {
      const before = readFileSync(regionPath, 'utf8');
      const after = weaveRegionLead(before, post.href);
      guardStable(before, after, regionPath);
      if (after !== before) {
        writeFileSync(regionPath, after);
        regionsChanged += 1;
      }
    } catch (err) {
      if (err.code !== 'ENOENT') throw err;
    }
  }

  const llmsPath = join(root, 'llms.txt');
  const llmsBefore = readFileSync(llmsPath, 'utf8');
  const llmsAfter = upsertLlms(llmsBefore, llmsSection(plan.posts));
  if (FORBIDDEN.test(llmsAfter.slice(llmsAfter.indexOf(LLMS_START), llmsAfter.indexOf(LLMS_END)))) {
    throw new Error('llms.txt article section uses a forbidden word');
  }
  if (llmsAfter !== llmsBefore) writeFileSync(llmsPath, llmsAfter);

  const sitemapPath = join(root, 'sitemap.xml');
  const sitemapBefore = readFileSync(sitemapPath, 'utf8');
  const sitemapAfter = refreshSitemapDates(sitemapBefore, root);
  if (sitemapAfter !== sitemapBefore) writeFileSync(sitemapPath, sitemapAfter);

  return {
    articles: plan.posts.length,
    articlesChanged,
    regionsChanged,
    llmsChanged: llmsAfter !== llmsBefore,
    sitemapChanged: sitemapAfter !== sitemapBefore,
    dateChanges,
  };
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const result = rebuildLinks();
  console.log(`blog links: ${result.articles} articles, ${result.articlesChanged} pages updated, ${result.regionsChanged} region leads linked`);
  if (result.dateChanges.length) {
    console.log('dateModified updates:');
    for (const change of result.dateChanges) {
      console.log(`  ${change.href} ${change.from} -> ${change.to}`);
    }
  }
}
