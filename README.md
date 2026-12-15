# The Shuffle Editor (https://shuffle.dev)

NOTE: npm commands overwrite the ./public directory.

## 1. Getting Started

Project's source files are placed in ./src/ directory. 
* ./src/assets - default static files (eg. image placeholders). You should replace them with your own files.
* ./src/tailwind/ - Tailwind config file used to build the theme. Variables used in Theme Customizer are located in tailwind.config.js file.

All your pages (templates) are stored in separated .pug or .html files (depends on your export preferences)
* ./src/pug/*.pug 
* ./src/html/*.html 

## 2. Installation

```
# Install dependencies
npm install 

# Run dev server with live preview (Browsersync)
npm run watch

# Or make a production build 
npm run build
```

## 3. Contact

If you have found any bugs in the Tailwind Builder, have any questions, 
comments or ideas for new features feel free to contact us:

support@shuffle.dev

## 4. Credits & Special thanks

We use placeholders from https://unsplash.com/
<!-- Relance du déploiement GitHub Pages, 2026-11-10 -->

## IndexNow

La clé publique est le fichier `a0e74cb6268768dd355b21e257e1eb30.txt` à la racine du site. Il doit rester accessible à `https://chiassondefrancesco.ca/a0e74cb6268768dd355b21e257e1eb30.txt` et ne contenir que la clé.

Le fichier de clé est déjà en place. À chaque poussée sur `main`, le workflow `.github/workflows/indexnow.yml` envoie à IndexNow (Bing, Yandex) les URL dont le fichier a changé dans ce commit. Le script `scripts/indexnow.mjs` ne contacte pas IndexNow sans l'argument `--send`, pour éviter un ping depuis un poste local ou une pull request.

Un GET manuel reste possible :

```
https://api.indexnow.org/indexnow?url=https%3A%2F%2Fchiassondefrancesco.ca%2F&key=a0e74cb6268768dd355b21e257e1eb30
```

Pour plusieurs URL, un POST JSON vers `https://api.indexnow.org/indexnow` :

```json
{
  "host": "chiassondefrancesco.ca",
  "key": "a0e74cb6268768dd355b21e257e1eb30",
  "keyLocation": "https://chiassondefrancesco.ca/a0e74cb6268768dd355b21e257e1eb30.txt",
  "urlList": [
    "https://chiassondefrancesco.ca/"
  ]
}
```

Remplacez `url` ou `urlList` par les pages https modifiées, sans www.
