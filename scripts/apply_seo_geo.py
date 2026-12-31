#!/usr/bin/env python3
"""Apply CDF SEO/GEO hygiene: unique meta, one description, GA snippet, JSON-LD, sitemap."""

from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://chiassondefrancesco.ca"
GA_MEASUREMENT = "G-VBQPR5ZNV0"
TODAY = date.today().isoformat()

# Same official profiles as the homepage RealEstateAgent JSON-LD.
ORG_SAME_AS = [
    "https://www.facebook.com/equipechiassondefrancesco",
    "https://www.instagram.com/equipechiassondefrancesco",
    "https://www.linkedin.com/in/marcodefrancesco",
    "https://www.remax-quebec.com/fr/courtiers-immobiliers/p-o.chiasson",
    "https://www.remax-quebec.com/fr/courtiers-immobiliers/marco.defrancesco",
    "https://www.remax-quebec.com/fr/courtiers-immobiliers/jade.sirois",
    "https://www.centris.ca/fr/courtier-immobilier~jade-sirois~re-max-d-abord-inc./j8023",
]

# Place name and schema type for regions/*.html areaServed.
REGION_AREA = {
    "ascot-corner": ("Ascot Corner", "City"),
    "austin": ("Austin", "City"),
    "ayers-cliff": ("Ayer's Cliff", "City"),
    "bromont": ("Bromont", "City"),
    "brompton": ("Brompton", "City"),
    "brompton-rock-forest-saint-elie-deauville": (
        "Brompton–Rock Forest–Saint-Élie–Deauville",
        "AdministrativeArea",
    ),
    "coaticook": ("Coaticook", "City"),
    "compton": ("Compton", "City"),
    "cookshire-eaton": ("Cookshire-Eaton", "City"),
    "danville": ("Danville", "City"),
    "deauville": ("Deauville", "City"),
    "east-angus": ("East Angus", "City"),
    "eastman": ("Eastman", "City"),
    "fleurimont": ("Fleurimont", "City"),
    "hatley": ("Hatley", "City"),
    "jacques-cartier": ("Jacques-Cartier", "City"),
    "lac-aylmer": ("Lac Aylmer", "Place"),
    "lac-brome": ("Lac-Brome", "City"),
    "lac-massawippi": ("Lac Massawippi", "Place"),
    "lac-megantic": ("Lac-Mégantic", "City"),
    "lac-memphremagog": ("Lac Memphrémagog", "Place"),
    "lennoxville": ("Lennoxville", "City"),
    "les-nations": ("Les Nations", "City"),
    "magog": ("Magog", "City"),
    "milan": ("Milan", "City"),
    "mont-bellevue": ("Mont-Bellevue", "City"),
    "north-hatley": ("North Hatley", "City"),
    "orford": ("Orford", "City"),
    "richmond": ("Richmond", "City"),
    "rock-forest": ("Rock Forest", "City"),
    "saint-denis-de-brompton": ("Saint-Denis-de-Brompton", "City"),
    "saint-elie": ("Saint-Élie", "City"),
    "saint-isidore-de-clifton": ("Saint-Isidore-de-Clifton", "City"),
    "sainte-catherine-de-hatley": ("Sainte-Catherine-de-Hatley", "City"),
    "sherbrooke": ("Sherbrooke", "City"),
    "stanstead": ("Stanstead", "City"),
    "stoke": ("Stoke", "City"),
    "sutton": ("Sutton", "City"),
    "val-des-sources": ("Val-des-Sources", "City"),
    "valcourt": ("Valcourt", "City"),
    "vieux-nord": ("Vieux-Nord", "City"),
    "waterville": ("Waterville", "City"),
    "weedon": ("Weedon", "City"),
    "windsor": ("Windsor", "City"),
}

LD_SCRIPT_RE = re.compile(
    r'(<script type="application/ld\+json">)(.*?)(</script>)',
    re.S | re.I,
)

GA_SNIPPET = f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT}"></script>
<script src="/src/assets/js/ga.js"></script>'''
CONSENT_PIXEL_TAG = '<script src="/src/assets/js/consent-pixel.js"></script>'

GTAG_BLOCK = re.compile(
    r'(?:\s*<!--\s*Google tag \(gtag\.js\)\s*-->)?'
    r'\s*<script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-VBQPR5ZNV0">\s*</script>\s*'
    r'<script>\s*window\.dataLayer[\s\S]*?gtag\(\s*[\'"]config[\'"]\s*,\s*[\'"]G-VBQPR5ZNV0[\'"]\s*\);\s*</script>',
    re.I,
)

GENERIC_PREFIX = "Équipe Chiasson de Francesco, courtiers immobiliers RE/MAX à Sherbrooke et en Estrie."

SKIP_DIRS = {".git", "node_modules", "emails", ".agents", ".cursor", "public"}

PAGE_META = {
    "index.html": None,  # keep hand-written homepage meta
    "proprietes.html": (
        "Propriétés à vendre en Estrie | Chiasson De Francesco",
        "Maisons, condos, terrains et immeubles commerciaux inscrits par l'équipe Chiasson de Francesco, courtiers RE/MAX à Sherbrooke.",
    ),
    "maisons-a-vendre/sherbrooke.html": (
        "Maison à vendre à Sherbrooke | Équipe Chiasson De Francesco",
        "Maisons, condos, plex et immeubles commerciaux à vendre à Sherbrooke, inscrits par l'Équipe Chiasson De Francesco, RE/MAX D'ABORD. Voyez les inscriptions.",
    ),
    "maisons-a-vendre/estrie.html": (
        "Maison à vendre en Estrie | Équipe Chiasson De Francesco",
        "Maisons, condos, plex et terrains à vendre en Estrie : Sherbrooke, Magog, Coaticook, Windsor et plus. Équipe Chiasson De Francesco, RE/MAX D'ABORD.",
    ),
    "blog.html": (
        "Blogue immobilier Estrie | Chiasson De Francesco",
        "Conseils d'achat et de vente en Estrie : courtier vs vente libre, offre d'achat, condos, bords de lac. Blogue Chiasson de Francesco.",
    ),
    "evaluation.html": (
        "Vendre maintenant ou attendre ? | Chiasson de Francesco",
        "Questionnaire Estrie : durée de détention, projet de vie et secteur. L'équipe Chiasson de Francesco vous dit si une mise en marché a du sens.",
    ),
    "regions-desservies.html": (
        "Régions desservies en Estrie | Chiasson De Francesco",
        "Courtiers immobiliers à Sherbrooke, Magog, Bromont, Orford, North Hatley et 15 autres secteurs de l'Estrie. Équipe Chiasson de Francesco.",
    ),
    "confidentialite.html": (
        "Politique de confidentialité | Chiasson De Francesco",
        "Politique de confidentialité de l'équipe Chiasson de Francesco, courtiers immobiliers RE/MAX D'ABORD à Sherbrooke.",
    ),
    "pierre-olivier.html": (
        "Pierre-Olivier Chiasson, courtier Sherbrooke",
        "Pierre-Olivier Chiasson, courtier immobilier résidentiel et commercial RE/MAX à Sherbrooke. Achat, vente et investissement en Estrie.",
    ),
    "marco.html": (
        "Marco De Francesco | Courtier immobilier résidentiel et commercial à Sherbrooke",
        "Marco De Francesco, courtier RE/MAX D'ABORD à Sherbrooke : résidentiel et commercial, bilingue FR/EN. Achat, vente et plex en Estrie — 819-562-0656.",
    ),
    "jade.html": (
        "Jade Sirois, courtière immobilière Sherbrooke",
        "Jade Sirois, courtière immobilière résidentielle à Sherbrooke. Équipe Chiasson de Francesco, RE/MAX D'ABORD, pour l'achat et la vente en Estrie.",
    ),
    "article-previsions-2026.html": (
        "Prévisions immobilier Estrie 2026 | CDF",
        "Taux, prix et conseils pour acheter ou vendre en Estrie en 2026, par l'équipe Chiasson de Francesco à Sherbrooke.",
    ),
    "article-eviter-les-pieges.html": (
        "Pièges à éviter à l'achat | Chiasson De Francesco",
        "Inspection, financement et négociation : les erreurs fréquentes à l'achat d'une propriété en Estrie, expliquées par nos courtiers.",
    ),
    "article-frais-caches.html": (
        "Frais cachés à l'achat d'une maison | CDF",
        "Notaire, inspection, taxes et déménagement : les coûts souvent oubliés quand on achète une propriété à Sherbrooke et en Estrie.",
    ),
    "article-investir-sherbrooke.html": (
        "Investir en multi-logements à Sherbrooke",
        "Plex et immeubles locatifs à Sherbrooke : ce que les investisseurs doivent vérifier avant d'acheter, avec l'équipe Chiasson de Francesco.",
    ),
    "article-home-staging.html": (
        "Home staging à Sherbrooke | Chiasson De Francesco",
        "Préparer une maison à la vente en Estrie : mise en valeur, photos et première impression, par l'équipe Chiasson de Francesco.",
    ),
    "vendre.html": (
        "Vendre une maison à Sherbrooke | Courtier immobilier Estrie | CDF",
        "Vendre une maison, un condo ou un plex à Sherbrooke : étapes, documents, estimation et négociation avec l'équipe Chiasson De Francesco, RE/MAX D'ABORD.",
    ),
    "acheter.html": (
        "Acheter une maison en Estrie | courtier Sherbrooke | CDF",
        "Acheter à Sherbrooke et en Estrie avec un courtier acheteur : recherche Centris, visites, inspection et négociation. Équipe Chiasson de Francesco.",
    ),
    "courtier-commercial.html": (
        "Courtier immobilier commercial à Sherbrooke | Locaux, bâtisses, terrains | CDF",
        "Courtage commercial Sherbrooke : locaux, fonds de commerce, bâtisses, terrains. Pierre-Olivier et Marco, RE/MAX D'ABORD.",
    ),
    "plex-a-vendre-sherbrooke.html": (
        "Courtier multi-logement et plex à Sherbrooke | Duplex, triplex, immeuble à revenus",
        "Duplex, plex ou immeuble à revenus à Sherbrooke : baux, MRB, MRN, capitalisation et due diligence — équipe CDF, RE/MAX D'ABORD.",
    ),
    "article-courtier-ou-vente-libre.html": (
        "Vendre avec un courtier ou seul ? | Estrie | CDF",
        "Prix, clauses, temps et commission : quand un courtier immobilier à Sherbrooke paie, et quand la vente libre peut suffire.",
    ),
    "article-evaluation-marchande-estrie.html": (
        "Évaluation marchande vs municipale | Estrie | CDF",
        "L'évaluation municipale n'est pas le prix de marché à Sherbrooke. Comment une évaluation marchande de courtier s'en distingue.",
    ),
    "article-delai-vente-estrie.html": (
        "Combien de temps pour vendre en Estrie ? | CDF",
        "Prix, saison, type de bien : pourquoi une maison à Sherbrooke ne se vend pas au même rythme qu'un chalet à Orford.",
    ),
    "article-offre-achat-quebec.html": (
        "Comment faire une offre d'achat au Québec | CDF",
        "Promesse d'achat, inspection, financement : les clauses qui protègent un acheteur à Sherbrooke, et celles qui font fuir le vendeur.",
    ),
    "article-bord-de-lac-estrie.html": (
        "Acheter un bord de lac en Estrie | CDF",
        "Accès à l'eau vs vue, fosses, bandes riveraines : ce qu'un acheteur doit vérifier avant d'offrir sur un lac en Estrie.",
    ),
    "article-condo-sherbrooke.html": (
        "Acheter un condo à Sherbrooke | frais et pièges | CDF",
        "Charges, fonds de prévoyance, PV d'assemblée : ce qu'il faut lire avant d'acheter un condo aux Nations, en centre-ville ou à Fleurimont.",
    ),
    "article-premiere-maison-estrie.html": (
        "Première maison en Estrie | budget et étapes | CDF",
        "Mise de fonds, préautorisation, inspection : les étapes d'un premier achat à Sherbrooke, Magog ou en périphérie.",
    ),
    "article-zonage-commercial-sherbrooke.html": (
        "Zonage commercial à Sherbrooke | avant d'acheter | CDF",
        "H10, usages permis, décontamination : pourquoi un local ou une bâtisse à Sherbrooke se juge d'abord au zonage, pas à la vitrine.",
    ),
    "article-inspection-maison-estrie.html": (
        "Inspection préachat en Estrie | fosses et chalets | CDF",
        "Quoi faire inspecter avant d'acheter à Sherbrooke, Magog ou en rang : bâtiment, fosse, puits. Conseils de l'équipe Chiasson de Francesco.",
    ),
    "article-vendre-condo-sherbrooke.html": (
        "Vendre un condo à Sherbrooke | charges et acheteurs | CDF",
        "Copropriété à Sherbrooke : documents à préparer, frais, et comment un prix collé au marché évite un condo qui stagne sur Centris.",
    ),
    "article-navette-sherbrooke.html": (
        "Habiter autour de Sherbrooke | navette Estrie | CDF",
        "Où habiter autour de Sherbrooke selon le trajet, le budget et le mode de vie : Windsor, Richmond, Magog, Coaticook.",
    ),
    "article-terrain-estrie.html": (
        "Acheter un terrain en Estrie | zonage et viabilisation | CDF",
        "Un terrain à Cookshire-Eaton ou en rang n'est pas un prix à l'acre. Zonage, accès et viabilisation avant d'offrir.",
    ),
    "fermette-estrie.html": (
        "Vendre ou acheter une fermette en Estrie | CDF",
        "Fermettes en Estrie : acreage, zonage agricole, bâtiments. L'équipe Chiasson de Francesco accompagne Coaticook, Clifton, Compton.",
    ),
    "chalet-estrie.html": (
        "Acheter ou vendre un chalet en Estrie | CDF",
        "Chalets à Magog, Orford, lacs Estrie : quatre-saisons, fosses, accès. Courtiers Chiasson de Francesco à Sherbrooke.",
    ),
    "plex-sherbrooke.html": (
        "Vendre un plex à Sherbrooke | Chiasson De Francesco",
        "Vendre un plex à Sherbrooke : duplex ou triplex, baux, secteurs et données Centris. L'équipe Chiasson De Francesco prépare le dossier de vente.",
    ),
    "courtier-acheteur-estrie.html": (
        "Courtier acheteur en Estrie | Sherbrooke | CDF",
        "Être représenté à l'achat à Sherbrooke et en Estrie : recherche, inspection, offre. Équipe Chiasson de Francesco.",
    ),
    "article-vendre-hiver-estrie.html": (
        "Vendre sa maison l'hiver en Estrie | CDF",
        "Neige, photos et prix : ce qui change vraiment quand on affiche une maison à Sherbrooke entre novembre et mars.",
    ),
    "article-notaire-immobilier-quebec.html": (
        "Notaire immobilier au Québec | rôle et délais | CDF",
        "Titres, ajustements, acte : ce que le notaire fait (et ne fait pas) quand vous achetez ou vendez à Sherbrooke.",
    ),
    "article-droits-mutation-sherbrooke.html": (
        "Taxe de bienvenue à Sherbrooke : droits de mutation 2026 | CDF",
        "La taxe de bienvenue n'est pas un détail : comment la prévoir à Sherbrooke, Magog ou ailleurs en Estrie.",
    ),
    "article-contre-offre-quebec.html": (
        "Contre-offre immobilière au Québec | CDF",
        "Comment répondre à une offre à Sherbrooke : prix, inspection, inclusions. Conseils de l'équipe Chiasson de Francesco.",
    ),
    "article-credit-impot-taxe-de-bienvenue.html": (
        "Remboursement taxe de bienvenue : jusqu'à 5 875 $ (2026) | Courtiers Sherbrooke",
        "Premier achat en 2026? Québec rembourse jusqu'à 5 875 $ de taxe de bienvenue. Conditions, exemples chiffrés et versement anticipé avant le 1er décembre.",
    ),
    "article-declaration-vendeur.html": (
        "Déclaration du vendeur au Québec | CDF",
        "Fuites, fosses, sinistres : pourquoi une déclaration incomplète coûte plus cher qu'une réparation avouée à Sherbrooke.",
    ),
    "article-pyrrhotite-estrie.html": (
        "Pyrrhotite et fondations en Estrie | CDF",
        "Certaines fondations au Québec ont des problèmes de granulats. En Estrie, inspection et expert, pas un diagnostic en ligne.",
    ),
    "article-schl-premier-acheteur.html": (
        "Mise de fonds SCHL : le minimum pour un premier achat | CDF",
        "Moins de 20 % de mise de fonds : l'assurance prêt existe. Le principe pour un premier achat en Estrie, pas vos primes.",
    ),
    "article-magog-ou-sherbrooke.html": (
        "Magog ou Sherbrooke : où acheter ? | CDF",
        "Services, lac, budget, trajet : les vrais écarts entre acheter à Magog et à Sherbrooke, par des courtiers qui font les deux.",
    ),
    "article-bromont-ou-sutton.html": (
        "Bromont ou Sutton : où acheter ? | CDF",
        "Ski, village, condos et maisons : comment départager Bromont et Sutton sans copier un prix de station.",
    ),
    "article-vendre-plex-sherbrooke.html": (
        "Vendre un plex à Sherbrooke | dossier locatif | CDF",
        "Vendre un plex à Sherbrooke : baux, loyers, photos de chaque logement et comparables du secteur. L'équipe Chiasson De Francesco monte le dossier locatif.",
    ),
    "article-prix-affiche-vs-vente.html": (
        "Prix demandé vs prix de vente en Estrie | CDF",
        "À Sherbrooke, un écart trop grand entre l'affiche et les ventes closes brûle un bien. Comment ancrer le premier prix.",
    ),
    "article-copropriete-documents-quebec.html": (
        "Documents de copropriété au Québec | quoi demander | CDF",
        "Déclaration, PV, fonds, règlements : ce qu'un acheteur de condo à Sherbrooke doit obtenir avant d'offrir.",
    ),
    "article-location-courte-duree-estrie.html": (
        "Location courte durée Magog, Orford, Sutton | CDF",
        "La location courte durée dépend du règlement municipal et de la copropriété. Vérifiez avant d'acheter en Estrie.",
    ),
    "article-photos-mise-en-marche.html": (
        "Photos immobilières en Estrie | mise en marché | CDF",
        "Photos de mise en marché en Estrie : lumière, saison, lac et pièces dégagées avant Centris. L'équipe Chiasson De Francesco prépare des photos honnêtes.",
    ),
    "article-documents-vente-maison.html": (
        "Documents pour vendre une maison au Québec | CDF",
        "Liste des documents pour vendre une maison au Québec : déclaration du vendeur, certificat de localisation, taxes. Guide Chiasson de Francesco, Estrie.",
    ),
    "article-documents-vente-terrain.html": (
        "Documents pour vendre un terrain au Québec | CDF",
        "Documents pour vendre un terrain au Québec : zonage, certificat d'urbanisme, titres, servitudes. Checklist de l'équipe Chiasson de Francesco, Estrie.",
    ),
    "article-documents-vente-plex.html": (
        "Documents pour vendre un plex au Québec | CDF",
        "Documents pour vendre un plex au Québec : baux, loyers, déclaration du vendeur, inspection. Dossier locatif, Chiasson de Francesco à Sherbrooke.",
    ),
    "article-vendre-acheter-sherbrooke.html": ("Vendre ou acheter à Sherbrooke : quoi savoir | CDF", "Vendre ou acheter à Sherbrooke : quartiers, prix, inspection. Guide de l'équipe Chiasson de Francesco, courtiers RE/MAX."),
    "article-vendre-acheter-magog.html": ("Vendre ou acheter à Magog : quoi savoir | CDF", "Vendre ou acheter à Magog : lac Memphrémagog, condos, chalets. Quoi savoir selon l'équipe Chiasson de Francesco."),
    "article-vendre-acheter-bromont.html": ("Vendre ou acheter à Bromont : quoi savoir | CDF", "Vendre ou acheter à Bromont : ski, village, condos. Guide local de l'équipe Chiasson de Francesco en Estrie."),
    "article-vendre-acheter-orford.html": ("Vendre ou acheter à Orford : quoi savoir | CDF", "Vendre ou acheter à Orford : chalets, mont et parc national, habitabilité quatre-saisons à confirmer. Quoi savoir avec l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-north-hatley.html": ("Vendre ou acheter à North Hatley : quoi savoir | CDF", "Vendre ou acheter à North Hatley : lac Massawippi, village. Quoi savoir, équipe Chiasson de Francesco."),
    "article-vendre-acheter-coaticook.html": ("Vendre ou acheter à Coaticook : quoi savoir | CDF", "Vendre ou acheter à Coaticook : ville de services, fermettes, gorge. Guide Chiasson de Francesco, Estrie."),
    "article-vendre-acheter-sutton.html": ("Vendre ou acheter à Sutton : quoi savoir | CDF", "Vendre ou acheter à Sutton : village des Cantons, condos de ski et maisons de rang, distinct de Bromont. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-lac-brome.html": ("Vendre ou acheter à Lac-Brome : quoi savoir | CDF", "Vendre ou acheter à Lac-Brome (Knowlton) : village, lac et rangs, souvent en français et en anglais. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-lennoxville.html": ("Vendre ou acheter à Lennoxville : quoi savoir | CDF", "Vendre ou acheter à Lennoxville (Sherbrooke) : village, plex, campus. Quoi savoir, Chiasson de Francesco."),
    "article-vendre-acheter-fleurimont.html": ("Vendre ou acheter à Fleurimont : quoi savoir | CDF", "Vendre ou acheter à Fleurimont (Sherbrooke) : bungalows, familles, CHUS. Guide Chiasson de Francesco."),
    "article-vendre-acheter-les-nations.html": ("Vendre ou acheter aux Nations : quoi savoir | CDF", "Vendre ou acheter aux Nations (Sherbrooke) : condos, plex, centre. Quoi savoir, Chiasson de Francesco."),
    "article-vendre-acheter-rock-forest.html": ("Vendre ou acheter à Rock Forest : quoi savoir | CDF", "Vendre ou acheter à Rock Forest (Sherbrooke) : terrains plus grands, axe Magog, Saint-Élie et Deauville à part. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-eastman.html": ("Vendre ou acheter à Eastman : quoi savoir | CDF", "Vendre ou acheter à Eastman, entre le village, Orford et Magog : chalets, maisons et saisonnalité à vérifier. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-windsor.html": ("Vendre ou acheter à Windsor : quoi savoir | CDF", "Vendre ou acheter à Windsor (Estrie) : Saint-François, navette Sherbrooke. Guide Chiasson de Francesco."),
    "article-vendre-acheter-stanstead.html": ("Vendre ou acheter à Stanstead : quoi savoir | CDF", "Vendre ou acheter à Stanstead : village frontalier, patrimoine et sud du Memphrémagog, distinct de Magog. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-cookshire-eaton.html": ("Vendre ou acheter à Cookshire-Eaton : quoi savoir | CDF", "Vendre ou acheter à Cookshire-Eaton : terrains, Sawyerville, route 108. Guide Chiasson de Francesco."),
    "article-vendre-acheter-ayers-cliff.html": ("Vendre ou acheter à Ayer's Cliff : quoi savoir | CDF", "Vendre ou acheter à Ayer's Cliff, au lac Massawippi : village, rives et fosses, à distinguer de North Hatley. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-austin.html": ("Vendre ou acheter à Austin : quoi savoir | CDF", "Vendre ou acheter à Austin, entre Magog, Eastman et Orford : chalets, rangs et accès à l'eau à vérifier. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-richmond.html": ("Vendre ou acheter à Richmond : quoi savoir | CDF", "Vendre ou acheter à Richmond, sur la rivière Saint-François : petite ville de vallée, maisons et plex locaux. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-compton.html": ("Vendre ou acheter à Compton : quoi savoir | CDF", "Vendre ou acheter à Compton : village, rangs et fermettes, avec puits ou fosse selon le lot. Marché rural de l'équipe Chiasson De Francesco, en Estrie."),
    "article-vendre-acheter-waterville.html": ("Vendre ou acheter à Waterville : quoi savoir | CDF", "Vendre ou acheter à Waterville, entre Sherbrooke et Coaticook : fosse ou égouts selon la rue, marché mince. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-hatley.html": ("Vendre ou acheter à Hatley : quoi savoir | CDF", "Vendre ou acheter à Hatley, canton rural près du Massawippi : plus de terrain, ce n'est pas North Hatley. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-mont-bellevue.html": ("Vendre ou acheter à Mont-Bellevue : quoi savoir | CDF", "Vendre ou acheter à Mont-Bellevue (Sherbrooke) : unifamiliales près du parc du mont, pas un marché de condos. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-brompton.html": ("Vendre ou acheter à Brompton : quoi savoir | CDF", "Vendre ou acheter à Brompton, arrondissement de Sherbrooke dans la vallée de la Saint-François : maisons et plex. Guide de l'équipe Chiasson De Francesco."),
    "article-vendre-acheter-val-des-sources.html": ("Vendre ou acheter à Val-des-Sources : quoi savoir | CDF", "Vendre ou acheter à Val-des-Sources (Asbestos) : Estrie, MRC des Sources. Guide Chiasson de Francesco."),
    "article-vendre-acheter-lac-megantic.html": ("Vendre ou acheter à Lac-Mégantic : quoi savoir | CDF", "Vendre ou acheter à Lac-Mégantic : maison en ville ou chalet au lac, deux marchés du Granit. L'équipe Chiasson De Francesco compare des ventes locales."),
}

REGION_META = {
    "bromont": ("Courtier immobilier à Bromont | Chiasson De Francesco", "Acheter ou vendre à Bromont : ski, vélo et maisons de village. L'équipe Chiasson de Francesco vous accompagne en Estrie."),
    "coaticook": ("Courtier immobilier à Coaticook | Chiasson De Francesco", "Acheter ou vendre à Coaticook : ville de services, gorge et campagne en Estrie. Équipe Chiasson de Francesco, RE/MAX."),
    "compton": ("Courtier immobilier à Compton | CDF", "Maisons et fermettes à Compton, en Estrie. L'équipe Chiasson de Francesco vous accompagne pour acheter ou vendre."),
    "cookshire-eaton": ("Courtier à Cookshire-Eaton | terrains et maisons | CDF", "Propriétés et terrains à Cookshire-Eaton et Sawyerville. Courtiers Chiasson de Francesco pour un achat ou une vente en Estrie."),
    "danville": ("Courtier immobilier à Danville | CDF", "Acheter ou vendre à Danville, Estrie. Accompagnement par l'équipe Chiasson de Francesco, RE/MAX D'ABORD."),
    "eastman": ("Courtier immobilier à Eastman | près d'Orford | CDF", "Maisons et chalets à Eastman, près d'Orford et Magog. L'équipe Chiasson de Francesco vous accompagne en Estrie."),
    "lac-aylmer": ("Courtier immobilier au lac Aylmer | Équipe Chiasson De Francesco", "Courtier immobilier au lac Aylmer : chalets et bord de lac à Stratford et à Weedon, distincts du Memphrémagog. Équipe Chiasson De Francesco."),
    "lac-brome": ("Courtier à Lac-Brome et Knowlton | CDF", "Maisons et bord de lac à Lac-Brome (Knowlton). L'équipe Chiasson de Francesco vous accompagne."),
    "lac-massawippi": ("Courtier immobilier au lac Massawippi | Chiasson De Francesco", "Courtier immobilier au lac Massawippi : North Hatley, Ayer's Cliff, rives et villages autour du lac. Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "lac-megantic": ("Courtier immobilier au lac Mégantic | CDF", "Acheter ou vendre une propriété à Lac-Mégantic et au lac. Équipe Chiasson de Francesco, Estrie."),
    "lac-memphremagog": ("Courtier immobilier au lac Memphrémagog | Chiasson De Francesco", "Courtier immobilier au lac Memphrémagog : Magog, Georgeville et les rives d'Orford, en Estrie. Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "magog": ("Courtier immobilier à Magog, maisons et bord de lac, CDF", "Acheter ou vendre à Magog, porte d'entrée du lac Memphrémagog. Maisons, condos et chalets avec Chiasson de Francesco."),
    "north-hatley": ("Courtier immobilier à North Hatley | CDF", "Acheter ou vendre à North Hatley et au lac Massawippi. L'équipe Chiasson de Francesco, courtiers RE/MAX en Estrie."),
    "orford": ("Courtier immobilier à Orford, maisons et chalets, CDF", "Maisons et chalets à Orford, au pied du mont et du parc national. Équipe Chiasson de Francesco en Estrie."),
    "richmond": ("Courtier immobilier à Richmond | rivière Saint-François | CDF", "Acheter ou vendre à Richmond, sur la rivière Saint-François. Courtiers Chiasson de Francesco, RE/MAX."),
    "sherbrooke": ("Courtier immobilier à Sherbrooke | Équipe Chiasson De Francesco", "Courtier immobilier à Sherbrooke : Fleurimont, les Nations, Lennoxville et l'ouest de la ville. Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "stanstead": ("Courtier immobilier à Stanstead | frontière | CDF", "Propriétés à Stanstead, près du lac Memphrémagog et de la frontière. Équipe Chiasson de Francesco."),
    "sutton": ("Courtier immobilier à Sutton | montagne | CDF", "Acheter ou vendre à Sutton, village de montagne en Estrie. Ski, arts et maisons : équipe Chiasson de Francesco."),
    "val-des-sources": ("Courtier à Val-des-Sources | CDF", "Maisons à Val-des-Sources (Asbestos). Courtiers Chiasson de Francesco pour un achat ou une vente en Estrie."),
    "weedon": ("Courtier immobilier à Weedon | Estrie | CDF", "Acheter ou vendre à Weedon, Estrie, près du lac Aylmer. Accompagnement Chiasson de Francesco, RE/MAX."),
    "windsor": ("Courtier immobilier à Windsor | Estrie | CDF", "Propriétés à Windsor, Estrie, sur la Saint-François. L'équipe Chiasson de Francesco vous accompagne."),
    "lennoxville": ("Courtier immobilier à Lennoxville (Sherbrooke), CDF", "Acheter ou vendre à Lennoxville (Sherbrooke) : village universitaire, unifamiliales et multiplex. Équipe Chiasson de Francesco."),
    "fleurimont": ("Courtier immobilier à Fleurimont | Sherbrooke | CDF", "Maisons à Fleurimont, Sherbrooke : quartiers familiaux, bungalows et accès hôpital. Courtiers Chiasson de Francesco."),
    "rock-forest": ("Courtier immobilier à Rock Forest | Équipe Chiasson De Francesco", "Courtier immobilier à Rock Forest, Saint-Élie et Deauville : marché du secteur 4 de l'APCIQ et taxe de bienvenue de Sherbrooke. Équipe Chiasson De Francesco."),
    "les-nations": ("Courtier immobilier aux Nations (Sherbrooke), CDF", "Condos, plex et centre-ville aux Nations, Sherbrooke. Acheter ou vendre avec l'équipe Chiasson de Francesco, RE/MAX."),
    "brompton": ("Courtier immobilier à Brompton | Sherbrooke | CDF", "Maisons à Brompton (Sherbrooke), vallée de la Saint-François. Acheter ou vendre avec Chiasson de Francesco."),
    "mont-bellevue": ("Courtier Mont-Bellevue Sherbrooke | CDF", "Unifamiliales et rues résidentielles à Mont-Bellevue, Sherbrooke. Équipe Chiasson de Francesco, RE/MAX D'ABORD."),
    "ayers-cliff": ("Courtier immobilier à Ayer's Cliff | lac Massawippi | CDF", "Maisons et bord de lac à Ayer's Cliff, Estrie. L'équipe Chiasson de Francesco vous accompagne au Massawippi."),
    "austin": ("Courtier immobilier à Austin | près d'Orford | CDF", "Maisons et chalets à Austin, Estrie, entre Magog et le mont Orford. Équipe Chiasson de Francesco."),
    "waterville": ("Courtier immobilier à Waterville | Estrie | CDF", "Acheter ou vendre à Waterville, entre Sherbrooke et Coaticook. Courtiers Chiasson de Francesco."),
    "hatley": ("Courtier immobilier à Hatley | Cantons-de-l'Est | CDF", "Propriétés à Hatley, près de North Hatley et du Massawippi. Équipe Chiasson de Francesco, Estrie."),
    "milan": ("Courtier immobilier à Milan | Estrie | CDF", "Acheter ou vendre à Milan, Estrie (MRC du Granit). L'équipe Chiasson de Francesco y inscrit aussi des propriétés."),
    "saint-isidore-de-clifton": ("Courtier immobilier à Saint-Isidore-de-Clifton | CDF", "Fermettes et rangs à Saint-Isidore-de-Clifton, Estrie. L'équipe Chiasson de Francesco y accompagne achat et vente."),
    "jacques-cartier": ("Courtier immobilier à Jacques-Cartier | CDF", "Courtier immobilier à Jacques-Cartier, RE/MAX D'ABORD. Jacques-Cartier est un secteur de l'arrondissement des Nations, pas un arrondissement à lui seul."),
    "ascot-corner": ("Courtier immobilier à Ascot Corner | Équipe Chiasson De Francesco", "Courtier immobilier à Ascot Corner : vendre ou acheter une maison, eau et égout à l'adresse, taxe de bienvenue à 3 % au-delà de 500 000 $. RE/MAX D'ABORD."),
    "east-angus": ("Courtier immobilier à East Angus | Équipe Chiasson De Francesco", "Courtier immobilier à East Angus : prix médian publié par Centris, terrains contaminés, fosses septiques, plex. Vendre ou acheter avec RE/MAX D'ABORD."),
    "saint-denis-de-brompton": ("Courtier immobilier à Saint-Denis-de-Brompton | Équipe Chiasson", "Courtier immobilier à Saint-Denis-de-Brompton : moratoire sur l'égout (règlement 739), projet d'égout et d'aqueduc, lacs. Quoi vérifier avant d'offrir."),
    "brompton-rock-forest-saint-elie-deauville": ("Courtier immobilier à l'ouest de Sherbrooke | CDF", "Courtier immobilier dans l'arrondissement Brompton–Rock Forest–Saint-Élie–Deauville, à l'ouest de Sherbrooke. L'Équipe Chiasson De Francesco."),
    "deauville": ("Courtier immobilier à Deauville (Sherbrooke) | CDF", "Courtier immobilier à Deauville, secteur de Sherbrooke au bord du lac Magog. Achat et vente avec l'Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "saint-elie": ("Courtier immobilier à Saint-Élie (Sherbrooke) | CDF", "Courtier immobilier à Saint-Élie, secteur de Sherbrooke, en Estrie. Achat et vente de maisons avec l'Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "sainte-catherine-de-hatley": ("Courtier immobilier à Sainte-Catherine-de-Hatley | CDF", "Courtier immobilier à Sainte-Catherine-de-Hatley, dans la MRC de Memphrémagog, entre le lac Massawippi et le lac Magog. Équipe Chiasson De Francesco."),
    "stoke": ("Courtier immobilier à Stoke | Équipe Chiasson De Francesco", "Courtier immobilier à Stoke, municipalité du Val-Saint-François voisine de Sherbrooke. Achat et vente avec l'Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "valcourt": ("Courtier immobilier à Valcourt | CDF", "Courtier immobilier à Valcourt, ville de la MRC du Val-Saint-François, en Estrie. Achat et vente avec l'Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
    "vieux-nord": ("Courtier immobilier dans le Vieux-Nord de Sherbrooke | CDF", "Courtier immobilier dans le Vieux-Nord, quartier patrimonial de Sherbrooke. Maisons et plex avec l'Équipe Chiasson De Francesco, RE/MAX D'ABORD."),
}

LISTING_OFFERS = {
    "25365838": {"price": "1300", "availability": "https://schema.org/InStock", "unitCode": "MON", "name": "Condo à louer : 31, Rue King O., app. 304, Sherbrooke"},
    "26831137": {"price": "234900", "availability": "https://schema.org/InStock", "name": "Maison à vendre : 505, Chemin de la Yard, Milan"},
    "23954624": {"price": "949900", "availability": "https://schema.org/InStock", "name": "Fermette à vendre : 251, 9e Rang, Saint-Isidore-de-Clifton"},
    "10043722": {"price": "100000", "availability": "https://schema.org/InStock", "name": "Fonds de commerce à vendre : 182, Rue Wellington N., Sherbrooke"},
    "13807137": {"price": "425000", "availability": "https://schema.org/InStock", "name": "Co-propriété à vendre : 760, Av. Honoré-Mercier, Québec"},
    "20828105": {"price": "650000", "availability": "https://schema.org/InStock", "name": "Bâtisse commerciale à vendre : 800, Rue Tessier, Sherbrooke"},
    "17958008": {"price": "1475000", "availability": "https://schema.org/InStock", "name": "Co-propriété commerciale à vendre : 1111, Rue Saint-Urbain, Montréal"},
    "27084256": {"price": "54000", "availability": "https://schema.org/InStock", "name": "Terrain à vendre : Boul. des Chasseurs, Saint-Alexis-des-Monts"},
    "11185705": {"price": "1275000", "availability": "https://schema.org/InStock", "name": "Terrain à vendre : Route 108, Cookshire-Eaton"},
}

ARTICLES = {
    "article-previsions-2026.html": ("2026-01-05", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-eviter-les-pieges.html": ("2025-11-15", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-frais-caches.html": ("2025-10-30", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-investir-sherbrooke.html": ("2025-11-28", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-home-staging.html": ("2025-12-12", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-courtier-ou-vente-libre.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-evaluation-marchande-estrie.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-delai-vente-estrie.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-offre-achat-quebec.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-bord-de-lac-estrie.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-condo-sherbrooke.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-premiere-maison-estrie.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-zonage-commercial-sherbrooke.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-inspection-maison-estrie.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-condo-sherbrooke.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-navette-sherbrooke.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-terrain-estrie.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-hiver-estrie.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-notaire-immobilier-quebec.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-droits-mutation-sherbrooke.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-contre-offre-quebec.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-credit-impot-taxe-de-bienvenue.html": ("2026-11-01", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-declaration-vendeur.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-pyrrhotite-estrie.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-schl-premier-acheteur.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-magog-ou-sherbrooke.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-bromont-ou-sutton.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-plex-sherbrooke.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-prix-affiche-vs-vente.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-copropriete-documents-quebec.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-location-courte-duree-estrie.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-photos-mise-en-marche.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-documents-vente-maison.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-documents-vente-terrain.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-documents-vente-plex.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-sherbrooke.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-magog.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-bromont.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-orford.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-north-hatley.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-coaticook.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-sutton.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-lac-brome.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-lennoxville.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-fleurimont.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-les-nations.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-rock-forest.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-eastman.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-windsor.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-stanstead.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-cookshire-eaton.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-ayers-cliff.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-austin.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-richmond.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-compton.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-waterville.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-hatley.html": ("2026-08-18", "Marco De Francesco", "marco.html"),
    "article-vendre-acheter-mont-bellevue.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-brompton.html": ("2026-08-18", "Jade Sirois", "jade.html"),
    "article-vendre-acheter-val-des-sources.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-vendre-acheter-lac-megantic.html": ("2026-08-18", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-acheteur-fetes-janvier-preparer-achat-2027.html": ("2026-11-27", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "article-taxes-municipales-2027-pourquoi-villes-taxent.html": ("2026-11-27", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "guide-acheteur-estrie.html": ("2026-12-12", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
    "guide-vendeur-estrie.html": ("2026-12-12", "Pierre-Olivier Chiasson", "pierre-olivier.html"),
}

BROKERS = {
    "pierre-olivier.html": {
        "name": "Pierre-Olivier Chiasson",
        "job": "Courtier immobilier résidentiel et commercial",
        "tel": "+1-819-919-4631",
        "email": "p-o.chiasson@remax-quebec.com",
        "image": f"{BASE}/src/assets/pierre-olivier-chiasson.webp",
        "languages": "fr-CA",
        "alumniOf": "Université de Sherbrooke",
        "sameAs": [
            "https://www.remax-quebec.com/fr/courtiers-immobiliers/p-o.chiasson",
            "https://www.realtor.ca/courtier-immobilier/2110096/pierre-olivier-chiasson-157-boul-jacques-cartier-s-sherbrooke-quebec-j1j2z4",
        ],
    },
    "marco.html": {
        "name": "Marco De Francesco",
        "job": "Courtier immobilier résidentiel et commercial",
        "tel": "+1-819-562-0656",
        "email": "marco.defrancesco@remax-quebec.com",
        "image": f"{BASE}/src/assets/marco-de-francesco.webp",
        "languages": ["fr-CA", "en-CA"],
        "sameAs": [
            "https://www.remax-quebec.com/fr/courtiers-immobiliers/marco.defrancesco",
            "https://www.linkedin.com/in/marcodefrancesco",
        ],
    },
    "jade.html": {
        "name": "Jade Sirois",
        "job": "Courtière immobilière résidentielle",
        "tel": "+1-819-434-2652",
        "email": "jade.sirois@remax-quebec.com",
        "image": f"{BASE}/src/assets/images/jade-sirois.webp",
        "languages": None,
        "sameAs": [
            "https://www.remax-quebec.com/fr/courtiers-immobiliers/jade.sirois",
            "https://www.centris.ca/fr/courtier-immobilier~jade-sirois~re-max-d-abord-inc./j8023",
        ],
    },
}

SOLD_PATHS = {
    "prop-16-rue-lisee-cookshire-eaton-16447016.html",
    "prop-251-rue-main-o-coaticook-10326178.html",
    "prop-31-rue-king-o-app-305-sherbrooke-10701075.html",
    "ca/qc/cookshire-eaton/sawyerville/16-rue-lisee/index.html",
    "ca/qc/coaticook/centre/251-rue-main-o/index.html",
    "ca/qc/sherbrooke/les-nations/31-rue-king-o-app-305/index.html",
}


def html_files() -> list[Path]:
    files = []
    for path in ROOT.rglob("*.html"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name.startswith("google") and path.name.endswith(".html"):
            continue
        files.append(path)
    return files


def rel_posix(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def page_url(path: Path) -> str:
    rel = rel_posix(path)
    if rel == "index.html":
        return f"{BASE}/"
    if rel.endswith("/index.html"):
        return f"{BASE}/{rel[:-10]}"
    return f"{BASE}/{rel}"


def is_redirect_stub(text: str) -> bool:
    return "window.location.replace" in text and "<body" in text and text.count("<p>") <= 2


def replace_gtag(text: str) -> str:
    if is_redirect_stub(text) or "noindex" in text and "window.location.replace" in text:
        return text
    if GTAG_BLOCK.search(text):
        text = GTAG_BLOCK.sub("\n" + GA_SNIPPET, text, count=1)
    elif f"gtag/js?id={GA_MEASUREMENT}" not in text:
        if "<head>" in text:
            text = text.replace("<head>", "<head>\n" + GA_SNIPPET, 1)
        elif "<head " in text:
            text = re.sub(r"<head[^>]*>", lambda m: m.group(0) + "\n" + GA_SNIPPET, text, count=1)
    # collapse accidental double GA
    if text.count("/src/assets/js/ga.js") > 1:
        first = True

        def keep_first(match: re.Match) -> str:
            nonlocal first
            if first:
                first = False
                return match.group(0)
            return ""

        text = re.sub(
            r'\s*<script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-VBQPR5ZNV0"></script>\s*<script src="/src/assets/js/ga\.js"></script>',
            keep_first,
            text,
        )
    return text


def ensure_consent_pixel(text: str) -> str:
    """Inclut le bandeau de témoins. Le pixel Meta ne part qu'après accord, dans ce script."""
    if "consent-pixel.js" in text:
        return text
    if 'src="/src/assets/js/ga.js"' in text:
        return text.replace(
            '<script src="/src/assets/js/ga.js"></script>',
            '<script src="/src/assets/js/ga.js"></script>\n' + CONSENT_PIXEL_TAG,
            1,
        )
    if re.search(r"</head>", text, flags=re.I):
        return re.sub(r"</head>", "  " + CONSENT_PIXEL_TAG + "\n</head>", text, count=1, flags=re.I)
    return text


DESC_TAG_RE = re.compile(
    r"""<meta\b[^>]*\bname\s*=\s*["']description["'][^>]*>""",
    re.I,
)


def _meta_attr(tag: str, attr: str) -> str:
    match = re.search(rf'\b{attr}\s*=\s*"([^"]*)"', tag, flags=re.I)
    if match:
        return match.group(1)
    match = re.search(rf"\b{attr}\s*=\s*'([^']*)'", tag, flags=re.I)
    return match.group(1) if match else ""


def descriptions(text: str) -> list[str]:
    """Read description meta tags whether `name` or `content` comes first."""
    return [_meta_attr(tag, "content") for tag in DESC_TAG_RE.findall(text)]


def pick_description(existing: list[str], fallback: str) -> str:
    specific = [d for d in existing if d and not d.startswith(GENERIC_PREFIX)]
    if specific:
        return specific[-1]
    if existing:
        return existing[-1]
    return fallback


def set_or_insert_meta(text: str, title: str | None, desc: str | None, canonical: str, og_image: str | None = None) -> str:
    if title:
        if re.search(r"<title>[^<]*</title>", text, flags=re.I):
            text = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", text, count=1, flags=re.I)
        else:
            text = text.replace("</head>", f"  <title>{title}</title>\n</head>", 1)

    found = descriptions(text)
    chosen = desc or pick_description(found, title or "Chiasson De Francesco")
    # remove all description tags then insert one after viewport or title
    text = DESC_TAG_RE.sub("", text)
    desc_tag = f'\n  <meta name="description" content="{chosen}">'
    if re.search(r'<meta name="viewport"[^>]*>', text, flags=re.I):
        text = re.sub(r'(<meta name="viewport"[^>]*>)', r"\1" + desc_tag, text, count=1, flags=re.I)
    elif "</title>" in text.lower():
        text = re.sub(r"(</title>)", r"\1" + desc_tag, text, count=1, flags=re.I)

    if title:
        text = re.sub(r'<meta property="og:title" content="[^"]*"\s*/?>', f'<meta property="og:title" content="{title}">', text, count=1)
        text = re.sub(r'<meta name="twitter:title" content="[^"]*"\s*/?>', f'<meta name="twitter:title" content="{title}">', text, count=1)
    text = re.sub(
        r'<meta property="og:description" content="[^"]*"\s*/?>',
        f'<meta property="og:description" content="{chosen}">',
        text,
        count=1,
    )
    if og_image:
        if re.search(r'<meta property="og:image"', text):
            text = re.sub(r'<meta property="og:image" content="[^"]*"\s*/?>', f'<meta property="og:image" content="{og_image}">', text, count=1)
        else:
            text = text.replace("</head>", f'  <meta property="og:image" content="{og_image}">\n</head>', 1)
    return text


def _meta_content(text: str, key: str) -> str:
    patterns = [
        rf'<meta[^>]*?(?:property|name)="{re.escape(key)}"[^>]*?content="([^"]*)"',
        rf'<meta[^>]*?content="([^"]*)"[^>]*?(?:property|name)="{re.escape(key)}"',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.I)
        if match:
            return match.group(1).strip()
    return ""


def ensure_social_meta(text: str, og_type: str = "website") -> str:
    """Add missing Open Graph and X/Twitter tags without duplicating existing ones."""
    if "</head>" not in text.lower():
        return text
    title = _meta_content(text, "og:title")
    if not title:
        match = re.search(r"<title>([^<]+)</title>", text, flags=re.I)
        title = match.group(1).strip() if match else ""
    description = _meta_content(text, "og:description") or _meta_content(text, "description")
    image = _meta_content(text, "og:image") or f"{BASE}/src/assets/images/chiassondefrancescoteam.jpg"
    tags: list[str] = []
    if not re.search(r'["\']og:type["\']', text, flags=re.I):
        tags.append(f'<meta property="og:type" content="{og_type}">')
    if not re.search(r'["\']og:site_name["\']', text, flags=re.I):
        tags.append('<meta property="og:site_name" content="Équipe Chiasson De Francesco">')
    if not re.search(r'["\']twitter:card["\']', text, flags=re.I):
        tags.append('<meta name="twitter:card" content="summary_large_image">')
    if title and not re.search(r'["\']twitter:title["\']', text, flags=re.I):
        tags.append(f'<meta name="twitter:title" content="{title}">')
    if description and not re.search(r'["\']twitter:description["\']', text, flags=re.I):
        tags.append(f'<meta name="twitter:description" content="{description}">')
    if image and not re.search(r'["\']twitter:image["\']', text, flags=re.I):
        tags.append(f'<meta name="twitter:image" content="{image}">')
    if not tags:
        return text
    block = "\n  " + "\n  ".join(tags) + "\n"
    return re.sub(r"</head>", block + "</head>", text, count=1, flags=re.I)


def strip_json_ld(text: str) -> str:
    return re.sub(r'\s*<script type="application/ld\+json">[\s\S]*?</script>', "", text)


def inject_json_ld(text: str, payload: dict | list) -> str:
    block = json.dumps(payload, ensure_ascii=False, indent=2)
    script = f'\n<script type="application/ld+json">\n{block}\n</script>\n'
    if "</head>" in text:
        return text.replace("</head>", script + "</head>", 1)
    return text + script


def listing_json_ld(listing: dict, offer: dict, desc: str) -> dict:
    canonical = f"{BASE}/{listing['country']}/{listing['province']}/{listing['city']}/{listing['sector']}/{listing['street']}/"
    city = listing["city"].replace("-", " ").title()
    title = listing.get("title") or ""
    if " : " in title:
        street = title.split(" : ", 1)[0].strip()
    elif "\u2014" in title:
        street = title.split("\u2014", 1)[0].strip()
    else:
        street = title.split(",")[0].strip()
    offer_node = {
        "@type": "Offer",
        "price": offer["price"],
        "priceCurrency": "CAD",
        "availability": offer["availability"],
        "url": canonical,
    }
    if offer.get("unitCode"):
        offer_node["priceSpecification"] = {
            "@type": "UnitPriceSpecification",
            "price": offer["price"],
            "priceCurrency": "CAD",
            "unitCode": offer["unitCode"],
        }
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "RealEstateListing",
                "name": offer["name"].replace("\u2014", ", ").replace("\u2013", ", "),
                "description": desc,
                "url": canonical,
                "image": f"{BASE}/src/assets/images/proprietes/{listing['uls']}/og-share.jpg",
                "identifier": listing["uls"],
                "about": {
                    "@type": "Place",
                    "name": street,
                    "address": {
                        "@type": "PostalAddress",
                        "streetAddress": street,
                        "addressLocality": city,
                        "addressRegion": "QC",
                        "addressCountry": "CA",
                    },
                },
                "offers": offer_node,
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Propriétés", "item": f"{BASE}/proprietes.html"},
                    {"@type": "ListItem", "position": 3, "name": offer["name"], "item": canonical},
                ],
            },
        ],
    }


def person_json_ld(rel: str, broker: dict) -> dict:
    node = {
        "@context": "https://schema.org",
        "@type": ["Person", "RealEstateAgent"],
        "@id": f"{BASE}/{rel}#person",
        "name": broker["name"],
        "jobTitle": broker["job"],
        "url": f"{BASE}/{rel}",
        "image": broker["image"],
        "telephone": broker["tel"],
        "worksFor": {
            "@type": ["RealEstateAgent", "LocalBusiness"],
            "@id": f"{BASE}/#organization",
            "name": "Équipe Chiasson De Francesco",
            "url": f"{BASE}/",
            "image": f"{BASE}/src/assets/images/chiassondefrancescoteam.jpg",
            "logo": {
                "@type": "ImageObject",
                "url": f"{BASE}/src/assets/logo.png",
                "width": 908,
                "height": 244,
            },
            "telephone": "+1-819-919-4631",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "157 boul. Jacques-Cartier Sud",
                "addressLocality": "Sherbrooke",
                "addressRegion": "QC",
                "postalCode": "J1J 2Z4",
                "addressCountry": "CA",
            },
            "sameAs": [
                "https://www.facebook.com/equipechiassondefrancesco",
                "https://www.instagram.com/equipechiassondefrancesco",
            ],
            "description": "Équipe de courtiers immobiliers résidentiels et commerciaux à Sherbrooke et en Estrie, affiliée à RE/MAX D'ABORD",
            "knowsAbout": [
                "courtage immobilier résidentiel",
                "vente de maison",
                "achat de propriété",
                "plex et immeubles à revenus",
                "évaluation de propriété",
            ],
        },
        "memberOf": {
            "@type": "Organization",
            "name": "RE/MAX D'ABORD, agence immobilière",
            "url": "https://remax-dabord.com/",
        },
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "157 boul. Jacques-Cartier Sud",
            "addressLocality": "Sherbrooke",
            "addressRegion": "QC",
            "postalCode": "J1J 2Z4",
            "addressCountry": "CA",
        },
        "areaServed": [
            {"@type": "City", "name": "Sherbrooke"},
            {"@type": "AdministrativeArea", "name": "Estrie"},
        ],
    }
    if broker.get("email"):
        node["email"] = broker["email"]
    if broker.get("languages"):
        node["knowsLanguage"] = broker["languages"]
    if broker.get("alumniOf"):
        node["alumniOf"] = {"@type": "CollegeOrUniversity", "name": broker["alumniOf"]}
    if broker.get("sameAs"):
        node["sameAs"] = broker["sameAs"]
    return node


def article_json_ld(rel: str, title: str, desc: str, published: str, author: str, author_page: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": desc,
        "inLanguage": "fr-CA",
        "datePublished": published,
        "dateModified": published,
        "author": {
            "@type": "Person",
            "name": author,
            "jobTitle": {
                "Pierre-Olivier Chiasson": "Courtier immobilier résidentiel et commercial",
                "Marco De Francesco": "Courtier immobilier résidentiel et commercial",
                "Jade Sirois": "Courtière immobilière résidentielle",
            }.get(author, "Courtier immobilier"),
            "url": f"{BASE}/{author_page}",
        },
        "publisher": {
            "@id": f"{BASE}/#organization",
            "@type": ["RealEstateAgent", "LocalBusiness"],
            "name": "Équipe Chiasson De Francesco",
            "url": BASE + "/",
            "telephone": "+1-819-919-4631",
            "logo": {"@type": "ImageObject", "url": f"{BASE}/src/assets/logo.png"},
            "parentOrganization": {
                "@type": "Organization",
                "name": "RE/MAX D'ABORD, agence immobilière",
            },
            "areaServed": [
                {"@type": "City", "name": "Sherbrooke"},
                {"@type": "AdministrativeArea", "name": "Estrie"},
            ],
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{BASE}/{rel}"},
        "image": f"{BASE}/src/assets/pierre-olivier-chiasson.webp",
    }


def fix_root_asset_paths(path: Path, text: str) -> str:
    rel = rel_posix(path)
    depth = rel.count("/")
    if depth != 0:
        return text
    # Root HTML files must not use ../src
    text = text.replace('src="../src/', 'src="/src/')
    text = text.replace('href="../src/', 'href="/src/')
    text = text.replace('src="./src/', 'src="/src/')
    text = text.replace('href="./src/', 'href="/src/')
    return text


def organization_agent_node(area_name: str, area_type: str = "City") -> dict:
    """RealEstateAgent node aligned with the homepage organization JSON-LD."""
    return {
        "@type": ["RealEstateAgent", "LocalBusiness"],
        "@id": f"{BASE}/#organization",
        "name": "Équipe Chiasson De Francesco",
        "url": f"{BASE}/",
        "telephone": "+1-819-919-4631",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "157 boul. Jacques-Cartier Sud",
            "addressLocality": "Sherbrooke",
            "addressRegion": "QC",
            "postalCode": "J1J 2Z4",
            "addressCountry": "CA",
        },
        "logo": {
            "@type": "ImageObject",
            "url": f"{BASE}/src/assets/logo.png",
            "width": 908,
            "height": 244,
        },
        "sameAs": list(ORG_SAME_AS),
        "areaServed": {"@type": area_type, "name": area_name},
    }


def region_area_for_slug(slug: str, fallback_name: str = "") -> tuple[str, str]:
    if slug in REGION_AREA:
        return REGION_AREA[slug]
    name = fallback_name.strip() or slug.replace("-", " ").title()
    return name, "City"


def _is_agent_node(node: object) -> bool:
    if not isinstance(node, dict):
        return False
    types = node.get("@type")
    if isinstance(types, list):
        return "RealEstateAgent" in types
    return types == "RealEstateAgent"


def _agent_needs_update(node: dict, area_name: str, area_type: str) -> bool:
    expected = organization_agent_node(area_name, area_type)
    for key in ("name", "url", "telephone", "address", "logo", "sameAs"):
        if node.get(key) in (None, "", [], {}):
            return True
    area = node.get("areaServed")
    return area != expected["areaServed"]


def _complete_agent_node(node: dict, area_name: str, area_type: str) -> dict:
    filled = organization_agent_node(area_name, area_type)
    for key, value in filled.items():
        current = node.get(key)
        if current in (None, "", [], {}):
            node[key] = value
    if not node.get("sameAs"):
        node["sameAs"] = list(ORG_SAME_AS)
    node["areaServed"] = {"@type": area_type, "name": area_name}
    return node


def _graph_nodes(payload: object) -> list:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and isinstance(payload.get("@graph"), list):
        return payload["@graph"]
    if isinstance(payload, dict):
        return [payload]
    return []


def _payload_agent_complete(payload: object, area_name: str, area_type: str) -> bool:
    agents = [node for node in _graph_nodes(payload) if _is_agent_node(node)]
    return bool(agents) and all(not _agent_needs_update(node, area_name, area_type) for node in agents)


def _ensure_agent_in_payload(payload: object, area_name: str, area_type: str) -> object:
    if isinstance(payload, list):
        if any(_is_agent_node(item) for item in payload):
            return [
                _complete_agent_node(item, area_name, area_type) if _is_agent_node(item) else item
                for item in payload
            ]
        payload.append(organization_agent_node(area_name, area_type))
        return payload
    if not isinstance(payload, dict):
        return payload
    graph = payload.get("@graph")
    if isinstance(graph, list):
        found = False
        for item in graph:
            if _is_agent_node(item):
                _complete_agent_node(item, area_name, area_type)
                found = True
        if not found:
            graph.append(organization_agent_node(area_name, area_type))
        return payload
    if _is_agent_node(payload):
        return _complete_agent_node(payload, area_name, area_type)
    return payload


def _insert_graph_node(raw: str, node: dict) -> str:
    """Append a node to an existing @graph without reformatting the rest."""
    indent_match = re.search(r'\n([ \t]+)"@type"', raw)
    indent = indent_match.group(1) if indent_match else "    "
    dumped = json.dumps(node, ensure_ascii=False, indent=2)
    dumped_indented = "\n".join((indent + line if line else line) for line in dumped.splitlines())
    stripped = raw.rstrip()
    brace = stripped.rfind("}")
    bracket = stripped.rfind("]", 0, brace)
    if bracket < 0:
        raise ValueError("JSON-LD @graph closing bracket not found")
    before = stripped[:bracket].rstrip()
    line_start = stripped.rfind("\n", 0, bracket) + 1
    closing_indent = stripped[line_start:bracket]
    if closing_indent.strip():
        closing_indent = indent[:-2] if len(indent) >= 2 else ""
    after = stripped[bracket:]
    if not before.endswith(","):
        before += ","
    inserted = before + "\n" + dumped_indented + "\n" + closing_indent + after
    if raw.endswith("\n") and not inserted.endswith("\n"):
        inserted += "\n"
    json.loads(inserted)
    return inserted


def ensure_region_agent_json_ld(text: str, slug: str, fallback_name: str = "") -> str:
    """Add or complete RealEstateAgent JSON-LD on a region page."""
    area_name, area_type = region_area_for_slug(slug, fallback_name)

    def replace(match: re.Match[str]) -> str:
        raw = match.group(2)
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            return match.group(0)
        if _payload_agent_complete(payload, area_name, area_type):
            return match.group(0)
        agents = [node for node in _graph_nodes(payload) if _is_agent_node(node)]
        if not agents and isinstance(payload, dict) and isinstance(payload.get("@graph"), list):
            inserted = _insert_graph_node(raw, organization_agent_node(area_name, area_type))
            return f"{match.group(1)}{inserted}{match.group(3)}"
        updated = _ensure_agent_in_payload(payload, area_name, area_type)
        dumped = json.dumps(updated, ensure_ascii=False, indent=2)
        return f"{match.group(1)}\n{dumped}\n{match.group(3)}"

    if LD_SCRIPT_RE.search(text):
        return LD_SCRIPT_RE.sub(replace, text)
    return text


def ensure_agence_same_as(text: str) -> str:
    """Fill an empty organization sameAs on the Sherbrooke agency page."""

    def replace(match: re.Match[str]) -> str:
        raw = match.group(2)
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            return match.group(0)

        agents = [node for node in _graph_nodes(payload) if _is_agent_node(node)]
        if agents and all(node.get("sameAs") for node in agents):
            return match.group(0)

        def fill(node: object) -> None:
            if _is_agent_node(node) and not node.get("sameAs"):
                node["sameAs"] = list(ORG_SAME_AS)

        if isinstance(payload, dict) and isinstance(payload.get("@graph"), list):
            for item in payload["@graph"]:
                fill(item)
        else:
            fill(payload)
        dumped = json.dumps(payload, ensure_ascii=False, indent=2)
        return f"{match.group(1)}\n{dumped}\n{match.group(3)}"

    return LD_SCRIPT_RE.sub(replace, text)


def region_webpage_graph(url: str, name: str, description: str, sector: str) -> dict:
    """WebPage + BreadcrumbList + RealEstateAgent for a sector page. No isPartOf."""
    page = {
        "@type": "WebPage",
        "@id": url + "#webpage",
        "url": url,
        "name": name,
        "inLanguage": "fr-CA",
        "about": {"@id": f"{BASE}/#organization"},
    }
    if description:
        page["description"] = description
    slug = Path(url).stem
    area_name, area_type = region_area_for_slug(slug, sector)
    return {
        "@context": "https://schema.org",
        "@graph": [
            page,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Régions desservies", "item": f"{BASE}/regions-desservies.html"},
                    {"@type": "ListItem", "position": 3, "name": sector, "item": url},
                ],
            },
            organization_agent_node(area_name, area_type),
        ],
    }


def ensure_region_indexing_tags(text: str, url: str) -> str:
    """Fill a missing canonical or Open Graph tag. Leave tags that are already present."""
    canonical_re = re.compile(r"<link\b[^>]*\brel\s*=\s*[\"']canonical[\"'][^>]*>", re.I)
    match = canonical_re.search(text)
    if not match:
        text = re.sub(r"</head>", f'  <link rel="canonical" href="{url}">\n</head>', text, count=1, flags=re.I)
    else:
        href = _meta_attr(match.group(0), "href")
        if href != url:
            new_tag = re.sub(r'\bhref\s*=\s*(["\'])[^"\']*\1', f'href="{url}"', match.group(0), count=1)
            text = text[: match.start()] + new_tag + text[match.end() :]

    def has_key(key: str) -> bool:
        return re.search(rf'(?:name|property)\s*=\s*["\']{re.escape(key)}["\']', text, flags=re.I) is not None

    title_match = re.search(r"<title>([^<]+)</title>", text, flags=re.I)
    title = title_match.group(1).strip() if title_match else ""
    found = descriptions(text)
    description = found[0] if found else ""
    tags: list[str] = []
    if title and not has_key("og:title"):
        tags.append(f'<meta property="og:title" content="{title}">')
    if description and not has_key("og:description"):
        tags.append(f'<meta property="og:description" content="{description}">')
    if not has_key("og:url"):
        tags.append(f'<meta property="og:url" content="{url}">')
    if not has_key("og:type"):
        tags.append('<meta property="og:type" content="website">')
    if not has_key("og:locale"):
        tags.append('<meta property="og:locale" content="fr_CA">')
    if tags:
        text = re.sub(r"</head>", "  " + "\n  ".join(tags) + "\n</head>", text, count=1, flags=re.I)
    return text


def process_file(path: Path, listings_by_uls: dict[str, dict]) -> None:
    rel = rel_posix(path)
    if rel.startswith("prop-") or rel in SOLD_PATHS:
        return
    text = path.read_text(encoding="utf-8")
    original = text
    if is_redirect_stub(text):
        return

    text = replace_gtag(text)
    text = ensure_consent_pixel(text)
    text = fix_root_asset_paths(path, text)

    title = desc = None
    og_image = None
    if rel in PAGE_META and PAGE_META[rel]:
        title, desc = PAGE_META[rel]
    elif rel.startswith("regions/") and rel.endswith(".html"):
        slug = Path(rel).stem
        # Keep a title or description already published on the page.
        # REGION_META only fills a missing tag, so a later run cannot drop it.
        has_title = re.search(r"<title>[^<]+</title>", text, flags=re.I)
        has_desc = bool(descriptions(text))
        if slug in REGION_META and (not has_title or not has_desc):
            fb_title, fb_desc = REGION_META[slug]
            if not has_title:
                title = fb_title
            if not has_desc:
                desc = fb_desc

    if rel == "marco.html":
        og_image = BROKERS["marco.html"]["image"]
    elif rel == "jade.html":
        og_image = BROKERS["jade.html"]["image"]
    elif rel == "pierre-olivier.html":
        og_image = BROKERS["pierre-olivier.html"]["image"]

    if rel != "index.html":
        text = set_or_insert_meta(text, title, desc, page_url(path), og_image)

    # JSON-LD (skip homepage, region pages, and rewritten FAQ pages)
    keep_ld = rel == "index.html" or "FAQPage" in text or rel.startswith("regions/")
    if not keep_ld:
        text = strip_json_ld(text)
        chosen_desc = desc or pick_description(descriptions(text), title or "")
        chosen_title = title or ""
        tm = re.search(r"<title>([^<]+)</title>", text, flags=re.I)
        if tm and not chosen_title:
            chosen_title = tm.group(1).strip()

        payload = None
        if rel in BROKERS:
            payload = person_json_ld(rel, BROKERS[rel])
        elif rel in ARTICLES:
            published, author, author_page = ARTICLES[rel]
            payload = article_json_ld(rel, chosen_title, chosen_desc, published, author, author_page)
        else:
            for listing in listings_by_uls.values():
                expected = (
                    f"{listing['country']}/{listing['province']}/{listing['city']}/"
                    f"{listing['sector']}/{listing['street']}/index.html"
                )
                if rel == expected:
                    offer = LISTING_OFFERS.get(listing["uls"])
                    if offer:
                        payload = listing_json_ld(listing, offer, chosen_desc)
                        offer_name = offer["name"].replace("\u2014", ", ").replace("\u2013", ", ")
                        page_title = f"{offer_name} | CDF"
                        if len(page_title) > 60:
                            page_title = f"{offer_name.split(':')[0].strip()} | CDF"
                        text = set_or_insert_meta(
                            text,
                            page_title,
                            chosen_desc,
                            page_url(path),
                        )
                    break
        if payload:
            text = inject_json_ld(text, payload)

    if rel == "merci.html":
        text = re.sub(r'<meta name="robots" content="index, follow[^"]*"\s*/?>', "", text, flags=re.I)
        if 'name="robots"' not in text:
            text = text.replace("</head>", '  <meta name="robots" content="noindex, nofollow">\n</head>', 1)
        if "cdfTrackLead" not in text:
            text = text.replace("</body>", '<script>window.cdfTrackLead && window.cdfTrackLead("ghl_form");</script>\n</body>', 1)

    if rel.startswith("regions/") and rel.endswith(".html"):
        text = ensure_region_indexing_tags(text, page_url(path))
        if "application/ld+json" not in text.lower():
            h1_match = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", text, flags=re.I)
            sector = re.sub(r"<[^>]+>", " ", h1_match.group(1)) if h1_match else Path(rel).stem
            sector = re.sub(r"\s+", " ", sector).strip() or Path(rel).stem
            title_match = re.search(r"<title>([^<]+)</title>", text, flags=re.I)
            page_name = title_match.group(1).strip() if title_match else sector
            found_desc = descriptions(text)
            text = inject_json_ld(
                text,
                region_webpage_graph(page_url(path), page_name, found_desc[0] if found_desc else "", sector),
            )
        text = ensure_region_agent_json_ld(text, Path(rel).stem)

    if rel == "agence-immobiliere-sherbrooke.html":
        text = ensure_agence_same_as(text)

    og_type = "article" if rel.startswith("article-") or rel in {"chalet-estrie.html", "fermette-estrie.html", "plex-sherbrooke.html", "guide-acheteur-estrie.html", "guide-vendeur-estrie.html"} else "website"
    text = ensure_social_meta(text, og_type=og_type)

    if text != original:
        path.write_text(text, encoding="utf-8")
        print(f"updated {rel}")


def git_last_commit_dates() -> dict[str, str]:
    """Repo-relative path -> YYYY-MM-DD of the newest commit that touches it.

    A daily Centris sync rewrites sitemap.xml without editing most HTML files.
    lastmod must follow the file's git date, not the day the sitemap was regenerated.
    """
    try:
        result = subprocess.run(
            ["git", "log", "--format=format:%cs", "--name-only"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return {}
    if result.returncode != 0:
        return {}
    dates: dict[str, str] = {}
    current: str | None = None
    for line in result.stdout.splitlines():
        stripped = line.strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", stripped):
            current = stripped
            continue
        if stripped and current and stripped not in dates:
            dates[stripped] = current
    return dates


def existing_sitemap_lastmod() -> dict[str, str]:
    path = ROOT / "sitemap.xml"
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    return {
        loc: last
        for loc, last in re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", text)
    }


def loc_to_repo_path(loc: str) -> str:
    rel = loc.removeprefix(BASE).lstrip("/")
    if rel == "":
        return "index.html"
    if rel.endswith("/"):
        return rel + "index.html"
    return rel


def lastmod_for(loc: str, git_dates: dict[str, str], previous: dict[str, str]) -> str:
    repo_path = loc_to_repo_path(loc)
    if repo_path in git_dates:
        return git_dates[repo_path]
    parent = str(Path(repo_path).parent).replace("\\", "/")
    if parent not in (".", "") and parent in git_dates:
        return git_dates[parent]
    if loc in previous:
        return previous[loc]
    return TODAY


def write_sitemap(listings: list[dict]) -> None:
    urls = [
        (f"{BASE}/", "1.0"),
        (f"{BASE}/proprietes.html", "0.8"),
        (f"{BASE}/evaluation.html", "0.8"),
        (f"{BASE}/vendre.html", "0.8"),
        (f"{BASE}/acheter.html", "0.8"),
        (f"{BASE}/courtier-commercial.html", "0.8"),
        (f"{BASE}/courtier-acheteur-estrie.html", "0.8"),
        (f"{BASE}/fermette-estrie.html", "0.7"),
        (f"{BASE}/chalet-estrie.html", "0.7"),
        (f"{BASE}/plex-a-vendre-sherbrooke.html", "0.7"),
        (f"{BASE}/duplex-a-vendre-sherbrooke.html", "0.7"),
        (f"{BASE}/agence-immobiliere-sherbrooke.html", "0.8"),
        (f"{BASE}/plex-sherbrooke.html", "0.7"),
        (f"{BASE}/regions-desservies.html", "0.8"),
        (f"{BASE}/blog.html", "0.7"),
        (f"{BASE}/pierre-olivier.html", "0.7"),
        (f"{BASE}/marco.html", "0.7"),
        (f"{BASE}/jade.html", "0.7"),
        (f"{BASE}/confidentialite.html", "0.3"),
    ]
    # Every regions/*.html file on disk, plus any slug still listed in REGION_META.
    # A later sitemap rewrite must not drop a sector URL that is not in the dict yet.
    high_regions = {"sherbrooke", "magog", "bromont", "orford", "north-hatley", "lennoxville", "fleurimont", "les-nations"}
    region_slugs = set(REGION_META)
    regions_dir = ROOT / "regions"
    if regions_dir.is_dir():
        region_slugs.update(path.stem for path in regions_dir.glob("*.html"))
    for slug in region_slugs:
        urls.append((f"{BASE}/regions/{slug}.html", "0.8" if slug in high_regions else "0.6"))
    # Keep every article-*.html on disk. ARTICLES is the SEO rewrite list and
    # can lag a newly published post, which previously dropped URLs such as
    # article-marche-immobilier-sherbrooke.html on the next sitemap rewrite.
    article_names = set(ARTICLES)
    article_names.update(path.name for path in ROOT.glob("article-*.html"))
    for name in sorted(article_names):
        urls.append((f"{BASE}/{name}", "0.6"))
    # Product pages published 2026-11-25. Not articles, so a full sitemap rewrite would drop them.
    for name in (
        "chalet-a-vendre-estrie.html",
        "condo-a-vendre-magog.html",
        "condo-a-vendre-sherbrooke.html",
        "maison-intergeneration-a-vendre-estrie.html",
    ):
        urls.append((f"{BASE}/{name}", "0.6"))
    # Listing hubs. A full sitemap rewrite must keep these canonical URLs.
    for name in (
        "maisons-a-vendre/estrie.html",
        "maisons-a-vendre/sherbrooke.html",
    ):
        urls.append((f"{BASE}/{name}", "0.9"))
    for listing in listings:
        path = f"{BASE}/{listing['country']}/{listing['province']}/{listing['city']}/{listing['sector']}/{listing['street']}/"
        urls.append((path, "0.8"))
    urls.sort(key=lambda x: x[0])
    seen_locs: set[str] = set()
    unique_urls: list[tuple[str, str]] = []
    for loc, priority in urls:
        if loc in seen_locs:
            continue
        seen_locs.add(loc)
        unique_urls.append((loc, priority))
    # Read the current sitemap before overwriting it. Git dates win; a missing
    # history falls back to the lastmod already published, then to today.
    previous_lastmod = existing_sitemap_lastmod()
    git_dates = git_last_commit_dates()
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, priority in unique_urls:
        lastmod = lastmod_for(loc, git_dates, previous_lastmod)
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{priority}</priority></url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote sitemap.xml")


def write_vercel_redirects(listings: list[dict]) -> None:
    vercel_path = ROOT / "vercel.json"
    data = json.loads(vercel_path.read_text(encoding="utf-8")) if vercel_path.exists() else {}
    redirects = []
    for listing in listings:
        dest = f"/{listing['country']}/{listing['province']}/{listing['city']}/{listing['sector']}/{listing['street']}/"
        redirects.append({"source": f"/{listing['legacyFile']}", "destination": dest, "permanent": True})
    sold_legacy = [
        "/prop-16-rue-lisee-cookshire-eaton-16447016.html",
        "/prop-251-rue-main-o-coaticook-10326178.html",
        "/prop-31-rue-king-o-app-305-sherbrooke-10701075.html",
        "/ca/qc/cookshire-eaton/sawyerville/16-rue-lisee",
        "/ca/qc/cookshire-eaton/sawyerville/16-rue-lisee/",
        "/ca/qc/coaticook/centre/251-rue-main-o",
        "/ca/qc/coaticook/centre/251-rue-main-o/",
        "/ca/qc/sherbrooke/les-nations/31-rue-king-o-app-305",
        "/ca/qc/sherbrooke/les-nations/31-rue-king-o-app-305/",
    ]
    for source in sold_legacy:
        redirects.append({"source": source, "destination": "/proprietes.html", "permanent": True})
    # GitHub Pages serves the matching HTML stubs. These 301s apply on Vercel.
    for source, destination in (
        ("/maison-a-vendre-sherbrooke.html", "/maisons-a-vendre/sherbrooke.html"),
        ("/maison-a-vendre-estrie.html", "/maisons-a-vendre/estrie.html"),
        ("/maisons-a-vendre", "/maisons-a-vendre/estrie.html"),
        ("/maisons-a-vendre/", "/maisons-a-vendre/estrie.html"),
    ):
        redirects.append({"source": source, "destination": destination, "permanent": True})
    data["redirects"] = redirects
    vercel_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("wrote vercel.json redirects")


def main() -> None:
    registry = json.loads((ROOT / "data" / "properties.json").read_text(encoding="utf-8"))
    listings = registry["listings"]
    by_uls = {item["uls"]: item for item in listings}
    for path in html_files():
        process_file(path, by_uls)
    write_sitemap(listings)
    write_vercel_redirects(listings)


if __name__ == "__main__":
    main()
