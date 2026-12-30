# -*- coding: utf-8 -*-
"""Page bodies for Sherbrooke seller and buyer question pages."""
from __future__ import annotations

A = 'class="text-brand-navy font-medium hover:text-brand-red"'
P = 'class="text-gray-600 leading-relaxed mb-6"'
H2 = 'class="font-heading text-2xl font-bold text-brand-navy mt-10 mb-4"'
UL = 'class="list-disc pl-5 space-y-2 text-gray-600 mb-6"'
OL = 'class="list-decimal pl-5 space-y-2 text-gray-600 mb-6"'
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


def L(href: str, text: str) -> str:
    return f'<a {A} href="{href}">{text}</a>'


def table(headers, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return (
        f'<div class="a1-table-wrap"><table class="a1-table"><thead><tr>{th}</tr></thead>'
        f"<tbody>{body}</tbody></table></div>"
    )


def src_note(text: str) -> str:
    return f'<p class="text-sm text-gray-500 leading-relaxed mb-6">{text}</p>'

SRC_APCIQ = f"Source : {L(APCIQ, 'APCIQ par le système Centris')}, baromètre résidentiel, région métropolitaine de Sherbrooke, 3e trimestre 2026."

SECTOR_TABLE = table(
    ["Secteur de l'APCIQ", "Prix médian unifamiliale, 3e trimestre 2026", "Délai de vente, 3e trimestre 2026"],
    [
        ["Les Nations (Jacques-Cartier et Mont-Bellevue)", "442 500 $", "28 jours"],
        ["Fleurimont", "410 000 $", "26 jours"],
        ["Lennoxville", "Non publié au trimestre", "Non publié"],
        ["Brompton, Rock Forest, Saint-Élie et Deauville", "478 500 $", "31 jours"],
        ["Ville de Sherbrooke", "450 494 $", "29 jours"],
    ],
)

PAGES = []


def add(page):
    PAGES.append(page)


add({
    "slug": "vendre-maintenant-ou-attendre.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Vendre maintenant ou attendre à Sherbrooke?",
    "title": "Vendre maintenant ou attendre à Sherbrooke?",
    "description": "Vendre maintenant ou attendre à Sherbrooke? Délais, inventaire et secteurs au 3e trimestre 2026, avec les sources APCIQ, SCHL et Banque du Canada.",
    "en_bref": (
        f"Au 3e trimestre 2026, les unifamiliales de la région métropolitaine de Sherbrooke se sont vendues en moyenne après 33 jours, "
        f"et le prix médian était de 490 750 $, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Le marché restait favorable aux vendeurs, avec plus de propriétés à vendre qu'un an plus tôt. "
        "La décision de vendre maintenant ou d'attendre dépend surtout de votre prochain logement, du type de bien et du secteur, pas d'une date unique pour toute la ville."
    ),
    "cta_text": "Vous hésitez encore? Un avis de valeur marchande, après une visite, situe votre propriété parmi les ventes récentes de votre secteur. Le questionnaire de timing sur la page d'évaluation aide aussi à voir si une mise en marché a du sens maintenant, plus tard, ou pas encore.",
    "cta_href": "evaluation.html",
    "cta_label": "Demander un avis de valeur marchande",
    "faq": [
        ("Faut-il vendre avant l'hiver à Sherbrooke?",
         "Pas nécessairement. Au 3e trimestre 2026, les unifamiliales de la région métropolitaine se vendaient encore en 33 jours en moyenne. L'hiver change surtout la présentation, les visites et le calendrier du prochain logement. Voyez aussi notre article sur la vente en hiver en Estrie."),
        ("Le marché de Sherbrooke favorise-t-il encore les vendeurs?",
         "Oui, selon les données du 3e trimestre 2026. Sur 12 mois, toutes les gammes de prix des unifamiliales de la région métropolitaine étaient en conditions favorables aux vendeurs. Les propriétés de 720 000 $ et plus comptaient 7,7 mois d'inventaire, contre 2,3 mois pour celles de 360 000 $ à 600 000 $."),
        ("Les taux d'intérêt doivent-ils décider de la date de vente?",
         "Ils influencent le budget des acheteurs, donc la demande. Pour le taux actuel, consultez le taux directeur de la Banque du Canada. Votre date de vente dépend aussi de votre prochain logement, de l'état du bien et du secteur."),
        ("Un condo ou un plex se vend-il aussi vite qu'une maison?",
         "Non. Au 3e trimestre 2026, le délai moyen était de 33 jours pour une unifamiliale, 77 jours pour une copropriété et 54 jours pour un plex, dans la région métropolitaine, selon l'APCIQ par le système Centris."),
        ("Que faire si je dois acheter en même temps?",
         "Le calendrier des deux transactions compte autant que le marché. On peut vendre d'abord, acheter d'abord, ou lier les deux par des conditions. Le bon ordre dépend de votre financement, de votre prochain logement et du type de bien."),
        ("Où voir les chiffres à jour du marché?",
         "Notre article sur le marché immobilier de Sherbrooke reprend les prix médians, les délais et les secteurs. Il est revu chaque trimestre, à la publication du baromètre de l'APCIQ."),
    ],
    "faq_plain": [
        ("Faut-il vendre avant l'hiver à Sherbrooke?",
         "Pas nécessairement. Au 3e trimestre 2026, les unifamiliales de la région métropolitaine se vendaient encore en 33 jours en moyenne. L'hiver change surtout la présentation, les visites et le calendrier du prochain logement."),
        ("Le marché de Sherbrooke favorise-t-il encore les vendeurs?",
         "Oui, selon les données du 3e trimestre 2026. Sur 12 mois, toutes les gammes de prix des unifamiliales de la région métropolitaine étaient en conditions favorables aux vendeurs. Les propriétés de 720 000 $ et plus comptaient 7,7 mois d'inventaire, contre 2,3 mois pour celles de 360 000 $ à 600 000 $."),
        ("Les taux d'intérêt doivent-ils décider de la date de vente?",
         "Ils influencent le budget des acheteurs, donc la demande. Pour le taux actuel, consultez le taux directeur de la Banque du Canada. Votre date de vente dépend aussi de votre prochain logement, de l'état du bien et du secteur."),
        ("Un condo ou un plex se vend-il aussi vite qu'une maison?",
         "Non. Au 3e trimestre 2026, le délai moyen était de 33 jours pour une unifamiliale, 77 jours pour une copropriété et 54 jours pour un plex, dans la région métropolitaine, selon l'APCIQ par le système Centris."),
        ("Que faire si je dois acheter en même temps?",
         "Le calendrier des deux transactions compte autant que le marché. On peut vendre d'abord, acheter d'abord, ou lier les deux par des conditions. Le bon ordre dépend de votre financement, de votre prochain logement et du type de bien."),
        ("Où voir les chiffres à jour du marché?",
         "Notre article sur le marché immobilier de Sherbrooke reprend les prix médians, les délais et les secteurs. Il est revu chaque trimestre, à la publication du baromètre de l'APCIQ."),
    ],
    "sources": "".join([
        f'<li>APCIQ, Baromètre résidentiel, RMR de Sherbrooke, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
        f'<li>APCIQ, communiqué du 14 octobre 2026 : {L(APCIQ_COM, APCIQ_COM)}</li>',
        f'<li>Banque du Canada, taux directeur : {L(BDC, BDC)}</li>',
    ]),
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
        L("vendre.html", "Vendre une propriété"),
        L("combien-de-temps-vendre-maison-sherbrooke.html", "Combien de temps pour vendre"),
        L("evaluation-municipale-valeur-marchande-sherbrooke.html", "Évaluation municipale vs valeur marchande"),
        L("article-vendre-hiver-estrie.html", "Vendre l'hiver en Estrie"),
    ]),
    "body": f"""
      <h2 {H2}>Ce que disent les chiffres du 3e trimestre 2026</h2>
      <p {P}>Au 3e trimestre 2026, 569 ventes résidentielles ont été conclues dans la région métropolitaine de Sherbrooke, soit 12 % de plus qu'un an plus tôt. Les unifamiliales ont mené la hausse. Le nombre de propriétés inscrites a atteint 825, en hausse de 17 %. {L(APCIQ_COM, "L'APCIQ")} indique que ce nombre demeure inférieur à sa moyenne historique dans la région.</p>
      <p {P}>Pour les unifamiliales, notre calcul selon la méthode de l'APCIQ donne environ 3,3 mois d'inventaire. Sous 8 mois, l'APCIQ décrit un marché favorable aux vendeurs. Ce n'est pas une prévision : c'est le portrait publié pour le 3e trimestre 2026. Le détail est dans notre article sur le {L("article-marche-immobilier-sherbrooke.html", "marché immobilier de Sherbrooke")}.</p>
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Quand vendre maintenant a du sens</h2>
      <ul {UL}>
        <li>Vous avez déjà un prochain logement, ou un plan clair pour en trouver un.</li>
        <li>Votre bien est une unifamiliale alignée sur les ventes récentes de votre secteur.</li>
        <li>Vous pouvez préparer le dossier (déclaration du vendeur, certificat de localisation, factures de travaux) sans précipitation.</li>
        <li>Vous acceptez que le prix demandé suive les ventes closes, pas l'évaluation municipale seule.</li>
      </ul>
      <h2 {H2}>Quand attendre peut se discuter</h2>
      <ul {UL}>
        <li>Vous n'avez pas encore de prochain logement, et une vente trop rapide vous laisserait sans solution.</li>
        <li>Des travaux visibles freinent les visites, et vous pouvez les faire avant d'afficher.</li>
        <li>Votre bien est dans le haut du marché : les unifamiliales de 720 000 $ et plus comptaient 7,7 mois d'inventaire sur 12 mois, donc plus de temps pour trouver preneur.</li>
        <li>Vous vendez un condo ou un plex : les délais moyens étaient plus longs (77 jours et 54 jours) que pour une maison.</li>
      </ul>
      <h2 {H2}>Le secteur change le calendrier</h2>
      <p {P}>L'APCIQ publie des statistiques pour quatre secteurs de Sherbrooke. Elle ne publie pas de chiffres distincts pour Jacques-Cartier ni pour Mont-Bellevue : ces deux secteurs sont regroupés dans Les Nations. Magog fait partie de la région métropolitaine, sans être la Ville de Sherbrooke.</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ + " Pour Lennoxville, le nombre de ventes du trimestre était insuffisant pour publier une statistique fiable.")}
      <p {P}>Une maison à Fleurimont et une maison à Rock Forest n'ont pas le même prix médian ni le même délai. Avant de fixer une date, on compare des ventes du même type de bien, dans le même secteur. Les pages {L("regions/fleurimont.html", "Fleurimont")}, {L("regions/rock-forest.html", "Rock Forest")}, {L("regions/lennoxville.html", "Lennoxville")} et {L("regions/brompton.html", "Brompton")} décrivent chaque secteur.</p>
      <h2 {H2}>Taux d'intérêt, taxes et prochain logement</h2>
      <p {P}>Le taux directeur influence le budget des acheteurs. Pour le taux en vigueur, consultez la {L(BDC, "Banque du Canada")}. Cette page ne prévoit pas les taux de 2027.</p>
      <p {P}>Si vous vendez pour acheter, le compte de taxes du prochain secteur et les droits de mutation de l'achat comptent aussi. Voyez nos articles sur les {L("article-taxes-municipales-2027-pourquoi-villes-taxent.html", "taxes municipales 2027")} et les {L("article-droits-mutation-sherbrooke.html", "droits de mutation à Sherbrooke")}.</p>
      <h2 {H2}>Liste courte avant de décider</h2>
      <ol {OL}>
        <li>Ai-je un prochain logement, ou un plan pour en trouver un?</li>
        <li>Mon bien est-il une maison, un condo ou un plex, et dans quel secteur?</li>
        <li>Le prix que j'ai en tête s'appuie-t-il sur des ventes closes récentes?</li>
        <li>Le dossier de vente est-il prêt, ou manque-t-il des documents?</li>
        <li>Puis-je attendre si le marché de mon type de bien est plus lent?</li>
      </ol>
      <p {P}>Les étapes d'une vente sont sur la page {L("vendre.html", "vendre une propriété")}. Le délai selon le type de bien est détaillé sur {L("combien-de-temps-vendre-maison-sherbrooke.html", "combien de temps pour vendre une maison à Sherbrooke")}.</p>
    """,
})

add({
    "slug": "combien-coute-courtier-immobilier-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Combien coûte un courtier immobilier à Sherbrooke?",
    "title": "Combien coûte un courtier immobilier à Sherbrooke?",
    "description": "Combien coûte un courtier immobilier à Sherbrooke? Rétribution négociée, taxes, ce qui est inclus et ce qui ne l'est pas. Sources OACIQ et APCIQ.",
    "en_bref": (
        f"Il n'existe pas de tarif unique. L'{L(OACIQ_RET, 'OACIQ')} indique que la rétribution du courtier se négocie et s'inscrit au contrat de courtage : pourcentage du prix de vente, montant forfaitaire, taux horaire, ou une combinaison. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale dans la Ville de Sherbrooke était de 450 494 $, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "C'est ce prix de vente, une fois convenu, qui sert de base si la rétribution est un pourcentage. Cette page n'affiche aucun pourcentage : il se discute avant de signer."
    ),
    "cta_text": "Avant de parler de rétribution, il faut un prix de vente réaliste. Un avis de valeur marchande, après une visite, donne ce point de départ. La rétribution, elle, se négocie ensuite et s'écrit au contrat.",
    "faq": [
        ("Y a-t-il un pourcentage obligatoire au Québec?",
         "Non. L'OACIQ n'encadre pas le montant de la rétribution. Elle varie d'une bannière à l'autre et d'un courtier à l'autre, parce que c'est une entente à négocier."),
        ("La rétribution est-elle taxable?",
         "Oui. L'OACIQ précise que, peu importe la forme choisie, la rétribution est taxable. Si le courtier agit pour une agence, c'est à l'agence que la rétribution est versée une fois les services rendus."),
        ("Quand paie-t-on le courtier?",
         "En pratique, au moment de la signature de l'acte de vente, le notaire répartit les sommes dues, une fois la promesse acceptée, le financement obtenu et les conditions réalisées."),
        ("Qu'est-ce qui est inclus dans la rétribution?",
         "Cela dépend du contrat. En général, on y trouve l'avis de valeur, la mise en marché, les visites, la négociation et le suivi jusqu'au notaire. Les photos, le home staging ou certains certificats peuvent être à part : il faut le lire au contrat."),
        ("Le vendeur paie-t-il aussi le courtier de l'acheteur?",
         "Souvent, le contrat de courtage vente prévoit un partage de rétribution avec le courtier qui collabore à la vente. Le courtier doit vous dévoiler par écrit ces conditions, selon l'OACIQ."),
        ("Peut-on vendre sans payer de courtier?",
         "Oui, on peut vendre sans courtier. D'autres coûts restent : temps, publicité, documents, notaire, et le risque sur le prix et les clauses. Voyez notre page sur la vente sans courtier à Sherbrooke."),
    ],
    "faq_plain": [
        ("Y a-t-il un pourcentage obligatoire au Québec?",
         "Non. L'OACIQ n'encadre pas le montant de la rétribution. Elle varie d'une bannière à l'autre et d'un courtier à l'autre, parce que c'est une entente à négocier."),
        ("La rétribution est-elle taxable?",
         "Oui. L'OACIQ précise que, peu importe la forme choisie, la rétribution est taxable. Si le courtier agit pour une agence, c'est à l'agence que la rétribution est versée une fois les services rendus."),
        ("Quand paie-t-on le courtier?",
         "En pratique, au moment de la signature de l'acte de vente, le notaire répartit les sommes dues, une fois la promesse acceptée, le financement obtenu et les conditions réalisées."),
        ("Qu'est-ce qui est inclus dans la rétribution?",
         "Cela dépend du contrat. En général, on y trouve l'avis de valeur, la mise en marché, les visites, la négociation et le suivi jusqu'au notaire. Les photos, le home staging ou certains certificats peuvent être à part : il faut le lire au contrat."),
        ("Le vendeur paie-t-il aussi le courtier de l'acheteur?",
         "Souvent, le contrat de courtage vente prévoit un partage de rétribution avec le courtier qui collabore à la vente. Le courtier doit vous dévoiler par écrit ces conditions, selon l'OACIQ."),
        ("Peut-on vendre sans payer de courtier?",
         "Oui, on peut vendre sans courtier. D'autres coûts restent : temps, publicité, documents, notaire, et le risque sur le prix et les clauses."),
    ],
    "sources": "".join([
        f'<li>OACIQ, Comment rétribuer mon courtier immobilier résidentiel? : {L(OACIQ_RET, OACIQ_RET)}</li>',
        f'<li>OACIQ, Rétribution payable par le vendeur : {L(OACIQ_VEND, OACIQ_VEND)}</li>',
        f'<li>APCIQ, Baromètre résidentiel, RMR de Sherbrooke, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    ]),
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("vendre.html", "Vendre une propriété"),
        L("comment-choisir-courtier-immobilier-sherbrooke.html", "Comment choisir un courtier"),
        L("vendre-sans-courtier-sherbrooke.html", "Vendre sans courtier"),
        L("combien-coute-courtier-acheteur-sherbrooke.html", "Coût d'un courtier acheteur"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
    ]),
    "body": f"""
      <h2 {H2}>Ce que dit l'OACIQ</h2>
      <p {P}>La Loi sur le courtage immobilier permet à l'OACIQ d'encadrer les activités des courtiers, mais elle ne fixe pas le montant de la rétribution. L'{L(OACIQ_RET, "OACIQ")} le dit clairement : c'est une entente que vous négociez avec votre courtier. Une fois convenue, elle est écrite au contrat de courtage.</p>
      <p {P}>La rétribution peut prendre plusieurs formes :</p>
      <ul {UL}>
        <li>un pourcentage du prix de vente, souvent appelé commission;</li>
        <li>un montant forfaitaire, fixé d'avance;</li>
        <li>un taux horaire, avec le formulaire Annexe DR;</li>
        <li>une combinaison de ces options.</li>
      </ul>
      <p {P}>S'il s'agit d'un pourcentage, l'{L(OACIQ_VEND, "OACIQ")} explique qu'il s'applique en principe au prix de vente accepté, plus les taxes. Un exemple officiel : un prix demandé de 500 000 $ et une vente acceptée à 495 000 $ ; le pourcentage s'applique alors à 495 000 $.</p>
      <h2 {H2}>Pourquoi on ne publie pas un pourcentage ici</h2>
      <p {P}>Afficher un « taux Sherbrooke » laisserait croire à un tarif. Il n'y en a pas. Le pourcentage, ce qu'il couvre et les modalités se discutent au moment du mandat, puis s'écrivent. La page {L("vendre.html", "vendre une propriété")} le dit déjà : aucun pourcentage n'est affiché avant cette discussion.</p>
      <p {P}>Pour situer l'ordre de grandeur d'une vente, le prix médian d'une unifamiliale dans la Ville de Sherbrooke était de 450 494 $ au 3e trimestre 2026, et de 490 750 $ dans la région métropolitaine. Ce n'est pas le prix de votre maison. {SRC_APCIQ}</p>
      <h2 {H2}>Ce que la rétribution couvre souvent, et ce qui peut être à part</h2>
      {table(
        ["Poste", "Souvent inclus au mandat", "À confirmer par écrit"],
        [
            ["Avis de valeur marchande", "Oui, avant le prix demandé", "Visite et comparables du secteur"],
            ["Mise en marché", "Inscription, diffusion, visites", "Photos, fiche, horaires"],
            ["Négociation", "Offres, conditions, délais", "Contre-offres et inspection"],
            ["Suivi jusqu'au notaire", "Oui, jusqu'à l'acte", "Ajustements et remise des clés"],
            ["Home staging, certains certificats", "Pas toujours", "Qui paie, et quand"],
        ],
      )}
      <h2 {H2}>Autres frais du vendeur, distincts de la rétribution</h2>
      <p {P}>Selon le dossier : certificat de localisation s'il ne reflète plus l'état actuel, correctifs demandés après inspection, radiation de l'hypothèque, pénalité hypothécaire selon votre contrat, ajustements chez le notaire. Les droits de mutation sont payés par l'acheteur, pas par le vendeur. Le détail des étapes est dans le {L("guide-vendeur-estrie.html", "Guide du vendeur en Estrie")}.</p>
      <h2 {H2}>Questions à poser avant de signer</h2>
      <ol {OL}>
        <li>Quel est le montant ou le pourcentage, taxes en sus?</li>
        <li>Y a-t-il un partage prévu avec le courtier de l'acheteur, et à quel taux?</li>
        <li>Quels services sont inclus, et lesquels sont facturés à part?</li>
        <li>Dans quels cas la rétribution est-elle payable, même sans vente conclue?</li>
        <li>Quelle est la durée du contrat, et comment y mettre fin?</li>
      </ol>
      <p {P}>Pour choisir la personne, pas seulement le montant, voyez {L("comment-choisir-courtier-immobilier-sherbrooke.html", "comment choisir un courtier immobilier à Sherbrooke")}. Pour comparer avec une vente sans courtier : {L("vendre-sans-courtier-sherbrooke.html", "vendre sans courtier à Sherbrooke")}.</p>
    """,
})

from faq_questions_rest import MORE_PAGES  # noqa: E402

PAGES.extend(MORE_PAGES)
