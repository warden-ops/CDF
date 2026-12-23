/**
 * Rebuild the featured slot and the article grid on blog.html.
 *
 * blog.html is handwritten. This script is the build step that keeps the
 * featured article and the card order current: it reads datePublished (and
 * dateModified) from each post's Article JSON-LD and rewrites only the two
 * marked regions. Card copy, images and excerpts already on the page are
 * kept. A new article-*.html file is added from its title, description and
 * image, then featured when it is the newest, without a hand edit of the slot.
 *
 * Sort, newest first:
 *   1. datePublished descending
 *   2. dateModified descending
 *   3. filename ascending
 *
 * The featured slot is the first article-*.html in that order. guide-*.html
 * pages stay in the list (they are lead magnets, not the rotating feature).
 * City guides (article-vendre-acheter-*) and sale-document checklists
 * (article-documents-vente-*) keep their own sections and are not repeated
 * in the grid.
 *
 * Run: npm run build:blog
 */
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');

const FEATURED_START = '<!-- BLOG-FEATURED:START -->';
const FEATURED_END = '<!-- BLOG-FEATURED:END -->';
const LIST_START = '<!-- BLOG-LIST:START -->';
const LIST_END = '<!-- BLOG-LIST:END -->';

const MONTHS = [
  'janvier', 'février', 'mars', 'avril', 'mai', 'juin',
  'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre',
];

const ROLL_EXCLUDE_PREFIXES = ['article-vendre-acheter-', 'article-documents-vente-'];

export function isRollPost(href) {
  if (href.startsWith('guide-') && href.endsWith('.html')) return true;
  if (!href.startsWith('article-') || !href.endsWith('.html')) return false;
  return !ROLL_EXCLUDE_PREFIXES.some((prefix) => href.startsWith(prefix));
}

export function isFeaturedCandidate(href) {
  return href.startsWith('article-') && isRollPost(href);
}

export function formatPublished(iso) {
  const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso || '');
  if (!match) return iso || '';
  const month = MONTHS[Number(match[2]) - 1];
  if (!month) return iso;
  const day = Number(match[3]);
  return `${day === 1 ? '1er' : String(day)} ${month} ${match[1]}`;
}

export function comparePosts(a, b) {
  if (a.datePublished !== b.datePublished) {
    return a.datePublished < b.datePublished ? 1 : -1;
  }
  const modifiedA = a.dateModified || '';
  const modifiedB = b.dateModified || '';
  if (modifiedA !== modifiedB) return modifiedA < modifiedB ? 1 : -1;
  if (a.href !== b.href) return a.href < b.href ? -1 : 1;
  return 0;
}

export function arrange(posts) {
  const sorted = posts.slice().sort(comparePosts);
  const featured = sorted.find((post) => isFeaturedCandidate(post.href));
  if (!featured) throw new Error('No article-*.html post to feature');
  return {
    featured,
    list: sorted.filter((post) => post.href !== featured.href),
  };
}

function decode(text) {
  return text
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&apos;/g, "'");
}

function escText(text) {
  return String(text)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function escAttr(text) {
  return escText(text).replace(/"/g, '&quot;');
}

function findArticles(html) {
  const blocks = [];
  const re = /<article\b[^>]*>/g;
  let match;
  while ((match = re.exec(html))) {
    const start = match.index;
    const close = html.indexOf('</article>', start);
    if (close < 0) throw new Error('Unclosed <article> in blog.html');
    const end = close + '</article>'.length;
    blocks.push({ start, end, html: html.slice(start, end) });
  }
  return blocks;
}

function blogArticles(html) {
  const cut = html.indexOf('Ne manquez rien');
  return findArticles(html).filter((block) => cut < 0 || block.start < cut);
}

function parseCard(html) {
  const titleMatch = html.match(/<h[23][^>]*>\s*<a href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/);
  const imgTag = html.match(/<img\b[^>]*>/);
  const src = imgTag && imgTag[0].match(/\bsrc="([^"]*)"/);
  const alt = imgTag && imgTag[0].match(/\balt="([^"]*)"/);
  const excerpt = html.match(/<p class="[^"]*(?:text-gray-600|text-gray-500)[^"]*"[^>]*>([\s\S]*?)<\/p>/);
  const cardDate = html.match(/<span class="block text-xs text-gray-400[^"]*"[^>]*>\s*([^<]+?)\s*<\/span>/);
  const featuredDate = html.match(/<svg[\s\S]*?<\/svg>\s*([^<]+)/);
  const author = html.match(/<span>\s*Par\s+([^<]+?)\s*<\/span>/);
  const category = html.match(/<div class="absolute bottom-3 left-3[^"]*"[^>]*>\s*([^<]+?)\s*<\/div>/);
  return {
    href: titleMatch ? decode(titleMatch[1]).trim() : '',
    title: titleMatch ? decode(titleMatch[2]).replace(/\s+/g, ' ').trim() : '',
    image: src ? decode(src[1]) : '',
    alt: alt ? decode(alt[1]) : '',
    excerpt: excerpt ? decode(excerpt[1]).replace(/\s+/g, ' ').trim() : '',
    dateLabel: cardDate
      ? decode(cardDate[1]).trim()
      : (featuredDate ? decode(featuredDate[1]).trim() : ''),
    author: author ? decode(author[1]).trim() : '',
    category: category ? decode(category[1]).trim() : '',
  };
}

function walk(node, visit) {
  if (!node || typeof node !== 'object') return;
  if (Array.isArray(node)) {
    node.forEach((item) => walk(item, visit));
    return;
  }
  visit(node);
  Object.values(node).forEach((value) => walk(value, visit));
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
    walk(data, (node) => {
      if (found) return;
      const types = [].concat(node['@type'] || []);
      if (!types.includes('Article') || !node.datePublished) return;
      const authorNode = Array.isArray(node.author) ? node.author[0] : node.author;
      const author = authorNode && typeof authorNode === 'object'
        ? authorNode.name || ''
        : (typeof authorNode === 'string' ? authorNode : '');
      found = {
        datePublished: String(node.datePublished),
        dateModified: String(node.dateModified || node.datePublished),
        author,
        headline: node.headline || '',
        description: node.description || '',
      };
    });
    if (found) return found;
  }
  return null;
}

function visibleAuthor(html) {
  const main = html.includes('<main') ? html.slice(html.indexOf('<main')) : html;
  const match = main.match(/Par\s+(?:<strong>\s*)?<a\b[^>]*>\s*([^<]+?)\s*<\/a>/i);
  return match ? decode(match[1]).replace(/\s+/g, ' ').trim() : '';
}

function pageCategory(html) {
  const main = html.split('<main')[1] || html;
  const match = main.match(/<div class="inline-block[^"]*uppercase[^"]*"[^>]*>\s*([^<]+?)\s*<\/div>/i);
  return match ? decode(match[1]).replace(/\s+/g, ' ').trim() : '';
}

function metaContent(html, attr, value) {
  const re = new RegExp(`<meta\\s+[^>]*${attr}="${value}"[^>]*>`, 'i');
  const tag = html.match(re);
  if (!tag) return '';
  const content = tag[0].match(/\bcontent="([^"]*)"/i);
  return content ? decode(content[1]).trim() : '';
}

function pageImage(html) {
  const main = html.split('<main')[1] || '';
  const imgs = main.match(/<img\b[^>]*>/g) || [];
  for (const tag of imgs) {
    const src = tag.match(/\bsrc="([^"]*)"/);
    if (!src) continue;
    const url = decode(src[1]);
    if (/logo|favicon/i.test(url)) continue;
    const alt = tag.match(/\balt="([^"]*)"/);
    return { src: url, alt: alt ? decode(alt[1]) : '' };
  }
  const og = metaContent(html, 'property', 'og:image');
  if (!og) return { src: '', alt: '' };
  return { src: og.replace('https://chiassondefrancesco.ca', ''), alt: '' };
}

function loadPost(root, href, card) {
  const path = join(root, href);
  const html = existsSync(path) ? readFileSync(path, 'utf8') : '';
  const meta = html ? articleMeta(html) : null;
  if (!meta && !card) return null;
  const image = html ? pageImage(html) : { src: '', alt: '' };
  const pageTitle = html ? decode((html.match(/<title>([^<]*)<\/title>/) || [])[1] || '').trim() : '';
  return {
    href,
    datePublished: (meta && meta.datePublished) || '0000-00-00',
    dateModified: (meta && meta.dateModified) || '',
    author: (html && visibleAuthor(html)) || (meta && meta.author) || (card && card.author) || '',
    title: (card && card.title) || pageTitle || (meta && meta.headline) || href,
    excerpt: (card && card.excerpt) || (meta && meta.description) || metaContent(html, 'name', 'description'),
    image: (card && card.image) || image.src,
    alt: (card && card.alt) || image.alt || pageTitle,
    dateLabel: (card && card.dateLabel) || formatPublished(meta && meta.datePublished),
    category: (card && card.category) || (html && pageCategory(html)) || 'Blogue',
    listHtml: (card && card.listHtml) || '',
  };
}

export function planBlog({ root = ROOT, html } = {}) {
  const blogPath = join(root, 'blog.html');
  const blog = html ?? readFileSync(blogPath, 'utf8');
  const cards = new Map();
  for (const block of blogArticles(blog)) {
    const fields = parseCard(block.html);
    if (!fields.href) continue;
    const isFeatured = block.html.includes('À la une');
    const prev = cards.get(fields.href) || {};
    if (isFeatured) {
      cards.set(fields.href, { ...prev, ...fields, listHtml: prev.listHtml || '' });
    } else {
      cards.set(fields.href, {
        ...fields,
        author: prev.author || fields.author,
        listHtml: block.html,
      });
    }
  }

  const hrefs = new Set(cards.keys());
  for (const name of readdirSync(root)) {
    if (isRollPost(name)) hrefs.add(name);
  }

  const posts = [];
  for (const href of hrefs) {
    if (!isRollPost(href)) continue;
    const post = loadPost(root, href, cards.get(href));
    if (!post || post.datePublished === '0000-00-00') {
      throw new Error(`${href} is on the blog roll but has no Article datePublished`);
    }
    posts.push(post);
  }
  return arrange(posts);
}

function featuredImage(src) {
  // The card grid asks Unsplash for 600px. The featured frame is full width, same photo.
  return src.replace(/([?&])w=\d+\b/, '$1w=1200');
}

function renderFeatured(post) {
  return `        <article class="bg-white rounded-2xl shadow-md overflow-hidden mb-12 group hover:shadow-xl transition-shadow duration-300">
            <a href="${escAttr(post.href)}" class="block relative h-96 overflow-hidden">
                <img src="${escAttr(featuredImage(post.image))}" alt="${escAttr(post.alt)}" class="w-full h-full object-cover transform group-hover:scale-105 transition-transform duration-700">
                <div class="absolute top-6 left-6 bg-brand-red text-white px-4 py-1.5 rounded-full text-sm font-bold uppercase tracking-wider shadow-md">
                    À la une
                </div>
            </a>
            <div class="p-8 md:p-10">
                <div class="flex items-center gap-4 text-sm text-gray-500 mb-3">
                    <span class="flex items-center gap-1">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>
                        ${escText(post.dateLabel)}
                    </span>
                    <span>•</span>
                    <span>Par ${escText(post.author)}</span>
                </div>
                <h2 class="font-heading text-3xl md:text-4xl font-bold text-brand-navy mb-4 group-hover:text-brand-red transition-colors">
                    <a href="${escAttr(post.href)}">${escText(post.title)}</a>
                </h2>
                <p class="text-gray-600 mb-6 leading-relaxed text-lg">
                    ${escText(post.excerpt)}
                </p>
                <a href="${escAttr(post.href)}" class="inline-flex items-center font-bold text-brand-red hover:text-brand-navy transition-colors text-lg">
                    Lire la suite
                    <svg class="w-5 h-5 ml-2 transform group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"></path></svg>
                </a>
            </div>
        </article>`;
}

function renderCard(post) {
  return `            <article class="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-lg transition-all duration-300 group flex flex-col">
                <div class="relative h-56 overflow-hidden">
                    <img src="${escAttr(post.image)}" alt="${escAttr(post.alt)}" class="w-full h-full object-cover transform group-hover:scale-105 transition-transform duration-500">
                    <div class="absolute bottom-3 left-3 bg-white/90 backdrop-blur text-brand-navy px-3 py-1 rounded-md text-xs font-bold uppercase">
                        ${escText(post.category)}
                    </div>
                </div>
                <div class="p-6 flex flex-col flex-grow cdf-blog-card-body">
                    <span class="cdf-blog-meta block text-xs text-gray-400 mb-2">${escText(post.dateLabel)}</span>
                    <h3 class="font-heading text-xl font-bold text-brand-navy mb-3 leading-tight group-hover:text-brand-red transition-colors">
                        <a href="${escAttr(post.href)}">${escText(post.title)}</a>
                    </h3>
                    <p class="text-gray-500 text-sm mb-4 line-clamp-3 flex-grow">
                        ${escText(post.excerpt)}
                    </p>
                    <a href="${escAttr(post.href)}" class="cdf-blog-cta text-sm font-semibold text-brand-navy hover:text-brand-red transition-colors mt-auto">Lire l'article &rarr;</a>
                </div>
            </article>`;
}

function emitListItem(post) {
  if (post.listHtml) return `${' '.repeat(12)}${post.listHtml}`;
  return renderCard(post);
}

function featuredBlock(post) {
  return `${' '.repeat(8)}${FEATURED_START}\n${renderFeatured(post)}\n${' '.repeat(8)}${FEATURED_END}`;
}

function listBlock(posts) {
  const cards = posts.map(emitListItem).join('\n\n');
  return `${' '.repeat(12)}${LIST_START}\n${cards}\n${' '.repeat(12)}${LIST_END}`;
}

function lineStart(html, index) {
  return html.lastIndexOf('\n', index) + 1;
}

export function applyBlogPlan(html, plan) {
  const useMarkers = html.includes(FEATURED_START) && html.includes(LIST_START) && html.includes(LIST_END);
  let featuredFrom;
  let featuredTo;
  let listFrom;
  let listTo;
  if (useMarkers) {
    const featuredToken = html.indexOf(FEATURED_START);
    const featuredStop = html.indexOf(FEATURED_END) + FEATURED_END.length;
    const listToken = html.indexOf(LIST_START);
    const listStop = html.indexOf(LIST_END) + LIST_END.length;
    featuredFrom = lineStart(html, featuredToken);
    featuredTo = featuredStop;
    listFrom = lineStart(html, listToken);
    listTo = listStop;
  } else {
    const articles = blogArticles(html);
    const featured = articles.find((block) => block.html.includes('À la une'));
    const cards = articles.filter((block) => block !== featured);
    if (!featured || cards.length === 0) {
      throw new Error('blog.html has no featured article or card list to replace');
    }
    featuredFrom = lineStart(html, featured.start);
    featuredTo = featured.end;
    listFrom = lineStart(html, cards[0].start);
    listTo = cards[cards.length - 1].end;
  }
  if (!(featuredFrom < featuredTo && featuredTo <= listFrom && listFrom < listTo)) {
    throw new Error('Blog index regions are out of order');
  }
  return html.slice(0, featuredFrom)
    + featuredBlock(plan.featured)
    + html.slice(featuredTo, listFrom)
    + listBlock(plan.list)
    + html.slice(listTo);
}

function rebuildBlog(root = ROOT) {
  const path = join(root, 'blog.html');
  const html = readFileSync(path, 'utf8');
  const plan = planBlog({ root, html });
  const next = applyBlogPlan(html, plan);
  if (next !== html) writeFileSync(path, next);
  return { plan, changed: next !== html };
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const { plan, changed } = rebuildBlog();
  const head = plan.list.slice(0, 5).map((post) => `${post.href} (${post.datePublished})`).join(', ');
  console.log(`featured ${plan.featured.href} (${plan.featured.datePublished})`);
  console.log(`list ${plan.list.length}, first: ${head}`);
  console.log(changed ? 'updated blog.html' : 'blog.html already current');
}
