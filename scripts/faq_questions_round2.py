# -*- coding: utf-8 -*-
"""Round 2 question pages, built from the FindQuestion CSV after dropping covered intents."""
from faq_questions_content import (
    A, APCIQ, BDC, CCQ_1068, CELIAPP, H2, L, OL, P, QC_COPRO, SCHL_ASSUR,
    SCHL_XLSX, SECTOR_TABLE, SRC_APCIQ, UL, VILLE_MUT, OACIQ_REG, OACIQ_RET,
    src_note, table,
)

SCHL_ACHAT = "https://www.cmhc-schl.gc.ca/professionnels/financement-de-projets-et-financement-hypothecaire/assurance-pret-hypothecaire/aph-po-et-petits-immeubles-locatifs/achat"
SCHL_BREF = "https://assets.cmhc-schl.gc.ca/sf/project/cmhc/pdfs/factsheets/new/cmhc-quick-reference-fr.pdf"
RAP = "https://www.canada.ca/fr/agence-revenu/services/impot/particuliers/sujets/reer-regimes-connexes/est-regime-accession-a-propriete.html"
RQ_CREDIT = "https://www.revenuquebec.ca/fr/citoyens/credits-dimpot/credit-dimpot-pour-acces-a-la-propriete-remboursement-de-la-taxe-de-bienvenue/montant-du-credit-dimpot-pour-acces-a-la-propriete/"
RQ_DROIT = "https://www.revenuquebec.ca/fr/citoyens/credits-dimpot/credit-dimpot-pour-acces-a-la-propriete-remboursement-de-la-taxe-de-bienvenue/avez-vous-droit-au-credit-dimpot-pour-acces-a-la-propriete/"
OACIQ_DUREE = "https://www.oaciq.com/fr/titulaires-de-permis/guides-pratiques-professionnelles/principaux-formulaires-en-courtage-immobilier-residentiel/contexte-dutilisation-du-formulaire-ccv/objet-et-duree-du-contrat-ccv/"
OACIQ_RESIL = "https://www.oaciq.com/fr/grand-public/vendre/resiliation-contrat-courtage/"
OACIQ_CC = "https://www.oaciq.com/fr/grand-public/vendre/guide-vendeur/vendeur-avant-comment-bien-vous-preparer/vendeur-votre-contrat-de-courtage-exclusif-vente/"
TAL_BAIL = "https://www.tal.gouv.qc.ca/fr/bail-electronique"
TAL_HAUSSE = "https://www.tal.gouv.qc.ca/fr/reconduction-du-bail-et-fixation-de-loyer/modification-d-une-condition-du-bail"
ACFC_PEN = "https://www.canada.ca/fr/agence-consommation-matiere-financiere/services/hypotheques/reduire-penalite-paiement-anticipes.html"

PAGES = []


def add(page):
    PAGES.append(page)


def faq(items):
    return items


# 1 juste prix
_f = faq([
    ("Comment fixer le prix demandé d'une maison à Sherbrooke?",
     "En partant des ventes closes récentes du même type de bien et du même secteur, puis en ajustant selon l'état, le terrain et les travaux. L'évaluation municipale ne suffit pas."),
    ("Le prix médian de mon secteur est-il le prix de ma maison?",
     "Non. Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 410 000 $ à Fleurimont et de 478 500 $ dans Brompton, Rock Forest, Saint-Élie et Deauville. Une médiane décrit un ensemble de ventes."),
    ("Faut-il afficher plus haut pour avoir une marge de négociation?",
     "Un prix nettement au-dessus des ventes closes allonge souvent l'affichage. Les acheteurs comparent. Le prix demandé se justifie par des ventes, pas par une marge souhaitée."),
    ("Qui prépare l'avis de valeur?",
     "Un courtier, après une visite. Ce n'est pas une évaluation agréée. La page evaluation.html explique la différence."),
    ("Le prix peut-il changer après la mise en vente?",
     "Oui. Si les visites qualifiées manquent, on relit les ventes concurrentes et on ajuste le prix ou la présentation."),
])
add({
    "slug": "fixer-juste-prix-maison-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Comment fixer le juste prix de sa maison à Sherbrooke?",
    "title": "Fixer le juste prix de sa maison à Sherbrooke",
    "description": "Comment fixer le juste prix de sa maison à Sherbrooke? Ventes closes, secteurs et écart avec l'évaluation municipale. Sources APCIQ Centris.",
    "en_bref": (
        f"Le juste prix d'une maison à Sherbrooke se lit dans les ventes closes récentes du même type de bien et du même secteur, pas dans le compte de taxes. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Ce chiffre ne fixe pas le prix d'une adresse. Un avis de valeur marchande, après une visite, compare votre maison à des ventes semblables."
    ),
    "cta_text": "Pour une adresse précise, l'avis de valeur marchande se prépare après une visite. Il ne promet pas un prix de vente.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("evaluation-municipale-valeur-marchande-sherbrooke.html", "Évaluation municipale vs valeur marchande"),
        L("vendre-rapidement-bon-prix-sherbrooke.html", "Vendre rapidement au bon prix"),
        L("article-prix-affiche-vs-vente.html", "Prix affiché et prix de vente"),
        L("evaluation.html", "Avis de valeur marchande"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
    ]),
    "body": f"""
      <h2 {H2}>Partir des ventes closes, pas des prix affichés</h2>
      <p {P}>Un prix affiché dit ce qu'un vendeur demande. Une vente close dit ce qu'un acheteur a payé. Pour fixer le prix demandé, on retient des ventes récentes du même type de bien, dans le même secteur, puis on note ce qui diffère : état, terrain, rénovation, garage.</p>
      <p {P}>Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 490 750 $ dans la région métropolitaine et de 450 494 $ dans la Ville de Sherbrooke. {SRC_APCIQ}</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ + " Pour Lennoxville, le nombre de ventes du trimestre était insuffisant.")}
      <h2 {H2}>Ce qui n'est pas le juste prix</h2>
      <ul {UL}>
        <li>L'évaluation municipale : elle sert d'abord aux taxes. Voir {L("evaluation-municipale-valeur-marchande-sherbrooke.html", "évaluation municipale vs valeur marchande")}.</li>
        <li>Le prix payé il y a plusieurs années, même indexé à l'estime.</li>
        <li>Le prix d'une annonce voisine encore en vente.</li>
        <li>Le coût des rénovations ajouté au prix d'achat : un acheteur paie le marché, pas votre facture.</li>
      </ul>
      <h2 {H2}>Méthode courte</h2>
      <ol {OL}>
        <li>Choisir le type de bien : unifamiliale, jumelé, condo.</li>
        <li>Limiter les comparables au secteur : Fleurimont n'est pas Rock Forest.</li>
        <li>Garder les ventes closes, pas seulement les inscriptions.</li>
        <li>Ajuster pour l'état et les travaux visibles.</li>
        <li>Faire visiter la maison avant de figer le prix.</li>
        <li>Relire le prix si les visites qualifiées manquent.</li>
      </ol>
      <p {P}>L'article {L("article-prix-affiche-vs-vente.html", "prix affiché et prix de vente")} explique l'écart en Estrie. La page {L("vendre-rapidement-bon-prix-sherbrooke.html", "vendre rapidement au bon prix")} relie le prix au délai.</p>
    """,
})

# 2 moment de l'année
_f = faq([
    ("Quel est le bon moment de l'année pour vendre à Sherbrooke?",
     "Il n'y a pas un mois unique pour toute la ville. Le bon moment dépend de votre prochain logement, du type de bien et de l'état du dossier. L'APCIQ ne publie pas de statistiques mensuelles pour la région de Sherbrooke."),
    ("Peut-on vendre l'hiver à Sherbrooke?",
     "Oui. L'hiver change surtout les visites, la présentation et le déneigement. Notre article sur la vente l'hiver en Estrie détaille ces points."),
    ("Le printemps est-il toujours plus rapide?",
     "Aucune statistique mensuelle publiée ne permet de l'affirmer pour Sherbrooke. Au 3e trimestre 2026, les unifamiliales de la Ville se vendaient en moyenne après 29 jours."),
    ("Faut-il attendre le printemps si on est prêt maintenant?",
     "Pas automatiquement. La page vendre maintenant ou attendre traite du calendrier personnel et du marché, pas seulement de la saison."),
    ("Un condo suit-il le même calendrier qu'une maison?",
     "Non. Au 3e trimestre 2026, le délai moyen était de 77 jours pour une copropriété et de 33 jours pour une unifamiliale, dans la région métropolitaine."),
])
add({
    "slug": "moment-annee-vendre-maison-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Quel moment de l'année pour vendre sa maison à Sherbrooke?",
    "title": "Quand vendre sa maison à Sherbrooke dans l'année",
    "description": "Quel moment de l'année pour vendre sa maison à Sherbrooke? Saison, délais du 3e trimestre 2026 et calendrier personnel. Source APCIQ Centris.",
    "en_bref": (
        f"Il n'existe pas un mois unique pour vendre à Sherbrooke. L'APCIQ ne publie pas de statistiques mensuelles pour cette région; le portrait le plus récent est celui du 3e trimestre 2026. "
        f"À ce trimestre, une unifamiliale de la Ville de Sherbrooke s'est vendue en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Le bon moment dépend surtout de votre prochain logement, du type de bien et d'un dossier prêt, pas seulement de la saison."
    ),
    "cta_text": "Si la saison vous fait hésiter, un avis de valeur et le questionnaire de timing aident à voir si une mise en marché a du sens maintenant.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li><li>APCIQ, baromètre : {L("https://apciq.ca/barometre-residentiel/", "https://apciq.ca/barometre-residentiel/")}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("vendre-maintenant-ou-attendre.html", "Vendre maintenant ou attendre"),
        L("article-vendre-hiver-estrie.html", "Vendre l'hiver en Estrie"),
        L("combien-de-temps-vendre-maison-sherbrooke.html", "Délai de vente"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
    ]),
    "body": f"""
      <h2 {H2}>Ce que les chiffres publiés permettent de dire</h2>
      <p {P}>Les statistiques mensuelles de l'APCIQ ne couvrent pas la région de Sherbrooke. On ne peut donc pas publier ici un « mois le plus rapide » pour la ville. Le baromètre trimestriel reste la source locale. Au 3e trimestre 2026, 436 unifamiliales se sont vendues dans la région métropolitaine, en 33 jours en moyenne. {SRC_APCIQ}</p>
      <h2 {H2}>Ce que la saison change vraiment</h2>
      <ul {UL}>
        <li>L'hiver : accès, déneigement, lumière pour les photos, visites plus courtes. Voir {L("article-vendre-hiver-estrie.html", "vendre l'hiver en Estrie")}.</li>
        <li>Le printemps et l'été : plus de disponibilités pour les visites. Cela ne fixe pas un délai plus court pour votre adresse.</li>
        <li>La rentrée : plusieurs ménages calent un déménagement sur l'année scolaire. Votre date dépend de votre prochain logement.</li>
      </ul>
      <h2 {H2}>Maison, condo, plex</h2>
      <p {P}>Au 3e trimestre 2026, le délai moyen était de 33 jours pour une unifamiliale, 77 jours pour une copropriété et 54 jours pour un plex, dans la région métropolitaine. Le type de bien pèse souvent plus que le mois. {SRC_APCIQ}</p>
      <h2 {H2}>Liste avant de choisir une date</h2>
      <ol {OL}>
        <li>Ai-je un prochain logement, ou un plan pour en trouver un?</li>
        <li>Le dossier de vente est-il prêt?</li>
        <li>Le prix envisagé suit-il des ventes closes du secteur?</li>
        <li>La saison complique-t-elle les visites de ce bien précis?</li>
        <li>Puis-je attendre si mon type de bien se vend plus lentement?</li>
      </ol>
      <p {P}>La question du marché, distincte de la saison, est traitée sur {L("vendre-maintenant-ou-attendre.html", "vendre maintenant ou attendre à Sherbrooke")}.</p>
    """,
})

# 3 coût réel d'achat
_f = faq([
    ("Quel est le coût réel d'un achat à Sherbrooke?",
     "Le prix d'achat, plus les droits de mutation, le notaire, l'inspection, les ajustements et, selon le cas, l'assurance prêt. Le compte de taxes annuel est un autre poste."),
    ("Comment se calcule la taxe de bienvenue à Sherbrooke?",
     "Par tranches, sur le plus élevé du prix ou de la base retenue. Le détail et le calculateur sont sur le site de la Ville de Sherbrooke."),
    ("Les frais de notaire sont-ils les mêmes partout?",
     "Non. Ils dépendent du dossier. Demandez une estimation écrite au notaire. Cette page n'affiche pas un montant type."),
    ("La mise de fonds suffit-elle?",
     "Non. Il faut aussi les frais de clôture. Pour une propriété de 500 000 $ ou moins, la mise de fonds minimale est de 5 % selon la SCHL, avant ces frais."),
    ("Un premier achat peut-il réduire la taxe de bienvenue?",
     "Pour un achat admissible en 2026, Revenu Québec prévoit un crédit d'impôt pouvant atteindre 5 875 $."),
])
add({
    "slug": "cout-reel-achat-maison-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Quel est le coût réel pour acheter une maison à Sherbrooke?",
    "title": "Coût réel pour acheter une maison à Sherbrooke",
    "description": "Quel est le coût réel pour acheter une maison à Sherbrooke? Taxe de bienvenue, notaire, inspection et mise de fonds. Sources Ville, SCHL et APCIQ.",
    "cta_href": "acheter.html",
    "cta_label": "Parler d'un achat",
    "en_bref": (
        f"Le coût réel d'un achat à Sherbrooke dépasse le prix affiché : droits de mutation, notaire, inspection, ajustements, et parfois l'assurance prêt. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"Les droits de mutation se calculent par tranches publiées par la {L(VILLE_MUT, 'Ville de Sherbrooke')}. "
        "Les honoraires de notaire et d'inspection dépendent du dossier : demandez une estimation écrite, cette page n'invente pas de montant."
    ),
    "cta_text": "Avant les visites, posez le budget total par écrit : prix, mise de fonds, droits de mutation et frais de clôture.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>APCIQ : {L(APCIQ, APCIQ)}</li><li>Ville de Sherbrooke, droits de mutation : {L(VILLE_MUT, VILLE_MUT)}</li><li>SCHL : {L(SCHL_ASSUR, SCHL_ASSUR)}</li><li>Revenu Québec : {L(RQ_CREDIT, RQ_CREDIT)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("article-droits-mutation-sherbrooke.html", "Taxe de bienvenue"),
        L("article-frais-caches.html", "Frais à l'achat"),
        L("article-notaire-immobilier-quebec.html", "Notaire"),
        L("aides-programmes-acheter-maison-sherbrooke.html", "Aides pour acheter"),
        L("acheter-premiere-maison-sherbrooke.html", "Première maison"),
    ]),
    "body": f"""
      <h2 {H2}>Les postes à additionner</h2>
      {table(
        ["Poste", "Qui le fixe", "Où le vérifier"],
        [
            ["Prix d'achat", "L'offre acceptée", "Promesse d'achat"],
            ["Droits de mutation", "Ville de Sherbrooke", L(VILLE_MUT, "calculateur de la Ville")],
            ["Notaire", "Le notaire, selon le dossier", "Estimation écrite"],
            ["Inspection", "L'inspecteur retenu", "Soumission avant l'inspection"],
            ["Assurance prêt", "SCHL ou autre assureur, si mise de fonds sous 20 %", L(SCHL_ASSUR, "SCHL")],
            ["Ajustements", "Taxes, combustible, loyers s'il y a lieu", "Notaire, à l'acte"],
            ["Compte de taxes annuel", "Ville et commission scolaire", L("article-taxes-municipales-2027-pourquoi-villes-taxent.html", "taxes 2027")],
        ],
      )}
      <p {P}>L'article {L("article-frais-caches.html", "frais à l'achat")} liste les postes. Cette page répond à la question pour Sherbrooke, avec les sources locales. Elle ne reprend pas de fourchette d'honoraires non publiée par une source officielle.</p>
      <h2 {H2}>Droits de mutation à Sherbrooke</h2>
      <p {P}>Les tranches 2026 et un exemple officiel sont dans notre article {L("article-droits-mutation-sherbrooke.html", "taxe de bienvenue Sherbrooke")}, d'après la {L(VILLE_MUT, "Ville")}. Pour une base d'un million de dollars, l'exemple officiel de la Ville donne 20 610,50 $. Sous 500 000 $, le calcul suit le barème de base; au-delà, Sherbrooke applique 3 %.</p>
      <h2 {H2}>Mise de fonds et prix médian</h2>
      <p {P}>Au 3e trimestre 2026, le prix médian était de 450 494 $ pour une unifamiliale dans la Ville, et de 327 000 $ pour une copropriété dans la région métropolitaine. {SRC_APCIQ} Pour une propriété de 500 000 $ ou moins, la mise de fonds minimale est de 5 % selon la {L(SCHL_ASSUR, "SCHL")}. Au-delà, 5 % des premiers 500 000 $ plus 10 % de l'excédent.</p>
      <h2 {H2}>Liste avant l'offre</h2>
      <ol {OL}>
        <li>Prix visé et mise de fonds disponible.</li>
        <li>Droits de mutation estimés avec le calculateur de la Ville.</li>
        <li>Estimation écrite du notaire.</li>
        <li>Soumission d'inspection.</li>
        <li>Réserve pour ajustements et déménagement.</li>
        <li>Si premier achat admissible en 2026 : vérifier le crédit d'impôt, jusqu'à 5 875 $.</li>
      </ol>
    """,
})

# 4 aides
_f = faq([
    ("Quelles aides existent pour acheter une première maison?",
     "Le CELIAPP, le RAP, et pour un achat admissible en 2026, le crédit d'impôt du Québec pour la taxe de bienvenue. Chaque programme a ses conditions."),
    ("Combien peut-on retirer avec le RAP?",
     "La limite de retrait du RAP est de 60 000 $, selon l'Agence du revenu du Canada. Le RAP et le CELIAPP peuvent servir pour la même habitation si les conditions de chaque retrait sont remplies."),
    ("Quel est le plafond du CELIAPP?",
     "8 000 $ par année et 40 000 $ à vie, selon l'Agence du revenu du Canada."),
    ("Le crédit d'impôt rembourse-t-il toute la taxe de bienvenue?",
     "Non. Le maximum est de 5 875 $, selon Revenu Québec. Le crédit est réduit si la base d'imposition dépasse 750 000 $."),
    ("Ces aides remplacent-elles la mise de fonds?",
     "Elles peuvent aider à la constituer, sous conditions. Le prêteur confirme ce qu'il accepte dans votre dossier."),
])
add({
    "slug": "aides-programmes-acheter-maison-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Quelles aides et quels programmes pour acheter à Sherbrooke?",
    "title": "Aides pour acheter une maison à Sherbrooke",
    "description": "Quelles aides pour acheter à Sherbrooke? CELIAPP, RAP jusqu'à 60 000 $ et crédit d'impôt jusqu'à 5 875 $. Sources ARC, Revenu Québec et APCIQ.",
    "cta_href": "acheter.html",
    "cta_label": "Parler d'un premier achat",
    "en_bref": (
        f"Pour un premier achat à Sherbrooke, trois outils reviennent souvent : le CELIAPP, le RAP, et le crédit d'impôt du Québec sur la taxe de bienvenue. "
        f"Le RAP permet de retirer jusqu'à 60 000 $ d'un REER, selon l'{L(RAP, 'Agence du revenu du Canada')}. "
        f"Le crédit d'impôt peut atteindre 5 875 $ pour un achat admissible en 2026, selon {L(RQ_CREDIT, 'Revenu Québec')}. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville, selon l'{L(APCIQ, 'APCIQ par le système Centris')}."
    ),
    "cta_text": "Les programmes aident le budget. Ils ne remplacent pas la préautorisation ni la lecture des documents de la propriété.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>ARC, RAP : {L(RAP, RAP)}</li><li>ARC, CELIAPP : {L(CELIAPP, CELIAPP)}</li><li>Revenu Québec, montant du crédit : {L(RQ_CREDIT, RQ_CREDIT)}</li><li>Revenu Québec, admissibilité : {L(RQ_DROIT, RQ_DROIT)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("acheter-premiere-maison-sherbrooke.html", "Première maison"),
        L("cout-reel-achat-maison-sherbrooke.html", "Coût réel d'achat"),
        L("article-credit-impot-taxe-de-bienvenue.html", "Crédit taxe de bienvenue"),
        L("article-schl-premier-acheteur.html", "Mise de fonds SCHL"),
    ]),
    "body": f"""
      <h2 {H2}>CELIAPP</h2>
      <p {P}>Le {L(CELIAPP, "CELIAPP")} permet, sous conditions, de cotiser jusqu'à 8 000 $ par année et 40 000 $ à vie. Les cotisations sont déductibles, et un retrait admissible pour une première habitation n'est pas imposable. Votre institution confirme l'ouverture du compte.</p>
      <h2 {H2}>RAP</h2>
      <p {P}>Le {L(RAP, "régime d'accession à la propriété")} permet de retirer jusqu'à 60 000 $ de REER pour une habitation admissible. On peut aussi faire un retrait CELIAPP pour la même habitation, si les conditions de chaque retrait sont remplies. Pour un premier retrait entre le 1er janvier 2026 et le 31 décembre 2028, le début du remboursement est reporté à la cinquième année suivant l'année du premier retrait. Un retrait fait en 2026 a donc sa première année de remboursement en 2031.</p>
      <h2 {H2}>Crédit d'impôt pour la taxe de bienvenue</h2>
      <p {P}>Pour un achat admissible en 2026, le crédit rembourse 100 % des premiers 5 000 $ de droits de mutation, plus 25 % des 3 500 $ suivants, jusqu'à 5 875 $. Il est réduit si la base d'imposition dépasse 750 000 $, et tombe à 0 $ à partir de 1 million $. Sources : {L(RQ_CREDIT, "Revenu Québec, montant")} et {L(RQ_DROIT, "conditions")}. Le détail local est dans {L("article-credit-impot-taxe-de-bienvenue.html", "notre article sur le remboursement")}.</p>
      <h2 {H2}>Ce que ces aides ne font pas</h2>
      <ul {UL}>
        <li>Elles ne fixent pas le prix d'une maison à Sherbrooke.</li>
        <li>Elles ne remplacent pas la mise de fonds minimale de la SCHL.</li>
        <li>Elles ne paient pas à elles seules le notaire et l'inspection.</li>
      </ul>
      <p {P}>Le parcours complet est sur {L("acheter-premiere-maison-sherbrooke.html", "comment acheter sa première maison à Sherbrooke")}. Le budget total est sur {L("cout-reel-achat-maison-sherbrooke.html", "le coût réel d'achat")}.</p>
    """,
})

# 5 financement plex
_f = faq([
    ("Quelle mise de fonds minimale pour un duplex occupé par le propriétaire?",
     "Selon la SCHL, pour un prêt propriétaire-occupant de 1 ou 2 logements : 5 % de la première tranche de 500 000 $ de la valeur d'emprunt, plus 10 % du reste."),
    ("Et pour un triplex ou un quadruplex occupé?",
     "Selon la SCHL, la mise de fonds minimale est de 10 % pour 3 ou 4 logements occupés par le propriétaire."),
    ("Si je n'habite pas l'immeuble?",
     "Pour un petit immeuble locatif non occupé par le propriétaire, la fiche SCHL en bref indique une mise de fonds minimale de 20 %."),
    ("Un plex de 5 logements suit-il les mêmes règles?",
     "Les produits SCHL cités ici visent 1 à 4 logements. Pour 5 logements, le prêteur confirme le cadre applicable. Cette page n'invente pas une règle."),
    ("Le loyer compte-t-il dans le financement?",
     "La SCHL indique que le revenu locatif peut entrer dans l'admissibilité, selon ses méthodes. Le prêteur applique ses propres calculs."),
])
add({
    "slug": "financement-plex-sherbrooke.html",
    "author": "marco",
    "kicker": "Acheter",
    "h1": "Comment financer un plex à Sherbrooke?",
    "title": "Financer un plex à Sherbrooke : mise de fonds",
    "description": "Comment financer un plex à Sherbrooke? Mise de fonds SCHL pour 2, 3 ou 4 logements, selon que vous habitez l'immeuble. Sources SCHL et APCIQ.",
    "cta_href": "plex-a-vendre-sherbrooke.html",
    "cta_label": "Voir les plex à vendre",
    "en_bref": (
        f"Le financement d'un plex à Sherbrooke dépend d'abord du nombre de logements et du fait d'y habiter. "
        f"Selon la {L(SCHL_ACHAT, 'SCHL')}, un propriétaire-occupant d'un immeuble de 1 ou 2 logements peut viser une mise de fonds minimale de 5 % sur la première tranche de 500 000 $, plus 10 % du reste; pour 3 ou 4 logements, la mise de fonds minimale est de 10 %. "
        f"Au 3e trimestre 2026, le prix médian des plex de 2 à 5 logements était de 544 500 $ dans la région métropolitaine, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Le prêteur confirme votre dossier : cette page ne remplace pas une approbation."
    ),
    "cta_text": "Avant de visiter un plex, faites confirmer par un prêteur la mise de fonds exigée pour le nombre de logements et votre occupation.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>SCHL Achat : {L(SCHL_ACHAT, SCHL_ACHAT)}</li><li>SCHL en bref : {L(SCHL_BREF, SCHL_BREF)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("investir-plex-sherbrooke.html", "Investir dans un plex"),
        L("lire-bail-revenus-plex-sherbrooke.html", "Lire un bail et les revenus"),
        L("plex-a-vendre-sherbrooke.html", "Plex à vendre"),
        L("duplex-a-vendre-sherbrooke.html", "Duplex à vendre"),
    ]),
    "body": f"""
      <h2 {H2}>Mise de fonds selon la SCHL</h2>
      {table(
        ["Situation", "Mise de fonds minimale", "Source"],
        [
            ["Propriétaire-occupant, 1 ou 2 logements", "5 % des premiers 500 000 $, plus 10 % du reste", "SCHL Achat"],
            ["Propriétaire-occupant, 3 ou 4 logements", "10 %", "SCHL Achat"],
            ["Petit immeuble locatif non occupé par le propriétaire", "20 %", "SCHL en bref"],
        ],
      )}
      {src_note("Sources : " + L(SCHL_ACHAT, "SCHL Achat") + " et " + L(SCHL_BREF, "SCHL en bref") + ". Les règles peuvent changer : le prêteur confirme.")}
      <p {P}>Pour un propriétaire-occupant, le prix d'achat ou la valeur d'emprunt doit être inférieur à 1 500 000 $ dans le produit SCHL Achat. L'amortissement maximal est de 25 ans, ou 30 ans avec SCHL Premier chez-soi, selon la SCHL.</p>
      <h2 {H2}>Le prix médian n'est pas votre mise de fonds</h2>
      <p {P}>Au 3e trimestre 2026, le prix médian des plex était de 544 500 $ dans la région métropolitaine. {SRC_APCIQ} Une mise de fonds se calcule sur le prix de l'immeuble visé, pas sur la médiane.</p>
      <h2 {H2}>Ce que le prêteur regarde aussi</h2>
      <ul {UL}>
        <li>Pointage de crédit : la SCHL indique un minimum de 600 pour au moins un emprunteur.</li>
        <li>Rapports de dette : ABD maximal de 39 % et ATD maximal de 44 %, selon la SCHL.</li>
        <li>Baux et revenus réels de l'immeuble.</li>
        <li>Occupation : habiter un logement change la case du prêt.</li>
      </ul>
      <h2 {H2}>Ordre des démarches</h2>
      <ol {OL}>
        <li>Confirmer occupation et nombre de logements.</li>
        <li>Obtenir une lecture de mise de fonds auprès du prêteur.</li>
        <li>Lire les baux et les dépenses. Voir {L("lire-bail-revenus-plex-sherbrooke.html", "lire un bail et les revenus d'un plex")}.</li>
        <li>Comparer des ventes de plex semblables.</li>
        <li>Faire inspecter, puis rédiger l'offre.</li>
      </ol>
    """,
})

# 6 bail et revenus
_f = faq([
    ("Quels documents lire avant d'acheter un plex?",
     "Les baux, le tableau des loyers, les dépenses, les avis en cours et la déclaration du vendeur. Un loyer annoncé sans bail ne suffit pas."),
    ("Le bail doit-il être sur le formulaire du TAL?",
     "Le TAL offre les formulaires de bail obligatoires, notamment sur sa plateforme de bail électronique."),
    ("Peut-on augmenter le loyer dès l'achat?",
     "Pas librement. Le bail se reconduit. Pour modifier le loyer, le locateur doit donner un avis dans les délais du TAL, et le locataire peut refuser."),
    ("Quel loyer moyen à Sherbrooke?",
     "En octobre 2026, le loyer moyen d'un appartement de deux chambres était de 1 114 $ dans la région métropolitaine, selon la SCHL. Ce n'est pas le loyer d'un logement précis."),
    ("La vente met-elle fin aux baux?",
     "Non. L'acheteur reprend l'immeuble avec les baux en cours."),
])
add({
    "slug": "lire-bail-revenus-plex-sherbrooke.html",
    "author": "marco",
    "kicker": "Acheter",
    "h1": "Comment lire les baux et les revenus d'un plex à Sherbrooke?",
    "title": "Lire les baux et revenus d'un plex à Sherbrooke",
    "description": "Comment lire les baux et les revenus d'un plex à Sherbrooke? Loyers réels, délais du TAL, dépenses et inoccupation. Sources SCHL, TAL et APCIQ.",
    "cta_href": "plex-a-vendre-sherbrooke.html",
    "cta_label": "Voir les plex à vendre",
    "en_bref": (
        f"Avant d'offrir sur un plex à Sherbrooke, lisez chaque bail, le loyer réellement payé et les dépenses, pas seulement le revenu annoncé. "
        f"En octobre 2026, le taux d'inoccupation locative était de 2,5 % et le loyer moyen d'un deux-chambres de 1 114 $ dans la région métropolitaine, selon la {L(SCHL_XLSX, 'SCHL')}. "
        f"Le bail de logement suit le formulaire du {L(TAL_BAIL, 'Tribunal administratif du logement')}. "
        "La vente ne met pas fin aux baux."
    ),
    "cta_text": "Un dossier de plex se lit bail par bail. Apportez les baux et le tableau des loyers dès la première lecture.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>SCHL : {L(SCHL_XLSX, SCHL_XLSX)}</li><li>TAL, bail : {L(TAL_BAIL, TAL_BAIL)}</li><li>TAL, modification du bail : {L(TAL_HAUSSE, TAL_HAUSSE)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("investir-plex-sherbrooke.html", "Investir dans un plex"),
        L("financement-plex-sherbrooke.html", "Financer un plex"),
        L("vendre-immeuble-revenus-sherbrooke.html", "Vendre un immeuble à revenus"),
        L("article-documents-vente-plex.html", "Documents pour vendre un plex"),
    ]),
    "body": f"""
      <h2 {H2}>Ce qu'un bail doit permettre de vérifier</h2>
      <ul {UL}>
        <li>Le loyer, la durée, les services inclus : chauffage, électroménagers, stationnement.</li>
        <li>La date de fin et les avis déjà donnés.</li>
        <li>Le nom des locataires et les logements vacants.</li>
        <li>Les modifications déjà acceptées.</li>
      </ul>
      <p {P}>Le {L(TAL_BAIL, "TAL")} publie les formulaires de bail obligatoires. Un bail maison, sans le formulaire requis, mérite une lecture attentive avant l'offre.</p>
      <h2 {H2}>Revenus : brut, puis net</h2>
      <p {P}>Additionnez les loyers des baux, pas un loyer de marché imaginé. Soustrayez taxes, assurances, énergie si elle est au dossier, entretien et vacance. Le prix médian des plex, 544 500 $ au 3e trimestre 2026 dans la région métropolitaine, ne dit pas le revenu de l'immeuble. {SRC_APCIQ}</p>
      <p {P}>En octobre 2026, le taux d'inoccupation était de 2,5 % et le loyer moyen d'un deux-chambres de 1 114 $, selon la SCHL. Un logement loué sous ou au-dessus de cette moyenne se lit dans son bail, pas dans la moyenne.</p>
      <h2 {H2}>Hausse de loyer : les délais du TAL</h2>
      <p {P}>Le bail se reconduit. Pour augmenter le loyer ou modifier une condition, le locateur donne un avis écrit. Selon le {L(TAL_HAUSSE, "TAL")}, pour un bail de 12 mois ou plus, l'avis se transmet entre 3 et 6 mois avant la fin du bail. Le locataire a un mois pour répondre. S'il refuse, il peut rester, et le Tribunal peut fixer le loyer.</p>
      <h2 {H2}>Liste avant l'offre</h2>
      <ol {OL}>
        <li>Un bail pour chaque logement loué.</li>
        <li>Tableau des loyers et des soldes.</li>
        <li>Dépenses des 12 derniers mois, si elles sont disponibles.</li>
        <li>Avis de modification en cours.</li>
        <li>Travaux connus qui touchent un logement loué.</li>
      </ol>
    """,
})

# 7 fonds de prévoyance
_f = faq([
    ("Qu'est-ce que le fonds de prévoyance?",
     "C'est la réserve du syndicat pour les réparations majeures et les remplacements des parties communes. Un fonds bas peut mener à une cotisation spéciale."),
    ("Qu'est-ce que l'étude du fonds de prévoyance?",
     "Une étude qui recommande le montant du fonds et les sommes à y verser. Depuis le 14 août 2025, les syndicats doivent l'obtenir; le premier délai va jusqu'au 15 août 2028, puis l'étude se refait tous les 5 ans."),
    ("Qu'est-ce que l'attestation du syndicat?",
     "Le document remis au promettant acheteur sur l'état de la copropriété. Le syndicat la remet dans les 15 jours de la demande du vendeur. Elle indique notamment le fonds de prévoyance."),
    ("La Loi 16 change-t-elle ce qu'un acheteur doit lire?",
     "Oui. Le règlement en vigueur depuis le 14 août 2025 impose le carnet d'entretien, l'étude du fonds et un contenu minimal de l'attestation."),
    ("Où voir la liste complète avant d'offrir?",
     "Sur acheter-condo-sherbrooke.html et condo-a-vendre-sherbrooke.html."),
])
add({
    "slug": "fonds-prevoyance-condo-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Fonds de prévoyance et Loi 16 : quoi vérifier avant d'acheter un condo à Sherbrooke?",
    "title": "Fonds de prévoyance condo à Sherbrooke",
    "description": "Fonds de prévoyance, étude du fonds et attestation du syndicat avant d'acheter un condo à Sherbrooke. Sources Québec.ca, Code civil et APCIQ.",
    "cta_href": "acheter-condo-sherbrooke.html",
    "cta_label": "Voir quoi vérifier avant d'offrir",
    "en_bref": (
        f"Avant d'acheter un condo à Sherbrooke, lisez le fonds de prévoyance, l'étude qui le fixe et l'attestation du syndicat. "
        f"Depuis le 14 août 2025, les syndicats doivent obtenir un carnet d'entretien et une étude du fonds de prévoyance; le premier délai va jusqu'au 15 août 2028, selon {L(QC_COPRO, 'Québec.ca')}. "
        f"Au 3e trimestre 2026, le prix médian d'une copropriété était de 327 000 $ dans la région métropolitaine, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Un fonds insuffisant peut mener à une hausse des charges ou à une cotisation spéciale."
    ),
    "cta_text": "Demandez l'attestation, l'étude du fonds si elle existe, et les procès-verbaux avant la fin des délais de votre offre.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>Québec.ca, mesures copropriétés : {L(QC_COPRO, QC_COPRO)}</li><li>Code civil, art. 1068.1 : {L(CCQ_1068, CCQ_1068)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("acheter-condo-sherbrooke.html", "Acheter un condo : quoi vérifier"),
        L("condo-a-vendre-sherbrooke.html", "Condo à vendre Sherbrooke"),
        L("article-copropriete-documents-quebec.html", "Documents de copropriété"),
        L("article-condo-sherbrooke.html", "Condo à Sherbrooke"),
    ]),
    "body": f"""
      <h2 {H2}>Trois documents, trois rôles</h2>
      {table(
        ["Document", "À quoi il sert", "Délai ou fréquence"],
        [
            ["Carnet d'entretien", "Travaux faits et à faire sur 25 ans", "Première production : délai jusqu'au 15 août 2028"],
            ["Étude du fonds de prévoyance", "Montant à garder en réserve et cotisations", "Tous les 5 ans après la première étude"],
            ["Attestation du syndicat", "Portrait remis au promettant acheteur", "15 jours après la demande du vendeur"],
        ],
      )}
      {src_note("Source : " + L(QC_COPRO, "Gouvernement du Québec, mesures applicables aux copropriétés divises") + ", page mise à jour le 15 décembre 2026.")}
      <h2 {H2}>Ce que l'attestation doit contenir</h2>
      <p {P}>Selon Québec.ca, l'attestation indique notamment le montant actuel du fonds de prévoyance, la somme qui devrait être disponible selon l'étude la plus récente, les charges des trois dernières années, les assurances, les sinistres, les travaux faits et prévus, et les litiges. L'obligation est liée à l'{L(CCQ_1068, "article 1068.1 du Code civil")}.</p>
      <h2 {H2}>Si le fonds est insuffisant</h2>
      <p {P}>Après la première étude, le conseil d'administration a au plus 30 jours après l'assemblée annuelle pour fixer les sommes à verser. Si le fonds ne couvre pas les travaux prévus, les contributions doivent être ajustées, avec au plus 10 ans pour renflouer le fonds, selon Québec.ca. Pour l'acheteur, cela peut vouloir dire une hausse de charges après l'achat.</p>
      <h2 {H2}>Le prix du condo ne dit pas l'état du fonds</h2>
      <p {P}>Au 3e trimestre 2026, le prix médian d'une copropriété était de 327 000 $ et le délai moyen de 77 jours, dans la région métropolitaine. {SRC_APCIQ} Deux condos au même prix peuvent avoir des fonds très différents.</p>
      <h2 {H2}>Liste avant d'offrir</h2>
      <ol {OL}>
        <li>Attestation datée et signée.</li>
        <li>Étude du fonds : obtenue, en cours, ou pas encore commandée.</li>
        <li>Carnet d'entretien, s'il existe déjà.</li>
        <li>Procès-verbaux et cotisations spéciales votées ou discutées.</li>
        <li>Budget des charges, distinct du prix d'achat.</li>
      </ol>
    """,
})

# 8 contrat exclusif
_f = faq([
    ("Qu'est-ce qu'un contrat de courtage exclusif?",
     "Un contrat par lequel un seul courtier ou une seule agence est retenu pour vendre l'immeuble. Pendant sa durée, les autres titulaires doivent s'abstenir de solliciter le client."),
    ("Quelle est la durée du contrat?",
     "La date et l'heure d'expiration doivent être inscrites avant la signature. Si elles manquent, le contrat de vente d'un immeuble résidentiel de moins de 5 logements prend fin 30 jours après sa conclusion, selon l'OACIQ."),
    ("Peut-on annuler dans les premiers jours?",
     "Oui. En matière résidentielle, le client peut résilier dans les trois jours suivant la réception du contrat signé. C'est le droit de dédit."),
    ("Peut-on changer de courtier plus tard?",
     "En principe, le contrat peut être résilié par le vendeur, sauf s'il a été rendu non résiliable. Des frais peuvent être dus. Lisez la clause avant de signer."),
    ("Que se passe-t-il après la fin du contrat?",
     "Si le contrat était exclusif, une rétribution peut encore être due si la vente survient dans les 180 jours avec une personne intéressée pendant le contrat, sauf nouveau contrat exclusif de bonne foi."),
])
add({
    "slug": "contrat-courtage-exclusif-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Contrat de courtage exclusif à Sherbrooke : durée, questions et fin du contrat",
    "title": "Contrat de courtage exclusif à Sherbrooke",
    "description": "Contrat de courtage exclusif à Sherbrooke : durée écrite, droit de dédit de 3 jours, questions à poser et fin du contrat. Sources OACIQ et APCIQ.",
    "en_bref": (
        f"À Sherbrooke comme ailleurs au Québec, le contrat de courtage exclusif de vente retient un seul courtier, pour une durée écrite avant la signature. "
        f"Selon l'{L(OACIQ_DUREE, 'OACIQ')}, si la date d'expiration manque, le contrat de vente d'un immeuble résidentiel de moins de 5 logements prend fin 30 jours après sa conclusion. "
        f"Le client peut résilier dans les trois jours suivant la réception du contrat signé. "
        f"Au 3e trimestre 2026, une unifamiliale de la Ville de Sherbrooke se vendait en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')} : la durée du contrat se discute avec ce délai en tête, sans le confondre avec une promesse de vente."
    ),
    "cta_text": "Avant de signer, faites lire la durée, la rétribution, le partage et les conditions de résiliation. Un avis de valeur peut précéder le contrat.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>OACIQ, durée du contrat : {L(OACIQ_DUREE, OACIQ_DUREE)}</li><li>OACIQ, résiliation : {L(OACIQ_RESIL, OACIQ_RESIL)}</li><li>OACIQ, contrat de courtage vente : {L(OACIQ_CC, OACIQ_CC)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("comment-choisir-courtier-immobilier-sherbrooke.html", "Choisir un courtier"),
        L("combien-coute-courtier-immobilier-sherbrooke.html", "Coût d'un courtier"),
        L("vendre.html", "Vendre une propriété"),
        L(OACIQ_REG, "Registre de l'OACIQ"),
    ]),
    "body": f"""
      <h2 {H2}>Exclusif ou non exclusif</h2>
      <p {P}>Dans un contrat exclusif, le courtier est le seul à offrir ses services pour la vente. Dans un contrat non exclusif, le vendeur peut aussi passer par une autre agence. L'{L(OACIQ_DUREE, "OACIQ")} décrit cette différence. La plupart des mises en marché résidentielles se font avec un contrat exclusif : lisez quand même ce que vous signez.</p>
      <h2 {H2}>Durée</h2>
      <p {P}>La durée s'écrit par une date et une heure d'expiration, avant la signature. On ne peut pas écrire « jusqu'à la vente ». Si rien n'est inscrit, le contrat de vente d'un immeuble principalement résidentiel de moins de 5 logements prend fin 30 jours après sa conclusion.</p>
      <h2 {H2}>Questions à poser avant de signer</h2>
      <ol {OL}>
        <li>Quelle est la date et l'heure de fin?</li>
        <li>Le contrat est-il résiliable, ou une clause le rend-il non résiliable?</li>
        <li>Quelle rétribution, taxes en sus, et quel partage avec un courtier collaborateur?</li>
        <li>Quels frais restent dus si je mets fin au contrat?</li>
        <li>La clause des 180 jours s'applique-t-elle après la fin?</li>
        <li>Le permis du courtier est-il valide au {L(OACIQ_REG, "registre de l'OACIQ")}?</li>
      </ol>
      <h2 {H2}>Droit de dédit et résiliation</h2>
      <p {P}>Selon l'{L(OACIQ_RESIL, "OACIQ")}, le vendeur peut résilier dans les trois jours suivant la réception du contrat signé, par avis écrit. Ensuite, le contrat est en principe résiliable par le vendeur, sauf stipulation contraire. Le vendeur peut alors devoir payer les frais engagés. Si le contrat est rendu non résiliable, il faut l'accord du courtier. Le courtier doit vous expliquer ce droit avant la signature.</p>
      <h2 {H2}>Après la fin</h2>
      <p {P}>Si le contrat était exclusif et que l'immeuble est vendu dans les 180 jours à une personne intéressée pendant le contrat, une rétribution peut encore être due, sauf si vous avez conclu de bonne foi un nouveau contrat exclusif avec un autre courtier.</p>
      <p {P}>Pour le montant : {L("combien-coute-courtier-immobilier-sherbrooke.html", "combien coûte un courtier à Sherbrooke")}. Pour le choix de la personne : {L("comment-choisir-courtier-immobilier-sherbrooke.html", "comment choisir un courtier")}.</p>
    """,
})

# 9 frais de vente
_f = faq([
    ("Combien coûte vraiment la vente d'une maison à Sherbrooke?",
     "Il n'y a pas un total unique. Les postes habituels sont la rétribution du courtier si vous en avez un, la pénalité hypothécaire s'il y a lieu, le certificat de localisation, les ajustements et parfois des correctifs. Chaque montant se confirme par écrit."),
    ("La rétribution est-elle un pourcentage fixe?",
     "Non. L'OACIQ indique qu'elle se négocie et s'inscrit au contrat."),
    ("Qui paie la taxe de bienvenue?",
     "L'acheteur, pas le vendeur."),
    ("La pénalité hypothécaire est-elle toujours due?",
     "Elle dépend de votre contrat de prêt. Demandez le calcul à votre prêteur. Un transfert est parfois possible."),
    ("Faut-il un nouveau certificat de localisation?",
     "Oui s'il ne montre plus l'état actuel de la propriété."),
])
add({
    "slug": "frais-vente-maison-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Quels frais prévoir pour vendre sa maison à Sherbrooke?",
    "title": "Frais pour vendre sa maison à Sherbrooke",
    "description": "Quels frais prévoir pour vendre sa maison à Sherbrooke? Rétribution, pénalité hypothécaire, certificat et ajustements. Sources OACIQ et ACFC.",
    "en_bref": (
        f"Vendre une maison à Sherbrooke entraîne des frais distincts du prix de vente : rétribution du courtier si vous en retenez un, pénalité hypothécaire selon votre prêt, certificat de localisation, ajustements et parfois des correctifs. "
        f"L'{L(OACIQ_RET, 'OACIQ')} indique que la rétribution se négocie et s'inscrit au contrat; il n'y a pas de tarif unique. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Cette page ne publie pas de total inventé : chaque poste se chiffre sur votre dossier."
    ),
    "cta_text": "Avant d'afficher, listez les frais de votre dossier : solde hypothécaire, pénalité possible, certificat, et rétribution si vous signez un contrat de courtage.",
    "faq": _f, "faq_plain": _f,
    "sources": f'<li>OACIQ, rétribution : {L(OACIQ_RET, OACIQ_RET)}</li><li>ACFC, pénalité hypothécaire : {L(ACFC_PEN, ACFC_PEN)}</li><li>APCIQ : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("combien-coute-courtier-immobilier-sherbrooke.html", "Coût d'un courtier"),
        L("guide-vendeur-estrie.html", "Guide du vendeur"),
        L("article-documents-vente-maison.html", "Documents pour vendre"),
        L("vendre.html", "Vendre une propriété"),
    ]),
    "body": f"""
      <h2 {H2}>Les postes habituels</h2>
      {table(
        ["Poste", "Qui le confirme", "Note"],
        [
            ["Rétribution du courtier", "Contrat de courtage", "Négociée, plus taxes"],
            ["Pénalité hypothécaire", "Votre prêteur", L(ACFC_PEN, "ACFC")],
            ["Radiation de l'hypothèque", "Notaire", "Honoraires et publication"],
            ["Certificat de localisation", "Arpenteur-géomètre", "S'il ne montre plus l'état actuel"],
            ["Correctifs après inspection", "Soumissions", "Se négocient, ne sont pas automatiques"],
            ["Ajustements", "Notaire", "Taxes, combustible"],
            ["Droits de mutation", "Ville", "Payés par l'acheteur"],
        ],
      )}
      <h2 {H2}>Ce qui n'est pas un frais de vente</h2>
      <p {P}>Les droits de mutation sont payés par l'acheteur. Le compte de taxes annuel est ajusté à la date de vente, il n'est pas une taxe de vente. Le prix médian de 450 494 $ au 3e trimestre 2026 sert de repère de marché, pas de base pour inventer un total de frais. {SRC_APCIQ}</p>
      <h2 {H2}>Rétribution</h2>
      <p {P}>Le détail est sur {L("combien-coute-courtier-immobilier-sherbrooke.html", "combien coûte un courtier immobilier à Sherbrooke")}. La rétribution est taxable. Elle est en pratique répartie chez le notaire à l'acte.</p>
      <h2 {H2}>Liste avant de signer</h2>
      <ol {OL}>
        <li>Demander au prêteur le solde et la pénalité.</li>
        <li>Vérifier si le certificat montre l'état actuel.</li>
        <li>Lire la rétribution et les frais de résiliation au contrat.</li>
        <li>Prévoir les ajustements de taxes.</li>
        <li>Garder une réserve pour un correctif possible, sans en inventer le montant.</li>
      </ol>
      <p {P}>Le {L("guide-vendeur-estrie.html", "Guide du vendeur")} reprend les étapes. Les documents sont listés dans {L("article-documents-vente-maison.html", "documents pour vendre une maison")}.</p>
    """,
})
