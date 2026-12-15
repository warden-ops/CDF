/**
 * Tell IndexNow (Bing, Yandex) about changed public URLs.
 *
 * The key file is already at the site root. This script does not call the
 * network unless --send is passed. The GitHub workflow on main does that
 * after a push. A local build does not.
 */
import { readFileSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const HOST = 'chiassondefrancesco.ca';
const ORIGIN = `https://${HOST}`;
const KEY_FILE = 'a0e74cb6268768dd355b21e257e1eb30.txt';

export function urlsFromPaths(paths) {
  const urls = [];
  for (const file of paths) {
    const name = file.replace(/\\/g, '/');
    if (name === 'robots.txt') continue;
    if (name.endsWith('.html')) {
      urls.push(name === 'index.html' ? `${ORIGIN}/` : `${ORIGIN}/${name}`);
    } else if (name === 'llms.txt' || name === 'sitemap.xml' || name === KEY_FILE) {
      urls.push(`${ORIGIN}/${name}`);
    }
  }
  return [...new Set(urls)];
}

export function changedPaths() {
  try {
    const out = execSync('git diff --name-only HEAD~1 HEAD', { cwd: ROOT, encoding: 'utf8' });
    return out.split('\n').map((line) => line.trim()).filter(Boolean);
  } catch {
    return [];
  }
}

export function indexNowBody(urls, key) {
  return {
    host: HOST,
    key,
    keyLocation: `${ORIGIN}/${KEY_FILE}`,
    urlList: urls,
  };
}

async function send(urls) {
  const key = readFileSync(join(ROOT, KEY_FILE), 'utf8').trim();
  const response = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'content-type': 'application/json; charset=utf-8' },
    body: JSON.stringify(indexNowBody(urls, key)),
  });
  const text = await response.text();
  if (response.status !== 200 && response.status !== 202) {
    throw new Error(`IndexNow ${response.status}: ${text.slice(0, 300)}`);
  }
  console.log(`IndexNow ${response.status} for ${urls.length} URL`);
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const urls = urlsFromPaths(changedPaths());
  if (urls.length === 0) {
    console.log('IndexNow: no public URL in the latest commit');
  } else if (process.argv.includes('--send')) {
    await send(urls);
  } else {
    console.log(urls.join('\n'));
  }
}
