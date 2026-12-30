import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  applyBlogPlan,
  arrange,
  articleMeta,
  comparePosts,
  formatPublished,
  isFeaturedCandidate,
  isRollPost,
  planBlog,
} from './build-blog-index.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

test('tie-break is date, then modified, then filename', () => {
  const older = { href: 'article-z.html', datePublished: '2026-11-01', dateModified: '2026-11-01' };
  const taxes = { href: 'article-taxes-municipales-2027-pourquoi-villes-taxent.html', datePublished: '2026-11-27', dateModified: '2026-11-27' };
  const fetes = { href: 'article-acheteur-fetes-janvier-preparer-achat-2027.html', datePublished: '2026-11-27', dateModified: '2026-11-27' };
  const revised = { href: 'article-z.html', datePublished: '2026-11-27', dateModified: '2026-12-01' };
  assert.ok(comparePosts(fetes, older) < 0);
  assert.ok(comparePosts(fetes, taxes) < 0);
  assert.ok(comparePosts(revised, fetes) < 0);
  const { featured, list } = arrange([
    { ...taxes },
    { ...fetes },
    { href: 'guide-vendeur-estrie.html', datePublished: '2026-12-12', dateModified: '2026-12-12' },
    { href: 'guide-acheteur-estrie.html', datePublished: '2026-12-12', dateModified: '2026-12-12' },
  ]);
  assert.equal(featured.href, fetes.href);
  assert.deepEqual(list.map((post) => post.href), [
    'guide-acheteur-estrie.html',
    'guide-vendeur-estrie.html',
    taxes.href,
  ]);
});

test('city guides and sale checklists stay out of the card roll', () => {
  assert.equal(isRollPost('article-vendre-acheter-sherbrooke.html'), false);
  assert.equal(isRollPost('article-documents-vente-maison.html'), false);
  assert.equal(isRollPost('article-previsions-2026.html'), true);
  assert.equal(isRollPost('guide-acheteur-estrie.html'), true);
  assert.equal(isFeaturedCandidate('guide-acheteur-estrie.html'), false);
  assert.equal(isFeaturedCandidate('article-acheteur-fetes-janvier-preparer-achat-2027.html'), true);
  assert.equal(formatPublished('2026-11-01'), '1er novembre 2026');
  assert.equal(formatPublished('2026-11-27'), '27 novembre 2026');
});

test('Article JSON-LD date is read from graph and from a single node', () => {
  const graph = readFileSync(join(root, 'article-taxes-municipales-2027-pourquoi-villes-taxent.html'), 'utf8');
  const single = readFileSync(join(root, 'article-previsions-2026.html'), 'utf8');
  assert.equal(articleMeta(graph).datePublished, '2026-11-27');
  assert.equal(articleMeta(single).datePublished, '2026-01-05');
  assert.equal(articleMeta(single).author, 'Pierre-Olivier Chiasson');
});

test('the live roll features the newest article page and keeps the rest newest-first', () => {
  const html = readFileSync(join(root, 'blog.html'), 'utf8');
  const plan = planBlog({ root, html });
  assert.equal(plan.featured.href, 'article-inspection-preachat-sherbrooke.html');
  assert.equal(plan.featured.datePublished, '2026-12-30');
  assert.equal(plan.list[0].href, 'article-offres-multiples-surenchere-sherbrooke.html');
  assert.equal(plan.list[1].href, 'article-quartiers-sherbrooke-familles.html');
  assert.equal(plan.list[2].href, 'article-renovations-avant-de-vendre-sherbrooke.html');
  assert.equal(plan.list[3].href, 'article-vendre-dabord-ou-acheter-dabord-sherbrooke.html');
  assert.equal(plan.list[4].href, 'article-marche-immobilier-sherbrooke.html');
  assert.ok(plan.list.some((post) => post.href === 'article-previsions-2026.html'));
  assert.equal(plan.list.some((post) => post.href === plan.featured.href), false);
  assert.equal(plan.list.some((post) => post.href.startsWith('article-vendre-acheter-')), false);
  assert.equal(plan.list.some((post) => post.href.startsWith('article-documents-vente-')), false);
  for (let i = 1; i < plan.list.length; i += 1) {
    assert.ok(comparePosts(plan.list[i - 1], plan.list[i]) <= 0, plan.list[i].href);
  }

  const next = applyBlogPlan(html, plan);
  const again = applyBlogPlan(next, planBlog({ root, html: next }));
  assert.equal(again, next);
  const featuredAt = html.indexOf('<article class="bg-white rounded-2xl');
  assert.equal(next.slice(0, featuredAt), html.slice(0, featuredAt));
  const news = 'Ne manquez rien';
  assert.equal(next.slice(next.indexOf(news)), html.slice(html.indexOf(news)));
  assert.match(next, /<a href="article-inspection-preachat-sherbrooke.html">Inspection préachat à Sherbrooke : les pièges à éviter<\/a>/);
  assert.match(next, /Inspection préachat à Sherbrooke : les pièges à éviter, le choix de l'inspecteur, la lecture du rapport, le radon et les recours pour un vice caché\./);
  assert.match(next, /<a href="article-acheteur-fetes-janvier-preparer-achat-2027.html">Acheter en 2027 : quoi préparer pendant les Fêtes<\/a>/);
  assert.match(next, /Par Jade Sirois/);
  assert.match(next, /href="article-previsions-2026.html">Prévisions du marché immobilier en Estrie pour 2026<\/a>/);
  assert.match(next, /Budgets 2027 de Sherbrooke et Magog/);
  assert.equal(next.includes('article-vendre-acheter-sherbrooke.html'), true);
  assert.equal((next.match(/<link rel="canonical"/g) || []).length, 1);
  assert.match(next, /<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">/);
});
