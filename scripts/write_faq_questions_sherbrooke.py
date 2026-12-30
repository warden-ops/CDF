#!/usr/bin/env python3
"""Write Sherbrooke seller/buyer question pages, hub, sitemap and llms.txt entries."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
DATE = "2026-12-30"
DATE_FR = "30 décembre 2026"
APCIQ = "https://comapciqca-152af.kxcdn.com/sam/pdf/bar/2026/202603-bar-sherbrooke.pdf"
APCIQ_COM = "https://apciq.ca/rmr-de-sherbrooke-trois-rivieres-et-drummondville-trois-marches-qui-resistent-au-ralentissement-observe-ailleurs-au-quebec/"
SCHL_XLSX = "https://assets.cmhc-schl.gc.ca/sites/cmhc/professional/housing-markets-data-and-research/housing-data-tables/rental-market/rental-market-report-data-tables/2026/rmr-sherbrooke-2026-fr.xlsx"
SCHL_RMR = "https://www.cmhc-schl.gc.ca/professionnels/marche-du-logement-donnees-et-recherche/marches-de-lhabitation/rapports-sur-le-marche-locatif"
SCHL_ASSUR = "https://www.cmhc-schl.gc.ca/consommateurs/acheter-une-maison/assurance-pret-hypothecaire-pour-les-consommateurs/-faq--lassurance-pret-hypothecaire"
BDC = "https://www.banqueducanada.ca/grandes-fonctions/politique-monetaire/taux-directeur/"
VILLE_ROLE = "https://www.sherbrooke.ca/fr/services-a-la-population/taxes-et-evaluation/evaluation-fonciere/role-d-evaluation"
VILLE_ROLE_PDF = "https://contenu.maruche.ca/Fichiers/3337a882-4a53-e611-80ea-00155d09650f/Sites/333ceda8-915d-e611-80ea-00155d09650f/Documents/Taxes%20et%20evaluation/Pr%C3%A9sentation%20d%C3%A9p%C3%B4t%20r%C3%B4le%20d'%C3%A9valuation_2025.pdf"
VILLE_MUT = "https://www.sherbrooke.ca/fr/services-a-la-population/taxes-et-evaluation/droits-de-mutation-immobiliere"
OACIQ_RET = "https://www.oaciq.com/fr/grand-public/mon-courtier/comment-retribuer-mon-courtier-immobilier-residentiel/"
OACIQ_VEND = "https://www.oaciq.com/fr/grand-public/vendre/retribution-payable-vendeur/"
OACIQ_ACHAT = "https://www.oaciq.com/fr/grand-public/acheter/retribution-payable-par-lacheteur-contrat-de-courtage-exclusif-achat/"
OACIQ_REG = "https://registre.oaciq.com/fr"
CELIAPP = "https://www.canada.ca/fr/agence-revenu/services/impot/particuliers/sujets/compte-epargne-libre-impot-achat-premiere-propriete/ouvrir-vos-celiapp.html"
FIN_CREDIT = "https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/finances/publications-adm/Bulletins/FR/BULFR_2026-2.pdf"
CCQ_1068 = "https://www.legisquebec.gouv.qc.ca/fr/version/lc/CCQ-1991?code=se:1068_1"
QC_COPRO = "https://www.quebec.ca/habitation-territoire/achat-vente/condos-coproprietes/mesures-coproprietes"
STATCAN = "https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/details/page.cfm?Lang=F&amp;DGUIDlist=2021A00052443027&amp;GENDERlist=1&amp;STATISTIClist=1&amp;HEADERlist=0"

A = 'class="text-brand-navy font-medium hover:text-brand-red"'
P = 'class="text-gray-600 leading-relaxed mb-6"'
H2 = 'class="font-heading text-2xl font-bold text-brand-navy mt-10 mb-4"'
UL = 'class="list-disc pl-5 space-y-2 text-gray-600 mb-6"'
OL = 'class="list-decimal pl-5 space-y-2 text-gray-600 mb-6"'

AUTHORS = {
    "po": {
        "name": "Pierre-Olivier Chiasson",
        "file": "pierre-olivier.html",
        "job": "Courtier immobilier résidentiel et commercial",
        "permit": "H4199",
        "id": "https://chiassondefrancesco.ca/pierre-olivier.html#person",
    },
    "jade": {
        "name": "Jade Sirois",
        "file": "jade.html",
        "job": "Courtière immobilière résidentielle",
        "permit": "J8023",
        "id": "https://chiassondefrancesco.ca/jade.html#person",
    },
    "marco": {
        "name": "Marco De Francesco",
        "file": "marco.html",
        "job": "Courtier immobilier résidentiel et commercial",
        "permit": "H3493",
        "id": "https://chiassondefrancesco.ca/marco.html#person",
    },
}


def L(href: str, text: str) -> str:
    return f'<a {A} href="{href}">{text}</a>'


def faq_html(items: list[tuple[str, str]]) -> str:
    blocks = []
    for q, a in items:
        blocks.append(
            f'<div class="border border-gray-200 rounded-xl p-5 bg-white mb-4">'
            f'<h3 class="font-semibold text-brand-navy mb-2">{q}</h3>'
            f'<p class="text-gray-600 leading-relaxed">{a}</p></div>'
        )
    return "\n".join(blocks)


def table(headers: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return (
        f'<div class="a1-table-wrap"><table class="a1-table"><thead><tr>{th}</tr></thead>'
        f"<tbody>{body}</tbody></table></div>"
    )


def src_note(text: str) -> str:
    return f'<p class="text-sm text-gray-500 leading-relaxed mb-6">{text}</p>'


NAV = """  <nav class="py-4 px-6 fixed w-full top-0 z-50 bg-brand-navy shadow-md">
    <div class="relative max-w-7xl mx-auto flex items-center justify-between">
      <a href="index.html"><span class="cdf-lockup"><img class="cdf-lockup-team" src="/src/assets/logocdf.svg" alt="Équipe Chiasson De Francesco, courtiers immobiliers" width="140" height="68"><span class="cdf-lockup-rule" aria-hidden="true"></span><img class="cdf-lockup-agency" src="/assets-v2/logo-remax-dabord-creme-280.webp" srcset="/assets-v2/logo-remax-dabord-creme-280.webp 280w, /assets-v2/logo-remax-dabord-creme-400.webp 400w" sizes="64px" alt="RE/MAX D'ABORD, agence immobilière" width="280" height="132"></span></a>
      <div class="hidden md:flex items-center gap-10">
        <a href="index.html" class="text-white hover:text-brand-red font-medium">Accueil</a>
        <a href="index.html#about" class="text-white hover:text-brand-red font-medium">Équipe</a>
        <a href="proprietes.html" class="text-white hover:text-brand-red font-medium">Propriétés</a>
        <a href="blog.html" class="text-white hover:text-brand-red font-medium">Blogue</a>
        <a href="index.html#contact" class="text-white hover:text-brand-red font-medium">Contact</a>
      </div>
      <button id="mobile-menu-btn" class="md:hidden text-white" aria-label="Menu"><svg xmlns="http://www.w3.org/2000/svg" class="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" /></svg></button>
    </div>
    <div id="mobile-menu" class="hidden md:hidden bg-brand-navy px-6 py-6 space-y-4 border-t border-white/10 mt-4">
      <a href="index.html" class="block text-white">Accueil</a>
      <a href="proprietes.html" class="block text-white">Propriétés</a>
      <a href="blog.html" class="block text-white">Blogue</a>
      <a href="index.html#contact" class="block text-white">Contact</a>
    </div>
  </nav>"""

FOOTER = """  <footer class="bg-[#232323] text-gray-400 py-12 border-t-4 border-brand-red">
    <div class="max-w-7xl mx-auto px-6 text-sm">
<div class="cdf-fbrand cdf-fbrand--center"><div class="cdf-fbrand-logos"><img class="cdf-fbrand-team" src="/src/assets/logocdf.svg" alt="Équipe Chiasson De Francesco, courtiers immobiliers" width="140" height="68" loading="lazy"><span class="cdf-fbrand-rule" aria-hidden="true"></span><img class="cdf-fbrand-agency" src="/assets-v2/logo-remax-dabord-creme-280.webp" alt="RE/MAX D'ABORD, agence immobilière" width="280" height="132" loading="lazy"></div><p class="cdf-fbrand-legal">RE/MAX D'ABORD, agence immobilière</p></div>
      <div class="flex flex-wrap justify-center gap-4">
        <a href="index.html" class="hover:text-brand-red">Accueil</a>
        <a href="vendre.html" class="hover:text-brand-red">Vendre</a>
        <a href="acheter.html" class="hover:text-brand-red">Acheter</a>
        <a href="courtier-commercial.html" class="hover:text-brand-red">Commercial</a>
        <a href="proprietes.html" class="hover:text-brand-red">Propriétés</a>
        <a href="regions-desservies.html" class="hover:text-brand-red">Régions</a>
        <a href="blog.html" class="hover:text-brand-red">Blogue</a>
        <a href="questions-frequentes-sherbrooke.html" class="hover:text-brand-red">Questions fréquentes</a>
      </div>
      <p class="text-center text-xs text-gray-500 mt-6">&copy; 2026 Équipe Chiasson De Francesco. 157 boul. Jacques-Cartier Sud, Sherbrooke.</p>
    </div>
  </footer>
  <script>var b=document.getElementById('mobile-menu-btn'),m=document.getElementById('mobile-menu');if(b&&m)b.addEventListener('click',function(){m.classList.toggle('hidden');});</script>
  <script src="/src/assets/cdf-forms.js"></script>
  <script src="https://link.msgsndr.com/js/form_embed.js"></script>
</body>
</html>
"""

STYLE = """  <link rel="stylesheet" href="/src/assets/cdf-forms.css">
  <link rel="stylesheet" href="/public/css/site.min.css">
  <link rel="stylesheet" href="/src/assets/cdf-marque.css">
  <link rel="stylesheet" href="/src/assets/cdf-layout.css">
  <style>
    main { min-width: 0; max-width: 100%; }
    .a1-table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; margin: 0 0 1.5rem; max-width: 100%; }
    main p, main li, main h1, main h2, main h3 { overflow-wrap: anywhere; }
    .a1-table { width: 100%; border-collapse: collapse; min-width: 40rem; font-size: 0.9375rem; line-height: 1.45; }
    .a1-table th, .a1-table td { text-align: left; padding: 0.65rem 0.75rem; border-bottom: 1px solid #e5e7eb; vertical-align: top; }
    .a1-table th { background: #0c2749; color: #fff; font-weight: 600; }
    .a1-table tbody tr:nth-child(even) td { background: #f9fafb; }
    .a1-cta { display: inline-block; background: #0c2749; color: #fff; font-weight: 600; padding: 0.75rem 1.5rem; border-radius: 0.5rem; }
    .a1-cta:hover { background: #AA1120; color: #fff; }
  </style>"""


def jsonld(page: dict) -> str:
    author = AUTHORS[page["author"]]
    url = f"https://chiassondefrancesco.ca/{page['slug']}"
    faq_entities = []
    for q, a in page["faq_plain"]:
        faq_entities.append(
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
        )
    graph = [
        {
            "@type": "Article",
            "@id": f"{url}#article",
            "headline": page["h1"],
            "description": page["description"],
            "url": url,
            "datePublished": DATE,
            "dateModified": DATE,
            "inLanguage": "fr-CA",
            "image": {
                "@type": "ImageObject",
                "url": "https://chiassondefrancesco.ca/src/assets/images/chiassondefrancescoteam.jpg",
                "width": 1438,
                "height": 1438,
            },
            "author": {
                "@type": "Person",
                "@id": author["id"],
                "name": author["name"],
                "jobTitle": author["job"],
                "url": f"https://chiassondefrancesco.ca/{author['file']}",
                "identifier": author["permit"],
                "worksFor": {
                    "@type": "Organization",
                    "name": "Équipe Chiasson De Francesco",
                    "url": "https://chiassondefrancesco.ca/",
                    "parentOrganization": {
                        "@type": "Organization",
                        "name": "RE/MAX D'ABORD, agence immobilière",
                    },
                },
            },
            "publisher": {
                "@type": "Organization",
                "@id": "https://chiassondefrancesco.ca/#organization",
                "name": "Équipe Chiasson De Francesco",
                "url": "https://chiassondefrancesco.ca/",
                "logo": {
                    "@type": "ImageObject",
                    "url": "https://chiassondefrancesco.ca/src/assets/logo.png",
                    "width": 908,
                    "height": 244,
                },
            },
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        },
        {
            "@type": "FAQPage",
            "@id": f"{url}#faq",
            "mainEntity": faq_entities,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://chiassondefrancesco.ca/"},
                {"@type": "ListItem", "position": 2, "name": "Blogue", "item": "https://chiassondefrancesco.ca/blog.html"},
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": "Questions fréquentes",
                    "item": "https://chiassondefrancesco.ca/questions-frequentes-sherbrooke.html",
                },
                {"@type": "ListItem", "position": 4, "name": page["h1"], "item": url},
            ],
        },
    ]
    if page.get("hub"):
        graph[2]["itemListElement"] = graph[2]["itemListElement"][:3]
        graph[2]["itemListElement"][2] = {
            "@type": "ListItem",
            "position": 3,
            "name": page["h1"],
            "item": url,
        }
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def render(page: dict) -> str:
    author = AUTHORS[page["author"]]
    url = f"https://chiassondefrancesco.ca/{page['slug']}"
    crumb_mid = (
        page["h1"]
        if page.get("hub")
        else f'<a href="questions-frequentes-sherbrooke.html" class="hover:text-brand-red">Questions fréquentes</a> / {page["h1"]}'
    )
    cta_href = page.get("cta_href", "evaluation.html")
    cta_label = page.get("cta_label", "Demander un avis de valeur marchande")
    html = f"""<!DOCTYPE html>
<html lang="fr-CA" class="scroll-smooth">
<head>
<script src="https://analytics.ahrefs.com/analytics.js" data-key="4ckaYj5IGoHp9NJRBWOjUQ" async></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-VBQPR5ZNV0"></script>
  <script src="/src/assets/js/ga.js"></script>
<script src="/src/assets/js/consent-pixel.js"></script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
  <meta name="description" content="{page['description']}">
  <title>{page['title']}</title>
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{page['title']}">
  <meta property="og:description" content="{page['description']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://chiassondefrancesco.ca/src/assets/images/chiassondefrancescoteam.jpg">
  <meta property="og:image:width" content="1438">
  <meta property="og:image:height" content="1438">
  <meta property="og:locale" content="fr_CA">
  <meta property="article:published_time" content="{DATE}">
  <meta property="article:modified_time" content="{DATE}">
  <link rel="icon" type="image/svg+xml" href="/src/assets/favicon.svg">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css?family=Inter:400,500,600,700|Playfair+Display:600,700&amp;display=swap">
  <script type="application/ld+json">
{jsonld(page)}
</script>
{STYLE}

  <meta property="og:site_name" content="Équipe Chiasson De Francesco">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page['title']}">
  <meta name="twitter:description" content="{page['description']}">
  <meta name="twitter:image" content="https://chiassondefrancesco.ca/src/assets/images/chiassondefrancescoteam.jpg">
</head>
<body class="antialiased bg-gray-50 text-gray-900 font-body min-h-screen flex flex-col">
{NAV}
  <main class="pt-32 pb-20">
    <div class="max-w-3xl mx-auto px-6">
      <nav class="text-sm text-gray-500 mb-6" aria-label="Fil d'Ariane"><a href="index.html" class="hover:text-brand-red">Accueil</a> / <a href="blog.html" class="hover:text-brand-red">Blogue</a> / {crumb_mid}</nav>
      <div class="inline-block bg-brand-navy text-white px-3 py-1 rounded-full text-xs font-bold uppercase mb-4">{page['kicker']}</div>
      <h1 class="font-heading text-4xl md:text-5xl font-bold text-brand-navy mb-4">{page['h1']}</h1>
      <p class="text-sm text-gray-500 mb-8">Par <strong><a class="text-brand-navy font-medium hover:text-brand-red" href="{author['file']}">{author['name']}</a></strong>, {author['job'].lower()}, permis OACIQ {author['permit']}, RE/MAX D'ABORD, agence immobilière (permis A3106) · Mis à jour le <time datetime="{DATE}">{DATE_FR}</time></p>
      <p class="text-lg font-medium text-brand-navy mb-8 leading-relaxed"><strong>En bref.</strong> {page['en_bref']}</p>
      {page['body']}
      <h2 {H2}>Questions fréquentes</h2>
      {faq_html(page['faq'])}
      <h2 {H2}>Parlons de votre projet à Sherbrooke</h2>
      <p {P}>{page['cta_text']}</p>
      <p {P}><a class="a1-cta" href="{cta_href}">{cta_label}</a></p>
      <p {P}>Pierre-Olivier Chiasson, courtier immobilier résidentiel et commercial, <a {A} href="tel:+18199194631">819-919-4631</a>.</p>
      <p {P}>Agence : RE/MAX D'ABORD, 819-822-2222</p>
      <p {P}>Équipe Chiasson De Francesco Courtiers immobiliers Sherbrooke, 157, boulevard Jacques-Cartier Sud, Sherbrooke (Québec) J1J 2Z4. Pierre-Olivier Chiasson (permis H4199), Marco De Francesco (permis H3493) et Jade Sirois (permis J8023) détiennent un permis de courtier de l'OACIQ. Vous pouvez vérifier chaque permis au {L(OACIQ_REG, "registre de l'OACIQ")}.</p>
      <p class="text-sm text-gray-500 leading-relaxed mb-6"><em>Information à jour le <time datetime="{DATE}">{DATE_FR}</time>. Cette page est fournie à titre d'information générale seulement et ne constitue pas un avis juridique, fiscal ou financier. Les chiffres de marché décrivent un ensemble de ventes, pas la valeur d'une adresse.</em></p>
      <h2 {H2}>Sources</h2>
      <ul {UL}>{page['sources']}</ul>
      <p {P}>Pages liées : {page['related']}</p>
      <aside class="border border-gray-200 rounded-xl p-5 bg-white mt-10 mb-6"><p class="text-gray-600 leading-relaxed"><strong>À propos :</strong> l'Équipe Chiasson De Francesco est une équipe de courtiers immobiliers résidentiels et commerciaux de RE/MAX D'ABORD, à Sherbrooke. Nous ne sommes pas un cabinet de planification financière ni de fiscalité ; pour votre situation fiscale, consultez Revenu Québec ou un professionnel en fiscalité.</p></aside>
    </div>
  </main>
{FOOTER}"""
    return html


def pages() -> list[dict]:
    from faq_questions_content import PAGES
    return PAGES


def main() -> None:
    for page in pages():
        path = ROOT / page["slug"]
        path.write_text(render(page), encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
