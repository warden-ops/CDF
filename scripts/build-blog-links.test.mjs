import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  applyModifiedDate,
  chooseRelated,
  contentFingerprint,
  frenchDate,
  isBlogArticle,
  lastContentDate,
  planLinks,
  rebuildLinks,
  topicScore,
  topicsOf,
  updateSitemapLastmod,
  weaveRegionLead,
} from './build-blog-links.mjs';
import { urlsFromPaths } from './indexnow.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const forbidden = /\b(meilleures?|meilleurs?|garantir|garantit|maximiser|experts?|gratuites?|gratuits?|incontournables?)\b/i;

test('city guides in one cluster outrank an unrelated article', () => {
  const source = { href: 'article-vendre-acheter-bromont.html', city: 'bromont', topics: topicsOf('article-vendre-acheter-bromont.html') };
  const sutton = { href: 'article-vendre-acheter-sutton.html', city: 'sutton', topics: topicsOf('article-vendre-acheter-sutton.html') };
  const taxes = { href: 'article-taxes-municipales-2027-pourquoi-villes-taxent.html', city: '', topics: topicsOf('article-taxes-municipales-2027-pourquoi-villes-taxent.html') };
  assert.ok(topicScore(source, sutton) > topicScore(source, taxes));
});

test('related lists stay between 3 and 5 and cover thin articles', () => {
  const posts = [
    'article-eviter-les-pieges.html',
    'article-frais-caches.html',
    'article-premiere-maison-estrie.html',
    'article-schl-premier-acheteur.html',
    'guide-acheteur-estrie.html',
  ].map((href) => ({ href, city: '', topics: topicsOf(href) }));
  const existing = new Map(posts.map((post) => [post.href, new Set(post.href.endsWith('pieges.html') ? ['blog.html'] : ['blog.html', 'acheter.html'])]));
  const related = chooseRelated(posts, existing);
  for (const post of posts) {
    const picks = related.get(post.href);
    assert.ok(picks.length >= 3 && picks.length <= 5, post.href);
    assert.equal(picks.includes(post.href), false);
  }
});

test('a region lead links the city guide without rewriting the sentence', () => {
  const before = '<p class="lead">L\'équipe accompagne les vendeurs et les acheteurs de Bromont, ville de la MRC.</p>';
  const once = weaveRegionLead(before, 'article-vendre-acheter-bromont.html');
  const twice = weaveRegionLead(once, 'article-vendre-acheter-bromont.html');
  assert.equal(twice, once);
  assert.match(once, /<a href="\/article-vendre-acheter-bromont.html">vendeurs et les acheteurs de Bromont<\/a>/);
  assert.match(once, /ville de la MRC/);
  assert.equal(weaveRegionLead('<p>vendeurs et les acheteurs de cette ville.</p>', 'article-vendre-acheter-stanstead.html'), '<p>vendeurs et les acheteurs de cette ville.</p>');
});

test('sitemap lastmod follows dateModified and leaves other URLs', () => {
  const xml = [
    '<url><loc>https://chiassondefrancesco.ca/acheter.html</loc><lastmod>2026-12-14</lastmod></url>',
    '<url><loc>https://chiassondefrancesco.ca/article-bord-de-lac-estrie.html</loc><lastmod>2026-12-14</lastmod></url>',
  ].join('\n');
  const next = updateSitemapLastmod(xml, [{ href: 'article-bord-de-lac-estrie.html', dateModified: '2026-08-18' }]);
  assert.match(next, /article-bord-de-lac-estrie\.html<\/loc><lastmod>2026-08-18<\/lastmod>/);
  assert.match(next, /acheter\.html<\/loc><lastmod>2026-12-14<\/lastmod>/);
});

test('IndexNow only keeps public site URLs from changed files', () => {
  assert.deepEqual(urlsFromPaths([
    'article-frais-caches.html',
    'regions/bromont.html',
    'src/assets/js/ga.js',
    'robots.txt',
  ]), [
    'https://chiassondefrancesco.ca/article-frais-caches.html',
    'https://chiassondefrancesco.ca/regions/bromont.html',
  ]);
  assert.equal(isBlogArticle('article-frais-caches.html'), true);
  assert.equal(isBlogArticle('robots.txt'), false);
});

test('content date ignores the related block and the modified stamp', () => {
  const body = '<main><p>Texte du marché.</p></main>';
  const withBlock = `${body}\n<!-- RELATED:START --><a href="x.html">À lire aussi</a><!-- RELATED:END -->`;
  const stamped = body.replace('Texte', 'Texte') + '<p>Information à jour le 18 août 2026.</p>';
  const restamped = body + '<p>Information à jour le 12 décembre 2026.</p>';
  assert.equal(contentFingerprint(withBlock), contentFingerprint(body));
  assert.equal(contentFingerprint(stamped), contentFingerprint(restamped));
  assert.equal(frenchDate('2026-11-01'), '1er novembre 2026');
  assert.equal(frenchDate('2026-12-12'), '12 décembre 2026');
  const updated = applyModifiedDate(
    '<p>Publié le 1er novembre 2026</p><p>Information à jour le 1er novembre 2026.</p><script>{"dateModified": "2026-11-01","datePublished": "2026-11-01"}</script>',
    '2026-11-01',
    '2026-12-12',
  );
  assert.match(updated, /Publié le 1er novembre 2026/);
  assert.match(updated, /Information à jour le 12 décembre 2026/);
  assert.match(updated, /"dateModified": "2026-12-12"/);
  assert.match(updated, /"datePublished": "2026-11-01"/);
});

test('sample articles take their last content commit, not today', () => {
  assert.equal(lastContentDate(root, 'article-declaration-vendeur.html'), '2026-12-12');
  assert.equal(lastContentDate(root, 'article-notaire-immobilier-quebec.html'), '2026-12-12');
  assert.equal(lastContentDate(root, 'article-magog-ou-sherbrooke.html'), '2026-12-12');
});

test('the live blog has no orphan and every article has a related block', () => {
  const first = rebuildLinks(root);
  const second = rebuildLinks(root);
  assert.equal(second.articlesChanged, 0);
  assert.equal(second.regionsChanged, 0);
  assert.equal(second.llmsChanged, false);
  assert.equal(second.sitemapChanged, false);
  assert.ok(first.articles >= 60);

  const plan = planLinks(root);
  const llms = readFileSync(join(root, 'llms.txt'), 'utf8');
  const sitemap = readFileSync(join(root, 'sitemap.xml'), 'utf8');
  for (const post of plan.posts) {
    const html = readFileSync(join(root, post.href), 'utf8');
    const block = html.slice(html.indexOf('<!-- RELATED:START -->'), html.indexOf('<!-- RELATED:END -->'));
    const links = [...block.matchAll(/<a [^>]*href="([^"]+)"[^>]*>([^<]+)<\/a>/g)];
    assert.ok(links.length >= 3 && links.length <= 5, post.href);
    assert.match(block, /À lire aussi/);
    assert.equal(/cliquez ici/i.test(block), false);
    assert.equal(forbidden.test(block), false, post.href);
    assert.match(html, /"@type": "BreadcrumbList"/);
    assert.match(html, /"dateModified"/);
    assert.match(html, /"@type": "Person"/);
    assert.match(html, /"@type": "Organization"/);
    assert.equal((html.match(/<link rel="canonical"/g) || []).length, 1);
    const row = sitemap.match(new RegExp(`${post.href}</loc><lastmod>([^<]+)</lastmod>`));
    assert.equal(row && row[1], post.dateModified, post.href);
    const escaped = post.href.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    assert.match(llms, new RegExp(`${escaped}\\): \\S`));
  }
  const declaration = readFileSync(join(root, 'article-declaration-vendeur.html'), 'utf8');
  assert.match(declaration, /"dateModified": "2026-12-12"/);
  const taxes = readFileSync(join(root, 'article-taxes-municipales-2027-pourquoi-villes-taxent.html'), 'utf8');
  assert.match(taxes, /Publié le 27 novembre 2026/);
  assert.match(taxes, /Information à jour le 12 décembre 2026/);
  assert.match(sitemap, /<loc>https:\/\/chiassondefrancesco.ca\/<\/loc><lastmod>2026-12-12<\/lastmod>/);
  assert.match(sitemap, /<loc>https:\/\/chiassondefrancesco.ca\/acheter.html<\/loc><lastmod>2026-12-12<\/lastmod>/);
});
