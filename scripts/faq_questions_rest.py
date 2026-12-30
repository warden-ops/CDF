# -*- coding: utf-8 -*-
"""Remaining question pages (3-12) and hub."""
from faq_questions_content import (
    A, APCIQ, APCIQ_COM, BDC, CCQ_1068, CELIAPP, FIN_CREDIT, H2, L, OL, P,
    QC_COPRO, SCHL_ASSUR, SCHL_RMR, SCHL_XLSX, SECTOR_TABLE, SRC_APCIQ, STATCAN,
    UL, VILLE_MUT, VILLE_ROLE, VILLE_ROLE_PDF, OACIQ_ACHAT, OACIQ_REG, OACIQ_RET,
    src_note, table,
)

MORE_PAGES = []


def add(page):
    MORE_PAGES.append(page)


def faq_pair(items):
    html = items
    plain = [(q, re_sub(a)) for q, a in items]
    return html, plain


def re_sub(html: str) -> str:
    import re
    text = re.sub(r"<[^>]+>", "", html)
    return text.replace("&amp;", "&")


# Page 3
_faq3 = [
    ("Combien de temps pour vendre une maison à Sherbrooke?",
     "Au 3e trimestre 2026, une unifamiliale de la Ville de Sherbrooke s'est vendue en moyenne après 29 jours, et après 33 jours dans la région métropolitaine, selon l'APCIQ par le système Centris."),
    ("Le délai est-il le même à Fleurimont et à Rock Forest?",
     "Non. Au 3e trimestre 2026, le délai moyen des unifamiliales était de 26 jours à Fleurimont et de 31 jours dans Brompton, Rock Forest, Saint-Élie et Deauville."),
    ("Pourquoi Lennoxville n'a-t-il pas de délai publié?",
     "Au 3e trimestre 2026, le nombre de ventes d'unifamiliales à Lennoxville était insuffisant pour publier une statistique fiable, selon l'APCIQ."),
    ("Un condo prend-il plus de temps qu'une maison?",
     "Oui, en moyenne. Au 3e trimestre 2026, les copropriétés de la région métropolitaine se sont vendues en 77 jours, contre 33 jours pour les unifamiliales."),
    ("Le prix demandé change-t-il le délai?",
     "Oui. Un bien aligné sur les ventes récentes du même secteur n'a pas le même parcours qu'un bien affiché nettement au-dessus. Le délai moyen publié ne décrit pas une adresse en particulier."),
    ("Où lire le délai en Estrie, hors Sherbrooke?",
     "Notre article sur le délai de vente en Estrie explique pourquoi une maison à Sherbrooke n'a pas le même calendrier qu'un chalet à Orford."),
]
add({
    "slug": "combien-de-temps-vendre-maison-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Combien de temps pour vendre une maison à Sherbrooke?",
    "title": "Combien de temps pour vendre une maison à Sherbrooke?",
    "description": "Combien de temps pour vendre une maison à Sherbrooke? Délais par secteur au 3e trimestre 2026 : Fleurimont, Les Nations, Rock Forest. Source APCIQ Centris.",
    "en_bref": (
        f"Au 3e trimestre 2026, une unifamiliale de la Ville de Sherbrooke s'est vendue en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Le délai était de 26 jours à Fleurimont, 28 jours dans Les Nations, et 31 jours dans Brompton, Rock Forest, Saint-Élie et Deauville. "
        "Pour Lennoxville, le nombre de ventes du trimestre était insuffisant pour publier un délai. Un condo ou un plex prend en moyenne plus de temps qu'une maison."
    ),
    "cta_text": "Le délai de votre adresse dépend du prix demandé, de l'état du bien et des ventes récentes du même secteur. Un avis de valeur marchande, après une visite, sert à fixer ce prix avant d'afficher.",
    "faq": _faq3,
    "faq_plain": _faq3,
    "sources": f'<li>APCIQ, Baromètre résidentiel, RMR de Sherbrooke, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li><li>APCIQ, communiqué du 14 octobre 2026 : {L(APCIQ_COM, APCIQ_COM)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
        L("article-delai-vente-estrie.html", "Délai de vente en Estrie"),
        L("vendre-rapidement-bon-prix-sherbrooke.html", "Vendre rapidement au bon prix"),
        L("vendre.html", "Vendre une propriété"),
        L("evaluation.html", "Avis de valeur marchande"),
    ]),
    "body": f"""
      <h2 {H2}>Le délai moyen, et ce qu'il ne dit pas</h2>
      <p {P}>Le délai de vente moyen de l'APCIQ compte le nombre de jours entre la signature du contrat de courtage et la vente. Au 3e trimestre 2026, il était de 33 jours pour les unifamiliales de la région métropolitaine, soit 6 jours de moins qu'un an plus tôt, et de 36 jours sur 12 mois. Dans la Ville de Sherbrooke, il était de 29 jours.</p>
      <p {P}>Ce chiffre décrit un ensemble de ventes. Il ne dit pas combien de jours prendra votre maison. Le prix demandé, l'état, les photos, le secteur et le type de bien changent le parcours. Notre article sur le {L("article-delai-vente-estrie.html", "délai de vente en Estrie")} explique pourquoi un chalet à Orford n'a pas le calendrier d'une maison à Sherbrooke.</p>
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Délais par secteur de Sherbrooke</h2>
      <p {P}>L'APCIQ publie quatre secteurs. Jacques-Cartier et Mont-Bellevue sont regroupés dans Les Nations. Magog est dans la région métropolitaine, pas dans la Ville de Sherbrooke.</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ + " Pour Lennoxville, le nombre de ventes du trimestre était insuffisant.")}
      <p {P}>Fleurimont affichait le délai le plus court parmi les secteurs publiés (26 jours) et le prix médian le plus bas (410 000 $). Brompton, Rock Forest, Saint-Élie et Deauville affichaient 31 jours et 478 500 $. Un prix médian plus élevé ne veut pas dire une vente plus lente dans tous les cas : il faut regarder le bien, pas seulement le secteur. Pages utiles : {L("regions/fleurimont.html", "Fleurimont")}, {L("regions/les-nations.html", "Les Nations")}, {L("regions/rock-forest.html", "Rock Forest")}, {L("regions/lennoxville.html", "Lennoxville")}, {L("regions/jacques-cartier.html", "Jacques-Cartier")}, {L("regions/mont-bellevue.html", "Mont-Bellevue")}.</p>
      <h2 {H2}>Maison, condo ou plex</h2>
      {table(
        ["Catégorie, RMR de Sherbrooke", "Délai moyen, 3e trimestre 2026", "Délai, 12 derniers mois"],
        [
            ["Unifamiliale", "33 jours", "36 jours"],
            ["Copropriété", "77 jours", "67 jours"],
            ["Plex (2 à 5 logements)", "54 jours", "46 jours"],
        ],
      )}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Ce qui allonge souvent l'affichage</h2>
      <ul {UL}>
        <li>Un prix demandé nettement au-dessus des ventes closes du même secteur.</li>
        <li>Un dossier incomplet : déclaration du vendeur, certificat de localisation, factures de travaux.</li>
        <li>Des photos ou une présentation qui ne montrent pas l'état réel.</li>
        <li>Un bien dans le haut du marché : 7,7 mois d'inventaire pour les unifamiliales de 720 000 $ et plus, sur 12 mois.</li>
        <li>Un condo ou un plex, dont le bassin d'acheteurs et les documents diffèrent d'une maison.</li>
      </ul>
      <h2 {H2}>Liste courte pour estimer votre calendrier</h2>
      <ol {OL}>
        <li>Quel est le type de bien : maison, condo ou plex?</li>
        <li>Dans quel secteur APCIQ se trouve-t-il?</li>
        <li>Le prix envisagé suit-il des ventes closes récentes?</li>
        <li>Le dossier de vente est-il prêt?</li>
        <li>Avez-vous une date limite liée au prochain logement?</li>
      </ol>
      <p {P}>Pour préparer une vente plus fluide, voyez {L("vendre-rapidement-bon-prix-sherbrooke.html", "comment vendre rapidement au bon prix à Sherbrooke")} et la page {L("vendre.html", "vendre une propriété")}.</p>
    """,
})

_faq4 = [
    ("Comment vérifier le permis d'un courtier?",
     "Consultez le registre des titulaires de permis de l'OACIQ. On y voit le nom, le numéro de permis, l'agence et le droit d'exercice."),
    ("Faut-il choisir le courtier qui propose le prix le plus élevé?",
     "Non. Un prix demandé trop haut par rapport aux ventes closes allonge souvent l'affichage. Demandez sur quelles ventes le prix proposé s'appuie."),
    ("Le courtier doit-il connaître mon secteur?",
     "Oui, c'est utile. Fleurimont, Lennoxville, Rock Forest et Les Nations n'ont pas les mêmes prix médians ni les mêmes délais. Demandez des ventes récentes du même type de bien dans votre secteur."),
    ("Quels documents le courtier doit-il expliquer?",
     "Le contrat de courtage, la rétribution, le partage avec un courtier collaborateur, et les Déclarations du vendeur. L'OACIQ exige que ces éléments soient compris avant de signer."),
    ("Peut-on rencontrer plus d'un courtier?",
     "Oui. Comparez le prix proposé et ses comparables, les services inclus, la durée du contrat et la façon dont les visites et les comptes rendus seront faits."),
    ("Où joindre l'équipe?",
     "Pierre-Olivier Chiasson, 819-919-4631. Bureau : 157, boulevard Jacques-Cartier Sud, Sherbrooke. Les permis se vérifient au registre de l'OACIQ."),
]
add({
    "slug": "comment-choisir-courtier-immobilier-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Comment choisir un courtier immobilier à Sherbrooke?",
    "title": "Comment choisir un courtier immobilier à Sherbrooke?",
    "description": "Comment choisir un courtier immobilier à Sherbrooke? Permis OACIQ, comparables du secteur, questions à poser et contrat de courtage. Sources OACIQ et APCIQ.",
    "en_bref": (
        f"Choisissez un courtier dont le permis est valide au {L(OACIQ_REG, "registre des titulaires de l'OACIQ")}, qui appuie le prix sur des ventes closes de votre secteur, et qui écrit la rétribution au contrat. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 410 000 $ à Fleurimont et de 478 500 $ dans Brompton, Rock Forest, Saint-Élie et Deauville, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Un courtier qui connaît Sherbrooke doit pouvoir expliquer cet écart, pas seulement proposer un chiffre."
    ),
    "cta_text": "Une première rencontre sert à voir les ventes comparables de votre secteur et à poser les questions ci-dessous. L'avis de valeur marchande se prépare après une visite, sans obligation de signer un contrat le jour même.",
    "faq": _faq4,
    "faq_plain": _faq4,
    "sources": f'<li>OACIQ, registre des titulaires : {L(OACIQ_REG, OACIQ_REG)}</li><li>OACIQ, rétribution : {L(OACIQ_RET, OACIQ_RET)}</li><li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("combien-coute-courtier-immobilier-sherbrooke.html", "Combien coûte un courtier"),
        L("agence-immobiliere-sherbrooke.html", "Agence immobilière Sherbrooke"),
        L("pierre-olivier.html", "Pierre-Olivier Chiasson"),
        L("marco.html", "Marco De Francesco"),
        L("jade.html", "Jade Sirois"),
        L("vendre.html", "Vendre une propriété"),
    ]),
    "body": f"""
      <h2 {H2}>Vérifier le permis avant le reste</h2>
      <p {P}>Au Québec, il faut un permis de l'OACIQ pour agir comme courtier immobilier. Le {L(OACIQ_REG, "registre des titulaires")} permet de vérifier l'identité, le numéro de permis, l'agence et le droit d'exercice. Pierre-Olivier Chiasson (H4199), Marco De Francesco (H3493) et Jade Sirois (J8023) exercent chez RE/MAX D'ABORD (permis d'agence A3106).</p>
      <h2 {H2}>Le prix proposé doit s'appuyer sur des ventes closes</h2>
      <p {P}>Demandez les ventes retenues : même type de bien, même secteur, dates récentes. Un bungalow de Fleurimont ne se compare pas à une maison de Lennoxville. Au 3e trimestre 2026, le prix médian de l'unifamiliale était de 410 000 $ à Fleurimont, 442 500 $ dans Les Nations, et 478 500 $ dans Brompton, Rock Forest, Saint-Élie et Deauville. {SRC_APCIQ}</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Questions à poser</h2>
      <ol {OL}>
        <li>Quelles ventes comparables justifient le prix proposé?</li>
        <li>Quelle est la rétribution, taxes en sus, et que couvre-t-elle?</li>
        <li>Y a-t-il un partage avec le courtier de l'acheteur?</li>
        <li>Qui fera les visites, et comment recevrez-vous les comptes rendus?</li>
        <li>Quelle est la durée du contrat, et comment y mettre fin?</li>
        <li>Avez-vous déjà vendu ce type de bien dans ce secteur : maison, condo, plex?</li>
      </ol>
      <h2 {H2}>Lire le contrat avant de signer</h2>
      <p {P}>Le contrat de courtage écrit la durée, le prix demandé, la rétribution et les obligations de chaque partie. L'{L(OACIQ_RET, "OACIQ")} rappelle que le courtier doit vous dévoiler par écrit les conditions de sa rétribution, y compris le partage offert aux courtiers qui collaboreront. Pour le détail du coût : {L("combien-coute-courtier-immobilier-sherbrooke.html", "combien coûte un courtier immobilier à Sherbrooke")}.</p>
      <h2 {H2}>Maison, condo, plex : le bon interlocuteur</h2>
      <p {P}>Une maison unifamiliale, un condo et un plex ne se vendent pas avec le même dossier. Pour un plex, les baux et les revenus comptent autant que la cuisine. Pour un condo, les documents du syndicat comptent. L'équipe réunit des courtiers résidentiels et commerciaux. Les profils : {L("pierre-olivier.html", "Pierre-Olivier Chiasson")}, {L("marco.html", "Marco De Francesco")}, {L("jade.html", "Jade Sirois")}. L'agence est présentée sur {L("agence-immobiliere-sherbrooke.html", "agence immobilière à Sherbrooke")}.</p>
      <h2 {H2}>Liste de vérification</h2>
      <ul {UL}>
        <li>Permis valide au registre de l'OACIQ.</li>
        <li>Prix appuyé sur des ventes closes du secteur.</li>
        <li>Rétribution et services écrits au contrat.</li>
        <li>Plan de mise en marché adapté au type de bien.</li>
        <li>Comptes rendus de visites prévus.</li>
      </ul>
    """,
})

_faq5 = [
    ("Peut-on vendre sans courtier à Sherbrooke?",
     "Oui. La vente sans courtier est permise. Le vendeur assume alors le prix, les visites, les clauses et le suivi jusqu'au notaire."),
    ("DuProprio remplace-t-il un courtier?",
     "DuProprio est un service de vente par le propriétaire. Ce n'est pas un courtier titulaire d'un permis de l'OACIQ qui vous représente. Les obligations de déclaration du vendeur et le rôle du notaire demeurent."),
    ("La vente sans courtier coûte-t-elle moins cher?",
     "Il n'y a pas de rétribution de courtage. D'autres coûts restent : publicité, photos, documents, temps, et parfois un prix de vente plus bas si le dossier ou le prix demandé sont mal calibrés. Aucun chiffre local publié ne mesure cet écart pour Sherbrooke."),
    ("Faut-il quand même une évaluation?",
     "Oui, c'est utile. Sans ventes comparables closes, le prix demandé se fixe souvent trop haut ou trop bas. Un avis de valeur marchande peut se demander même si vous vendez ensuite sans courtier."),
    ("Qui rédige la promesse d'achat en vente sans courtier?",
     "Les formulaires de l'OACIQ sont conçus pour les transactions avec courtier. En vente sans courtier, le notaire joue un rôle central. Faites relire les clauses avant de signer."),
    ("Quand la vente avec courtier se discute-t-elle encore?",
     "Quand le bien est atypique, occupé, en copropriété, ou quand vous n'avez pas trois ventes récentes du même type dans votre secteur. Voyez aussi notre article courtier ou vente libre."),
]
add({
    "slug": "vendre-sans-courtier-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Vendre sans courtier (DuProprio) ou avec un courtier à Sherbrooke?",
    "title": "Vendre sans courtier ou avec un courtier à Sherbrooke?",
    "description": "Vendre sans courtier (DuProprio) ou avec un courtier à Sherbrooke? Prix, clauses, délais et rétribution. Sources OACIQ et APCIQ, 3e trimestre 2026.",
    "en_bref": (
        f"Vous pouvez vendre sans courtier, y compris via un service comme DuProprio. Au 3e trimestre 2026, les unifamiliales de la Ville de Sherbrooke se sont vendues en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"Avec un courtier, la rétribution se négocie et s'écrit au contrat, selon l'{L(OACIQ_RET, 'OACIQ')}. "
        "Sans courtier, vous gardez cette rétribution, et vous assumez le prix, les visites, les clauses et le suivi. Le bon choix dépend de votre dossier, de votre temps et de votre connaissance des ventes récentes du secteur."
    ),
    "cta_text": "Même si vous pensez vendre sans courtier, un avis de valeur marchande aide à fixer un prix aligné sur les ventes closes. Vous décidez ensuite du mode de vente.",
    "faq": _faq5,
    "faq_plain": _faq5,
    "sources": f'<li>OACIQ, rétribution : {L(OACIQ_RET, OACIQ_RET)}</li><li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("article-courtier-ou-vente-libre.html", "Courtier ou vente libre"),
        L("combien-coute-courtier-immobilier-sherbrooke.html", "Combien coûte un courtier"),
        L("vendre.html", "Vendre une propriété"),
        L("article-declaration-vendeur.html", "Déclaration du vendeur"),
        L("evaluation.html", "Avis de valeur marchande"),
    ]),
    "body": f"""
      <h2 {H2}>Deux façons de vendre, deux charges de travail</h2>
      <p {P}>Vendre sans courtier veut dire fixer le prix, diffuser l'annonce, tenir les visites, lire les offres et suivre les conditions jusqu'au notaire. Un service comme DuProprio peut aider à afficher. Il ne remplace pas la lecture des ventes closes, ni la négociation des clauses.</p>
      <p {P}>Vendre avec un courtier veut dire confier ces étapes dans le cadre d'un contrat de courtage, contre une rétribution négociée. L'{L(OACIQ_RET, "OACIQ")} précise que cette rétribution n'a pas de tarif réglementé. Le détail est sur {L("combien-coute-courtier-immobilier-sherbrooke.html", "combien coûte un courtier immobilier à Sherbrooke")}.</p>
      <p {P}>Notre article {L("article-courtier-ou-vente-libre.html", "courtier ou vente libre")} compare les deux voies en Estrie. Cette page répond à la question pour Sherbrooke, avec les chiffres du 3e trimestre 2026.</p>
      <h2 {H2}>Ce que le marché local change</h2>
      <p {P}>Au 3e trimestre 2026, 436 unifamiliales se sont vendues dans la région métropolitaine, en 33 jours en moyenne. Dans la Ville de Sherbrooke, le délai était de 29 jours et le prix médian de 450 494 $. Un marché encore actif punit vite un prix trop haut : les acheteurs comparent. {SRC_APCIQ}</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Comparaison pratique</h2>
      {table(
        ["Sujet", "Sans courtier", "Avec courtier"],
        [
            ["Prix demandé", "Vous le fixez, idéalement sur des ventes closes", "Le courtier propose un prix après comparables et visite"],
            ["Visites", "Vous les organisez", "Le courtier les organise et rend compte"],
            ["Offres et clauses", "Vous les lisez, avec le notaire", "Le courtier vous accompagne dans la négociation"],
            ["Rétribution", "Pas de rétribution de courtage", "Négociée et écrite au contrat, plus taxes"],
            ["Documents", "Déclaration du vendeur, certificat, taxes, factures", "Les mêmes documents, préparés avec le courtier"],
        ],
      )}
      <h2 {H2}>Quand la vente sans courtier se discute</h2>
      <ul {UL}>
        <li>Vous avez déjà un acheteur identifié, et un notaire pour les clauses.</li>
        <li>Vous pouvez citer des ventes récentes du même type de bien dans votre secteur.</li>
        <li>Vous avez le temps pour les visites, y compris en semaine.</li>
        <li>Le bien est simple : pas de bail en cours, pas de copropriété complexe, pas de travaux majeurs non documentés.</li>
      </ul>
      <h2 {H2}>Quand un courtier se discute davantage</h2>
      <ul {UL}>
        <li>Vous ne pouvez pas citer trois ventes récentes du même type dans votre secteur.</li>
        <li>Le bien est un condo, un plex, ou une maison avec des travaux à expliquer.</li>
        <li>Vous devez vendre et acheter dans le même calendrier.</li>
        <li>Vous habitez hors de Sherbrooke, par exemple à Magog, et les visites sont plus difficiles à tenir.</li>
      </ul>
      <p {P}>Dans tous les cas, la {L("article-declaration-vendeur.html", "déclaration du vendeur")} et le certificat de localisation restent au dossier. Les étapes complètes sont sur {L("vendre.html", "vendre une propriété")}.</p>
    """,
})

_faq6 = [
    ("Quels documents pour vendre un plex à Sherbrooke?",
     "Baux, tableau des loyers, dépenses, taxes, déclaration du vendeur, certificat de localisation, et factures de travaux. La liste détaillée est dans notre article sur les documents pour vendre un plex."),
    ("Qu'est-ce que le MRB?",
     "Le multiplicateur de revenus bruts divise le prix par les revenus bruts annuels. Il ignore les taxes, l'assurance, l'entretien et la vacance. Deux immeubles au même MRB peuvent avoir des revenus nets très différents."),
    ("Qu'est-ce que le TGA?",
     "Le taux global d'actualisation relie le revenu net d'exploitation au prix. On le lit avec des ventes comparables. Cette page n'affiche pas un TGA unique pour Sherbrooke : aucun chiffre public récent n'a été retenu ici."),
    ("La vente met-elle fin aux baux?",
     "Non. La vente ne met pas fin aux baux. Les visites demandent un avis au locataire. Le détail est dans le guide pour vendre un plex à Sherbrooke."),
    ("Quel était le prix médian d'un plex au 3e trimestre 2026?",
     "544 500 $ dans la région métropolitaine de Sherbrooke, en baisse de 1 % sur un an, avec un délai moyen de 54 jours, selon l'APCIQ par le système Centris."),
    ("Où trouver le guide plex de l'équipe?",
     "Le guide vendeur est sur plex-sherbrooke.html. Le site vendremonplex.com présente aussi l'approche de l'équipe pour les immeubles à revenus."),
]
add({
    "slug": "vendre-immeuble-revenus-sherbrooke.html",
    "author": "marco",
    "kicker": "Vendre",
    "h1": "Comment vendre un immeuble à revenus ou un multilogement à Sherbrooke?",
    "title": "Vendre un immeuble à revenus à Sherbrooke?",
    "description": "Comment vendre un immeuble à revenus ou un multilogement à Sherbrooke? Baux, MRB, documents et marché des plex. Sources APCIQ, SCHL et pages plex de l'équipe.",
    "en_bref": (
        f"Pour vendre un plex ou un immeuble à revenus à Sherbrooke, le dossier locatif compte autant que le bâtiment : baux, loyers, dépenses et état. "
        f"Au 3e trimestre 2026, le prix médian des plex de 2 à 5 logements était de 544 500 $ dans la région métropolitaine, avec un délai moyen de 54 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"Le taux d'inoccupation des appartements locatifs était de 2,5 % en octobre 2026, selon la {L(SCHL_XLSX, 'SCHL')}. "
        "Le prix de votre immeuble se lit aux baux réels et aux ventes semblables, pas à la médiane seule."
    ),
    "cta_text": "Pour un immeuble à revenus, l'avis de valeur marchande s'appuie sur les baux, les dépenses et les ventes de plex comparables. Préparez le tableau des loyers avant la visite.",
    "faq": _faq6,
    "faq_plain": _faq6,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li><li>SCHL, enquête locative Sherbrooke 2026 : {L(SCHL_XLSX, SCHL_XLSX)}</li><li>SCHL, rapport sur le marché locatif : {L(SCHL_RMR, SCHL_RMR)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("plex-sherbrooke.html", "Vendre un plex à Sherbrooke"),
        L("plex-a-vendre-sherbrooke.html", "Plex à vendre"),
        L("article-documents-vente-plex.html", "Documents pour vendre un plex"),
        L("article-vendre-plex-sherbrooke.html", "Vendre un plex : loyers et prix"),
        L("https://vendremonplex.com/", "vendremonplex.com"),
        L("investir-plex-sherbrooke.html", "Investir dans un plex"),
    ]),
    "body": f"""
      <h2 {H2}>Plex, multilogement, immeuble à revenus</h2>
      <p {P}>Chez Centris, un plex compte de 2 à 5 logements. Un immeuble de 6 logements et plus n'est pas dans cette catégorie. Dans les deux cas, l'acheteur lit les revenus, les baux et l'état du bâtiment. Le guide vendeur de l'équipe est sur {L("plex-sherbrooke.html", "vendre un plex à Sherbrooke")}. L'approche plex est aussi présentée sur {L("https://vendremonplex.com/", "vendremonplex.com")}.</p>
      <h2 {H2}>Le marché des plex au 3e trimestre 2026</h2>
      <p {P}>Dans la région métropolitaine, 54 plex se sont vendus au 3e trimestre 2026, en baisse de 25 % sur un an. Le prix médian était de 544 500 $, en baisse de 1 %. Sur 12 mois, le prix médian était de 525 000 $, en hausse de 5 %. Un seul trimestre peut varier quand le nombre de ventes est plus petit. {SRC_APCIQ}</p>
      <p {P}>Côté locatif, le taux d'inoccupation des appartements d'initiative privée était de 2,5 % en octobre 2026, et le loyer moyen d'un deux-chambres de 1 114 $, selon la {L(SCHL_XLSX, "SCHL")}. Ce n'est pas le loyer de chaque duplex.</p>
      <h2 {H2}>MRB, MRN et TGA</h2>
      <p {P}>Le multiplicateur de revenus bruts (MRB) est le prix divisé par les revenus bruts annuels. Le multiplicateur de revenus nets (MRN) divise le prix par le revenu qui reste après les dépenses. Le taux global d'actualisation (TGA) relie le revenu net d'exploitation au prix. Ces ratios se lisent avec les baux réels et des ventes comparables. Le guide {L("plex-sherbrooke.html", "plex à Sherbrooke")} donne un exemple de calcul. Cette page n'invente pas un TGA de marché pour Sherbrooke.</p>
      <h2 {H2}>Documents à réunir</h2>
      <ul {UL}>
        <li>Tous les baux, avenants et avis de reconduction.</li>
        <li>Tableau des loyers, dépôts et logements vacants.</li>
        <li>Taxes municipales et scolaires, assurances, dépenses d'énergie si elles sont au dossier.</li>
        <li>Déclaration du vendeur, certificat de localisation, factures de travaux.</li>
        <li>Liste des travaux faits et à faire : toiture, fenêtres, chauffage, entrées électriques.</li>
      </ul>
      <p {P}>Liste commentée : {L("article-documents-vente-plex.html", "documents pour vendre un plex")}. Vue d'ensemble : {L("article-vendre-plex-sherbrooke.html", "vendre un plex à Sherbrooke")}.</p>
      <h2 {H2}>Secteurs et occupation</h2>
      <p {P}>Un duplex à Mont-Bellevue, un triplex dans Les Nations et un plex à Fleurimont n'attirent pas les mêmes acheteurs. Lennoxville a un parc locatif lié aux études. Magog a un autre marché. Si vous occupez un logement, dites-le : l'offre devra le traiter. Les visites se font avec un avis au locataire.</p>
      <h2 {H2}>Étapes</h2>
      <ol {OL}>
        <li>Réunir baux, loyers et dépenses.</li>
        <li>Faire préparer un avis de valeur marchande après visite.</li>
        <li>Photographier tous les logements et les parties communes.</li>
        <li>Mettre en marché auprès d'acheteurs occupants et d'investisseurs.</li>
        <li>Négocier prix, conditions, et date d'ajustement des loyers chez le notaire.</li>
      </ol>
      <p {P}>Pour acheter plutôt que vendre : {L("investir-plex-sherbrooke.html", "investir dans un plex à Sherbrooke")} et {L("plex-a-vendre-sherbrooke.html", "plex à vendre à Sherbrooke")}.</p>
    """,
})

_faq7 = [
    ("L'évaluation municipale est-elle le prix de vente?",
     "Non. Elle sert d'abord à calculer les taxes. À Sherbrooke, le rôle 2025-2026-2027 est en vigueur depuis le 1er janvier 2025, avec des valeurs établies selon le marché au 1er juillet 2023."),
    ("Quelle était la valeur moyenne d'une unifamiliale au rôle 2025?",
     "415 677 $, selon la présentation du dépôt du rôle d'évaluation foncière 2025-2026-2027 de la Ville de Sherbrooke. C'est une moyenne au rôle, pas un prix de vente."),
    ("Quel était le prix médian de vente d'une unifamiliale?",
     "Au 3e trimestre 2026, 450 494 $ dans la Ville de Sherbrooke, selon l'APCIQ par le système Centris. Médiane de vente et moyenne au rôle ne mesurent pas la même chose, ni la même date."),
    ("Pourquoi les deux chiffres divergent-ils?",
     "Le rôle est périodique et reste en vigueur trois ans. Le marché, lui, bouge. L'état, les travaux et le secteur font aussi diverger une adresse de la moyenne."),
    ("Un courtier fait-il une évaluation agréée?",
     "Non. Un courtier prépare un avis de valeur marchande. L'évaluation agréée est signée par un évaluateur agréé, souvent pour un financement, une succession ou un litige."),
    ("Où consulter le rôle de ma propriété?",
     "Sur le site de la Ville de Sherbrooke, page Rôle d'évaluation. Pour un avis de valeur marchande, voyez evaluation.html."),
]
add({
    "slug": "evaluation-municipale-valeur-marchande-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Évaluation municipale vs valeur marchande à Sherbrooke : quelle différence?",
    "title": "Évaluation municipale vs valeur marchande à Sherbrooke",
    "description": "Évaluation municipale vs valeur marchande à Sherbrooke : le rôle 2025, le prix médian 2026 et l'avis d'un courtier. Sources Ville de Sherbrooke et APCIQ.",
    "en_bref": (
        f"L'évaluation municipale sert d'abord à calculer les taxes. À Sherbrooke, le rôle 2025-2026-2027 est en vigueur depuis le 1er janvier 2025, et la valeur moyenne d'une résidence unifamiliale y était de 415 677 $, selon la {L(VILLE_ROLE_PDF, 'Ville de Sherbrooke')}. "
        f"Au 3e trimestre 2026, le prix médian de vente d'une unifamiliale dans la Ville était de 450 494 $, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Ces deux chiffres ne mesurent pas la même chose, ni la même date. La valeur marchande d'une adresse se lit dans les ventes closes récentes, pas dans le compte de taxes seul."
    ),
    "cta_text": "Pour connaître la valeur marchande de votre propriété, un avis préparé par un courtier après une visite s'appuie sur des ventes comparables. Ce n'est pas une évaluation agréée, et ce n'est pas le chiffre du rôle.",
    "faq": _faq7,
    "faq_plain": _faq7,
    "sources": f'<li>Ville de Sherbrooke, rôle d évaluation : {L(VILLE_ROLE, VILLE_ROLE)}</li><li>Ville de Sherbrooke, dépôt du rôle 2025 : {L(VILLE_ROLE_PDF, VILLE_ROLE_PDF)}</li><li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("evaluation.html", "Avis de valeur marchande"),
        L("article-evaluation-marchande-estrie.html", "Évaluation marchande vs municipale"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
        L("vendre.html", "Vendre une propriété"),
        L("article-taxes-municipales-2027-pourquoi-villes-taxent.html", "Taxes municipales 2027"),
    ]),
    "body": f"""
      <h2 {H2}>Trois documents, trois rôles</h2>
      {table(
        ["Document", "Qui le prépare", "À quoi il sert"],
        [
            ["Évaluation municipale", "Ville, évaluateurs agréés du rôle", "Calcul des taxes; droits de mutation avec le facteur comparatif"],
            ["Avis de valeur marchande", "Courtier, après visite", "Prix demandé ou offre, selon les ventes closes"],
            ["Évaluation agréée", "Évaluateur agréé", "Financement, succession, partage ou litige"],
        ],
      )}
      <p {P}>La page {L("evaluation.html", "évaluation maison Sherbrooke")} explique l'avis de l'équipe. L'article {L("article-evaluation-marchande-estrie.html", "évaluation marchande vs municipale")} pose la distinction pour l'Estrie. Cette page répond à la question pour Sherbrooke, avec les chiffres du rôle et du marché.</p>
      <h2 {H2}>Ce que dit le rôle de Sherbrooke</h2>
      <p {P}>La {L(VILLE_ROLE, "Ville de Sherbrooke")} indique que le rôle 2025-2026-2027 est en vigueur pour trois ans, sauf modification de la propriété. La valeur réelle a été établie selon les conditions du marché au 1er juillet 2023. Le facteur comparatif pour les droits de mutation en 2026 est de 1,08.</p>
      <p {P}>Selon la {L(VILLE_ROLE_PDF, "présentation du dépôt du rôle")}, 55 971 propriétés ont été évaluées, pour une valeur totale de 33,0 milliards $. La valeur moyenne d'une résidence unifamiliale était de 415 677 $. La valeur moyenne d'un condo était de 306 252 $. Les valeurs des unifamiliales ont augmenté de 57,9 % par rapport au rôle précédent.</p>
      <h2 {H2}>Ce que dit le marché des ventes</h2>
      <p {P}>Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, et de 490 750 $ dans la région métropolitaine, selon l'APCIQ par le système Centris. Le prix médian d'une copropriété était de 327 000 $ dans la région métropolitaine. {SRC_APCIQ}</p>
      <p {P}>On ne soustrait pas 415 677 $ de 450 494 $ pour obtenir « l'écart » d'une maison. L'un est une moyenne au rôle, datée du marché de juillet 2023. L'autre est une médiane de ventes, au 3e trimestre 2026. Une adresse peut être au-dessus ou au-dessous des deux.</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Quand l'écart est plus visible</h2>
      <ul {UL}>
        <li>Après des travaux majeurs non encore reflétés, ou mal décrits, au rôle.</li>
        <li>Pour un plex : le rôle et le marché lisent les revenus, pas seulement la brique.</li>
        <li>Près d'un lac, à Magog ou ailleurs en Estrie, où peu de ventes rendent la moyenne fragile.</li>
        <li>Dans un secteur où le marché a bougé depuis juillet 2023.</li>
      </ul>
      <h2 {H2}>Avant d'afficher un prix</h2>
      <ol {OL}>
        <li>Lire l'évaluation municipale, sans en faire le prix demandé.</li>
        <li>Comparer des ventes closes du même type de bien et du même secteur.</li>
        <li>Faire visiter la propriété.</li>
        <li>Distinguer avis de courtier et évaluation agréée si un prêteur l'exige.</li>
      </ol>
    """,
})

_faq8 = [
    ("Peut-on vendre vite et au bon prix en même temps?",
     "On peut viser les deux, sans promettre un délai. Un prix aligné sur les ventes closes du secteur attire en général plus d'acheteurs qu'un prix trop haut, qui allonge l'affichage."),
    ("Quel délai moyen pour une maison à Sherbrooke?",
     "Au 3e trimestre 2026, 29 jours dans la Ville de Sherbrooke et 33 jours dans la région métropolitaine, pour une unifamiliale, selon l'APCIQ par le système Centris."),
    ("Faut-il baisser le prix après deux semaines?",
     "Pas automatiquement. On lit d'abord le nombre de visites, les commentaires et les ventes concurrentes. Si le trafic qualifié manque, le prix ou la présentation se révisent."),
    ("Le home staging est-il nécessaire?",
     "Pas toujours. Une présentation propre, des photos fidèles et un dossier complet aident. Le staging se discute quand le retour attendu le justifie."),
    ("Un prix trop bas accélère-t-il la vente?",
     "Il peut attirer plus de visites. Il peut aussi laisser de l'argent sur la table. Le bon prix se situe par rapport aux ventes closes, pas par rapport à une formule unique."),
    ("Par où commencer?",
     "Par un avis de valeur marchande après visite, puis le dossier de vente. Les étapes sont sur vendre.html."),
]
add({
    "slug": "vendre-rapidement-bon-prix-sherbrooke.html",
    "author": "po",
    "kicker": "Vendre",
    "h1": "Comment vendre rapidement au bon prix à Sherbrooke?",
    "title": "Vendre rapidement au bon prix à Sherbrooke?",
    "description": "Comment vendre rapidement au bon prix à Sherbrooke? Prix d'inscription, dossier, photos et délais par secteur. Sources APCIQ Centris, 3e trimestre 2026.",
    "en_bref": (
        f"Vendre dans un délai raisonnable, au prix que le marché de votre secteur accepte, commence par un prix d'inscription aligné sur des ventes closes. "
        f"Au 3e trimestre 2026, les unifamiliales de la Ville de Sherbrooke se sont vendues en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Un prix trop haut allonge souvent l'affichage. Un dossier incomplet fait échouer des conditions. Cette page ne promet ni un délai ni un prix : elle décrit les leviers que vous contrôlez."
    ),
    "cta_text": "Le premier levier est le prix. Un avis de valeur marchande, après une visite, le situe parmi les ventes récentes de votre secteur.",
    "faq": _faq8,
    "faq_plain": _faq8,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("combien-de-temps-vendre-maison-sherbrooke.html", "Délai de vente à Sherbrooke"),
        L("article-prix-affiche-vs-vente.html", "Prix affiché et prix de vente"),
        L("article-home-staging.html", "Home staging"),
        L("article-photos-mise-en-marche.html", "Photos de mise en marché"),
        L("vendre.html", "Vendre une propriété"),
        L("evaluation.html", "Avis de valeur marchande"),
    ]),
    "body": f"""
      <h2 {H2}>Le prix d'inscription d'abord</h2>
      <p {P}>Trop haut, le bien s'use sur Centris. Trop bas, vous laissez de l'argent sur la table. Le prix se lit dans les ventes closes du même type de bien et du même secteur. L'évaluation municipale n'est pas ce prix : voyez {L("evaluation-municipale-valeur-marchande-sherbrooke.html", "évaluation municipale vs valeur marchande")}.</p>
      <p {P}>Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 410 000 $ à Fleurimont et de 478 500 $ dans Brompton, Rock Forest, Saint-Élie et Deauville. Un même type de maison n'a donc pas le même point de départ selon le secteur. {SRC_APCIQ}</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Le dossier avant les visites</h2>
      <ul {UL}>
        <li>{L("article-declaration-vendeur.html", "Déclaration du vendeur")}.</li>
        <li>Certificat de localisation à jour.</li>
        <li>Taxes, factures de travaux, certificats déjà obtenus.</li>
        <li>Pour un condo : documents de copropriété.</li>
        <li>Pour un plex : baux et tableau des loyers.</li>
      </ul>
      <p {P}>Liste maison : {L("article-documents-vente-maison.html", "documents pour vendre sa maison")}.</p>
      <h2 {H2}>Présentation et visites</h2>
      <p {P}>Des photos fidèles et une maison lisible aident les acheteurs à se projeter. Voyez {L("article-photos-mise-en-marche.html", "photos et mise en marché")} et {L("article-home-staging.html", "home staging")}. Les visites se tiennent avec des comptes rendus : c'est là qu'on voit si le prix ou la présentation bloquent.</p>
      <h2 {H2}>Lire le marché après la mise en vente</h2>
      <p {P}>Au 3e trimestre 2026, 825 propriétés étaient inscrites dans la région métropolitaine, en hausse de 17 %. Les acheteurs avaient un peu plus de choix qu'un an plus tôt, sans que le marché ait basculé en leur faveur. Dans le haut du marché, 7,7 mois d'inventaire pour les unifamiliales de 720 000 $ et plus, sur 12 mois. {SRC_APCIQ}</p>
      <p {P}>Si les visites qualifiées manquent, on révise le prix ou la présentation. On n'attend pas des mois sans lire les retours. Le délai selon le secteur est sur {L("combien-de-temps-vendre-maison-sherbrooke.html", "combien de temps pour vendre une maison à Sherbrooke")}.</p>
      <h2 {H2}>Liste courte</h2>
      <ol {OL}>
        <li>Prix appuyé sur des ventes closes du secteur.</li>
        <li>Dossier complet avant l'affichage.</li>
        <li>Photos et présentation fidèles.</li>
        <li>Visites et comptes rendus.</li>
        <li>Révision si le marché ne répond pas.</li>
        <li>Négociation des conditions, pas seulement du prix.</li>
      </ol>
      <p {P}>Les étapes complètes : {L("vendre.html", "vendre une propriété")}. Le portrait trimestriel : {L("article-marche-immobilier-sherbrooke.html", "marché immobilier Sherbrooke")}.</p>
    """,
})

_faq9 = [
    ("Par où commencer pour une première maison à Sherbrooke?",
     "Par le budget total : mise de fonds, droits de mutation, notaire, inspection, puis une préautorisation hypothécaire. Ensuite seulement, les visites."),
    ("Quelle mise de fonds minimale?",
     "Selon la SCHL, 5 % pour une propriété de 500 000 $ ou moins. Au-delà, 5 % des premiers 500 000 $ plus 10 % de l'excédent, jusqu'à moins de 1,5 million $."),
    ("Qu'est-ce que la taxe de bienvenue?",
     "C'est le droit de mutation payé par l'acheteur. À Sherbrooke, le calcul suit des tranches publiées par la Ville. Ce n'est pas le compte de taxes annuel."),
    ("Existe-t-il un remboursement pour un premier achat?",
     "Pour un premier achat admissible en 2026, le crédit d'impôt du Québec peut rembourser jusqu'à 5 875 $ de taxe de bienvenue. Les conditions sont dans notre article dédié."),
    ("Le CELIAPP peut-il servir de mise de fonds?",
     "Oui, s'il est ouvert selon les règles de l'ARC et si le retrait sert à une première habitation admissible. Le plafond de cotisation est de 8 000 $ par année et 40 000 $ à vie."),
    ("Où chercher à Sherbrooke?",
     "Selon le budget et le quotidien : Fleurimont, Rock Forest, Les Nations, Lennoxville, Brompton. Magog se compare à part. Les prix médians sont dans l'article marché."),
]
add({
    "slug": "acheter-premiere-maison-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Comment acheter sa première maison à Sherbrooke?",
    "title": "Comment acheter sa première maison à Sherbrooke?",
    "description": "Comment acheter sa première maison à Sherbrooke? Budget, mise de fonds, taxe de bienvenue, programmes et secteurs. Sources SCHL, Ville, APCIQ et ARC.",
    "cta_href": "acheter.html",
    "cta_label": "Parler d'un premier achat",
    "en_bref": (
        f"Pour acheter une première maison à Sherbrooke, commencez par le budget total, pas seulement le prix affiché. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"La mise de fonds minimale est de 5 % pour une propriété de 500 000 $ ou moins, selon la {L(SCHL_ASSUR, 'SCHL')}. "
        f"Ajoutez les droits de mutation, le notaire et l'inspection. Un premier achat admissible en 2026 peut donner droit à un remboursement de taxe de bienvenue jusqu'à 5 875 $."
    ),
    "cta_text": "Un courtier acheteur aide à lire les comparables, les déclarations du vendeur et les conditions de l'offre. La préautorisation hypothécaire vient avant les visites sérieuses.",
    "faq": _faq9,
    "faq_plain": _faq9,
    "sources": "".join([
        f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
        f'<li>SCHL, mise de fonds : {L(SCHL_ASSUR, SCHL_ASSUR)}</li>',
        f'<li>Ville de Sherbrooke, droits de mutation : {L(VILLE_MUT, VILLE_MUT)}</li>',
        f'<li>ARC, CELIAPP : {L(CELIAPP, CELIAPP)}</li>',
        f'<li>Finances Québec, bulletin 2026-2 : {L(FIN_CREDIT, FIN_CREDIT)}</li>',
    ]),
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("article-premiere-maison-estrie.html", "Première maison en Estrie"),
        L("article-schl-premier-acheteur.html", "Mise de fonds et SCHL"),
        L("article-droits-mutation-sherbrooke.html", "Taxe de bienvenue Sherbrooke"),
        L("article-credit-impot-taxe-de-bienvenue.html", "Remboursement de la taxe de bienvenue"),
        L("acheter.html", "Acheter une propriété"),
        L("guide-acheteur-estrie.html", "Guide de l'acheteur"),
    ]),
    "body": f"""
      <h2 {H2}>Le budget total, avant les visites</h2>
      <p {P}>Le prix d'achat n'est qu'une ligne. Ajoutez la mise de fonds, l'assurance prêt si la mise de fonds est sous 20 %, les droits de mutation, le notaire, l'inspection, les ajustements et le déménagement. Notre article sur les {L("article-frais-caches.html", "frais cachés à l'achat")} liste les postes. Le parcours plus large en Estrie est dans {L("article-premiere-maison-estrie.html", "première maison Sherbrooke")} et le {L("guide-acheteur-estrie.html", "Guide de l'acheteur")}.</p>
      <p {P}>Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, et de 327 000 $ pour une copropriété dans la région métropolitaine. Un premier achat peut donc être une maison ou un condo, selon le budget. {SRC_APCIQ}</p>
      <h2 {H2}>Mise de fonds et programmes</h2>
      {table(
        ["Prix d'achat", "Mise de fonds minimale avec assurance prêt"],
        [
            ["500 000 $ ou moins", "5 % du prix"],
            ["De 500 000 $ à 1 499 999 $", "5 % des premiers 500 000 $, plus 10 % de l'excédent"],
            ["1,5 million $ ou plus", "20 %; l'assurance prêt n'est pas offerte"],
        ],
      )}
      {src_note("Source : " + L(SCHL_ASSUR, "SCHL, FAQ assurance prêt hypothécaire") + ". Voyez aussi " + L("article-schl-premier-acheteur.html", "mise de fonds et SCHL") + ".")}
      <p {P}>Le {L(CELIAPP, "CELIAPP")} permet, sous conditions, de cotiser jusqu'à 8 000 $ par année et 40 000 $ à vie, puis de retirer les sommes pour une première habitation admissible. Le RAP peut aussi servir, selon les règles de l'ARC. Votre institution financière confirme votre cas.</p>
      <h2 {H2}>Taxe de bienvenue à Sherbrooke</h2>
      <p {P}>Les droits de mutation se calculent par tranches. Le détail et le calculateur sont sur le site de la {L(VILLE_MUT, "Ville de Sherbrooke")} et dans notre article {L("article-droits-mutation-sherbrooke.html", "taxe de bienvenue Sherbrooke")}. Pour un premier achat admissible en 2026, le crédit d'impôt du Québec peut rembourser jusqu'à 5 875 $ : {L("article-credit-impot-taxe-de-bienvenue.html", "remboursement de la taxe de bienvenue")}.</p>
      <h2 {H2}>Étapes</h2>
      <ol {OL}>
        <li>Établir le budget total, y compris les frais de clôture.</li>
        <li>Obtenir une préautorisation hypothécaire écrite.</li>
        <li>Choisir le type de bien et les secteurs possibles.</li>
        <li>Visiter, lire la déclaration du vendeur, comparer les ventes closes.</li>
        <li>Rédiger une offre avec inspection et financement.</li>
        <li>Signer chez le notaire, puis payer les droits de mutation selon le compte de la Ville.</li>
      </ol>
      <h2 {H2}>Secteurs pour un premier achat</h2>
      <p {P}>Fleurimont affichait un prix médian d'unifamiliale de 410 000 $ au 3e trimestre 2026, Les Nations 442 500 $, et Brompton, Rock Forest, Saint-Élie et Deauville 478 500 $. Lennoxville n'avait pas de médiane trimestrielle publiée. Magog se compare à part, dans la région métropolitaine. {SRC_APCIQ}</p>
      <p {P}>Pages secteur : {L("regions/fleurimont.html", "Fleurimont")}, {L("regions/rock-forest.html", "Rock Forest")}, {L("regions/lennoxville.html", "Lennoxville")}, {L("regions/mont-bellevue.html", "Mont-Bellevue")}. Pour un condo : {L("acheter-condo-sherbrooke.html", "acheter un condo à Sherbrooke")}.</p>
    """,
})

_faq10 = [
    ("Combien coûte un courtier pour un acheteur?",
     "La rétribution se négocie et s'écrit au contrat de courtage achat. L'OACIQ n'en fixe pas le montant. Souvent, une part de la rétribution du courtage vente est offerte en partage au courtier de l'acheteur."),
    ("L'acheteur paie-t-il toujours son courtier de sa poche?",
     "Pas toujours. Si le partage offert par le vendeur couvre la rétribution prévue au contrat d'achat, l'acheteur peut n'avoir rien à payer directement. Chaque dossier se confirme par écrit avant l'offre."),
    ("Peut-on visiter sans courtier?",
     "Oui. Un courtier structure ensuite l'offre, les conditions et la lecture des documents. Si vous visitez d'abord avec le courtier du vendeur, dites tout de suite si vous comptez être représenté."),
    ("Pourquoi avoir son propre courtier?",
     "Le courtier du vendeur représente le vendeur. Votre courtier lit les comparables, les déclarations et les clauses dans votre intérêt, dans le cadre du contrat qui vous lie."),
    ("La rétribution peut-elle être financée?",
     "Oui, dans certains cas, si vous avez un contrat de courtage achat. L'OACIQ décrit la clause R2.5 de l'Annexe R à cette fin."),
    ("Où lire le rôle du courtier acheteur?",
     "Sur notre page courtier acheteur en Estrie, et sur acheter.html."),
]
add({
    "slug": "combien-coute-courtier-acheteur-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Combien coûte un courtier pour un acheteur à Sherbrooke?",
    "title": "Courtier acheteur à Sherbrooke : coût et rôle",
    "description": "Combien coûte un courtier pour un acheteur à Sherbrooke, et pourquoi en avoir un? Rétribution, partage et contrat d'achat. Sources OACIQ et APCIQ.",
    "cta_href": "acheter.html",
    "cta_label": "Parler d'un achat",
    "en_bref": (
        f"Pour un acheteur, la rétribution du courtier se négocie et s'écrit au contrat de courtage achat. L'{L(OACIQ_ACHAT, 'OACIQ')} indique qu'elle n'est pas réglementée. "
        "Lorsque le vendeur est représenté, une rétribution est souvent offerte en partage au courtier de l'acheteur : l'acheteur peut alors n'avoir rien à payer directement, selon les montants écrits. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale dans la Ville de Sherbrooke était de 450 494 $, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Avoir son propre courtier sert à être représenté, pas seulement à ouvrir des portes."
    ),
    "cta_text": "Avant de visiter sérieusement, clarifiez par écrit qui vous représente et comment la rétribution sera payée. Ensuite, la recherche, les visites et l'offre se font avec ce cadre.",
    "faq": _faq10,
    "faq_plain": _faq10,
    "sources": f'<li>OACIQ, rétribution payable par l acheteur : {L(OACIQ_ACHAT, OACIQ_ACHAT)}</li><li>OACIQ, comment rétribuer son courtier : {L(OACIQ_RET, OACIQ_RET)}</li><li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("courtier-acheteur-estrie.html", "Courtier acheteur en Estrie"),
        L("acheter.html", "Acheter une propriété"),
        L("combien-coute-courtier-immobilier-sherbrooke.html", "Coût d'un courtier pour vendre"),
        L("acheter-premiere-maison-sherbrooke.html", "Première maison à Sherbrooke"),
        L("article-offre-achat-quebec.html", "Offre d'achat au Québec"),
    ]),
    "body": f"""
      <h2 {H2}>Ce que dit l'OACIQ</h2>
      <p {P}>Lors d'un contrat de courtage achat, vous pouvez négocier le tarif ou le pourcentage. L'{L(OACIQ_ACHAT, "OACIQ")} précise que cette rémunération n'est réglementée ni par la Loi sur le courtage immobilier, ni par l'OACIQ. Avant une promesse d'achat, votre courtier doit vous informer de la rétribution offerte en partage par le contrat du vendeur.</p>
      <p {P}>Si le partage couvre ce qui est prévu à votre contrat d'achat, une compensation peut s'opérer : vous n'avez alors rien à payer directement. Si le partage est plus bas, la différence peut vous être réclamée, selon le contrat. Chaque dossier se lit par écrit.</p>
      <h2 {H2}>Pourquoi un courtier acheteur</h2>
      <ul {UL}>
        <li>Le courtier du vendeur représente le vendeur.</li>
        <li>Votre courtier compare des ventes closes, pas seulement les prix affichés.</li>
        <li>Il relit la déclaration du vendeur, le certificat de localisation et, pour un condo, les documents du syndicat.</li>
        <li>Il prépare l'offre : prix, conditions, délais, inclusions.</li>
        <li>Il vous accompagne jusqu'à la levée des conditions et le notaire.</li>
      </ul>
      <p {P}>La page {L("courtier-acheteur-estrie.html", "courtier acheteur en Estrie")} décrit le mandat. La page {L("acheter.html", "acheter une propriété")} pose les étapes à Sherbrooke.</p>
      <h2 {H2}>Le marché local, pour situer l'achat</h2>
      <p {P}>Au 3e trimestre 2026, 569 ventes résidentielles ont été conclues dans la région métropolitaine. Les unifamiliales se vendaient en 33 jours en moyenne, les copropriétés en 77 jours. Un acheteur de condo a donc souvent plus de temps de lecture des documents qu'un acheteur de maison, sans que ce soit une règle pour chaque adresse. {SRC_APCIQ}</p>
      {SECTOR_TABLE}
      {src_note(SRC_APCIQ)}
      <h2 {H2}>Visiter sans se tromper de représentation</h2>
      <p {P}>Vous pouvez visiter une porte ouverte seul. Si vous parlez d'abord avec le courtier du vendeur, dites si vous comptez être représenté. L'{L(OACIQ_RET, "OACIQ")} explique que le courtier qui a suscité en premier votre intérêt peut être au cœur du droit à la rétribution. Un contrat de courtage achat clarifie votre représentation.</p>
      <h2 {H2}>Questions à poser avant de signer</h2>
      <ol {OL}>
        <li>Quelle rétribution est prévue à mon contrat d'achat, taxes en sus?</li>
        <li>Que se passe-t-il si le partage offert est plus bas ou plus haut?</li>
        <li>Quelle est la durée du contrat, et pour quels types de biens?</li>
        <li>Qui m'accompagne aux visites et à l'inspection?</li>
        <li>Comment vérifie-t-on le permis au registre de l'OACIQ?</li>
      </ol>
    """,
})

_faq11 = [
    ("Par où commencer pour investir dans un plex à Sherbrooke?",
     "Par le financement et le budget total, puis par la lecture des baux, des dépenses et des ventes de plex comparables. La médiane de ville n'est pas le prix d'un immeuble."),
    ("Quel était le prix médian d'un plex au 3e trimestre 2026?",
     "544 500 $ dans la région métropolitaine, avec un délai moyen de 54 jours, selon l'APCIQ par le système Centris."),
    ("Quel était le taux d'inoccupation?",
     "2,5 % en octobre 2026 pour les appartements locatifs d'initiative privée dans la région métropolitaine, selon la SCHL. Ce n'est pas le taux de chaque immeuble."),
    ("Quelle différence entre plex et condo?",
     "Dans un plex, l'acheteur possède l'immeuble et les baux. Dans un condo, il possède une fraction et paie des charges à un syndicat."),
    ("Faut-il habiter un logement?",
     "Pas toujours. Un duplex occupant et un plex entièrement loué ne se financent pas de la même façon. Le prêteur confirme votre cas."),
    ("Où voir les plex à vendre?",
     "Sur plex-a-vendre-sherbrooke.html, et sur Centris. Le guide vendeur est sur plex-sherbrooke.html."),
]
add({
    "slug": "investir-plex-sherbrooke.html",
    "author": "marco",
    "kicker": "Acheter",
    "h1": "Investir dans un plex à Sherbrooke : par où commencer?",
    "title": "Investir dans un plex à Sherbrooke : par où commencer?",
    "description": "Investir dans un plex à Sherbrooke : par où commencer? Financement, baux, MRB, inoccupation et secteurs. Sources APCIQ, SCHL et Statistique Canada.",
    "cta_href": "plex-a-vendre-sherbrooke.html",
    "cta_label": "Voir les plex à vendre",
    "en_bref": (
        f"Pour investir dans un plex à Sherbrooke, commencez par le financement, puis lisez les baux, les dépenses et les ventes comparables. "
        f"Au 3e trimestre 2026, le prix médian des plex de 2 à 5 logements était de 544 500 $ dans la région métropolitaine, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"Le taux d'inoccupation locative était de 2,5 % en octobre 2026, et le loyer moyen d'un deux-chambres de 1 114 $, selon la {L(SCHL_XLSX, 'SCHL')}. "
        "Ces moyennes ne remplacent pas le dossier d'un immeuble."
    ),
    "cta_text": "Un courtier qui lit les baux et les ventes de plex du secteur vous aide à comparer un immeuble réel, pas seulement une annonce. Les inscriptions de l'équipe sont sur la page plex à vendre.",
    "faq": _faq11,
    "faq_plain": _faq11,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li><li>SCHL, 2026 : {L(SCHL_XLSX, SCHL_XLSX)}</li><li>Statistique Canada, recensement 2021, Sherbrooke : {L(STATCAN, STATCAN)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("plex-a-vendre-sherbrooke.html", "Plex à vendre à Sherbrooke"),
        L("duplex-a-vendre-sherbrooke.html", "Duplex à vendre"),
        L("article-investir-sherbrooke.html", "Investir en multilogement"),
        L("vendre-immeuble-revenus-sherbrooke.html", "Vendre un immeuble à revenus"),
        L("acheter.html", "Acheter une propriété"),
        L("https://vendremonplex.com/", "vendremonplex.com"),
    ]),
    "body": f"""
      <h2 {H2}>Ce qu'est un plex, ici</h2>
      <p {P}>Dans les statistiques Centris, un plex compte de 2 à 5 logements. Un immeuble de 6 logements et plus est une autre catégorie. Au recensement de 2021, Statistique Canada dénombrait à Sherbrooke 4 530 logements qui sont un appartement ou un plain-pied dans un duplex, et 40 610 ménages locataires. Source : {L(STATCAN, "profil du recensement de 2021, Sherbrooke")}. Ces chiffres décrivent le parc, pas l'offre à vendre aujourd'hui.</p>
      <p {P}>L'article {L("article-investir-sherbrooke.html", "investir en multilogement à Sherbrooke")} liste ce qu'un investisseur vérifie. Cette page répond à la question de départ, avec les chiffres de 2026.</p>
      <h2 {H2}>Les chiffres à connaître avant de visiter</h2>
      {table(
        ["Indicateur", "Chiffre", "Source"],
        [
            ["Prix médian des plex, RMR, 3e trimestre 2026", "544 500 $", "APCIQ par le système Centris"],
            ["Délai moyen de vente des plex", "54 jours", "APCIQ par le système Centris"],
            ["Prix médian des plex, 12 mois", "525 000 $", "APCIQ par le système Centris"],
            ["Taux d'inoccupation, octobre 2026", "2,5 %", "SCHL"],
            ["Loyer moyen, deux chambres, octobre 2026", "1 114 $", "SCHL"],
        ],
      )}
      {src_note(SRC_APCIQ + " SCHL : " + L(SCHL_XLSX, "enquête sur les logements locatifs, Sherbrooke, 2026") + ".")}
      <h2 {H2}>Par où commencer</h2>
      <ol {OL}>
        <li>Parler à un prêteur : mise de fonds, type d'immeuble, occupation par le propriétaire.</li>
        <li>Choisir duplex, triplex ou plus, et un secteur.</li>
        <li>Lire les baux, les loyers réels, les dépenses et les travaux.</li>
        <li>Comparer des ventes de plex du même secteur et du même nombre de logements.</li>
        <li>Calculer MRB et revenu net, sans s'arrêter au loyer brut.</li>
        <li>Faire inspecter le bâtiment, puis rédiger l'offre.</li>
      </ol>
      <h2 {H2}>Secteurs</h2>
      <p {P}>Les Nations, Mont-Bellevue et le centre ont un parc de plex plus dense. Fleurimont et Rock Forest ont aussi des duplex. Lennoxville a une demande locative liée aux études. Magog a un autre marché, dans la même région métropolitaine. Un loyer moyen de ville ne dit pas le loyer d'un logement donné.</p>
      <h2 {H2}>Documents à demander</h2>
      <ul {UL}>
        <li>Baux et tableau des loyers.</li>
        <li>Dépenses : taxes, assurances, énergie si applicable, entretien.</li>
        <li>Certificat de localisation et déclaration du vendeur.</li>
        <li>Factures de travaux et liste des travaux à faire.</li>
        <li>État des logements vacants et avis en cours.</li>
      </ul>
      <p {P}>Voir {L("plex-a-vendre-sherbrooke.html", "duplex, triplex et plex à vendre à Sherbrooke")}, {L("duplex-a-vendre-sherbrooke.html", "duplex à vendre")} et {L("https://vendremonplex.com/", "vendremonplex.com")}. Pour vendre plutôt qu'acheter : {L("vendre-immeuble-revenus-sherbrooke.html", "vendre un immeuble à revenus")}.</p>
    """,
})

_faq12 = [
    ("Que vérifier avant d'acheter un condo à Sherbrooke?",
     "L'attestation du syndicat, la déclaration de copropriété, les procès-verbaux, les états financiers, le fonds de prévoyance et le certificat de localisation."),
    ("Quel était le prix médian d'un condo?",
     "327 000 $ au 3e trimestre 2026 dans la région métropolitaine de Sherbrooke, en hausse de 4 % sur un an, selon l'APCIQ par le système Centris."),
    ("Combien de temps un condo reste-t-il en vente?",
     "Au 3e trimestre 2026, le délai moyen était de 77 jours pour les copropriétés de la région métropolitaine, contre 33 jours pour les unifamiliales."),
    ("Qu'est-ce que l'attestation du syndicat?",
     "Un document que le vendeur remet au promettant acheteur. Le syndicat la remet dans un délai de 15 jours au copropriétaire qui en fait la demande, selon l'article 1068.1 du Code civil."),
    ("Où trouver la liste des documents?",
     "Sur condo-a-vendre-sherbrooke.html et dans l'article documents de copropriété. Le Guide de l'acheteur en Estrie peut être demandé en PDF par le formulaire de cette page."),
    ("Les frais de copropriété comptent-ils dans le budget?",
     "Oui. Ajoutez-les à l'hypothèque, aux taxes et à l'assurance. Une cotisation spéciale peut s'ajouter si le fonds de prévoyance est insuffisant."),
]
add({
    "slug": "acheter-condo-sherbrooke.html",
    "author": "jade",
    "kicker": "Acheter",
    "h1": "Acheter un condo à Sherbrooke : quoi vérifier?",
    "title": "Acheter un condo à Sherbrooke : quoi vérifier?",
    "description": "Acheter un condo à Sherbrooke : quoi vérifier? Attestation du syndicat, fonds de prévoyance, déclaration et frais. Sources APCIQ et Code civil.",
    "cta_href": "condo-a-vendre-sherbrooke.html",
    "cta_label": "Lire la liste condo avant d'offrir",
    "en_bref": (
        f"Avant d'offrir sur un condo à Sherbrooke, lisez les documents de la copropriété, pas seulement l'unité. "
        f"Au 3e trimestre 2026, le prix médian d'une copropriété était de 327 000 $ dans la région métropolitaine, et le délai moyen de 77 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        f"Le vendeur remet l'attestation du syndicat sur l'état de la copropriété, selon l'{L(CCQ_1068, 'article 1068.1 du Code civil')}. "
        "Les frais mensuels, le fonds de prévoyance et les travaux votés changent le coût réel, au-delà du prix affiché."
    ),
    "cta_text": "La liste complète avant d'offrir est sur la page condo à vendre à Sherbrooke. Le Guide de l'acheteur en Estrie, en PDF, se demande par le formulaire de cette page. Pour les documents de copropriété, voyez aussi l'article dédié.",
    "faq": _faq12,
    "faq_plain": _faq12,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li><li>Code civil, art. 1068.1 : {L(CCQ_1068, CCQ_1068)}</li><li>Québec.ca, mesures copropriétés : {L(QC_COPRO, QC_COPRO)}</li>',
    "related": " · ".join([
        L("questions-frequentes-sherbrooke.html", "Toutes les questions"),
        L("condo-a-vendre-sherbrooke.html", "Condo à vendre Sherbrooke"),
        L("article-condo-sherbrooke.html", "Acheter un condo à Sherbrooke"),
        L("article-copropriete-documents-quebec.html", "Documents de copropriété"),
        L("guide-acheteur-estrie.html", "Guide de l'acheteur"),
        L("acheter.html", "Acheter une propriété"),
        L("acheter-premiere-maison-sherbrooke.html", "Première maison"),
    ]),
    "body": f"""
      <h2 {H2}>Un condo, deux lectures</h2>
      <p {P}>Vous achetez une unité, et une part d'un immeuble géré avec d'autres. La visite montre la cuisine. Les documents montrent les travaux, les assurances, les litiges et le fonds de prévoyance. La liste détaillée est sur {L("condo-a-vendre-sherbrooke.html", "condo à vendre Sherbrooke : quoi vérifier")}. L'article {L("article-condo-sherbrooke.html", "acheter un condo à Sherbrooke")} pose les frais et les points de vigilance. Les documents sont listés dans {L("article-copropriete-documents-quebec.html", "documents de copropriété")}.</p>
      <p {P}>Pour aller plus loin, le {L("guide-acheteur-estrie.html", "Guide de l'acheteur en Estrie")} se demande en PDF par le formulaire de cette page. L'article sur les documents de copropriété reste la liste à lire avant d'offrir.</p>
      <h2 {H2}>Le marché des copropriétés</h2>
      <p {P}>Au 3e trimestre 2026, 78 copropriétés se sont vendues dans la région métropolitaine, en baisse de 6 %. Le prix médian était de 327 000 $, en hausse de 4 %. Le délai moyen était de 77 jours, soit 17 jours de plus qu'un an plus tôt. Sur 12 mois, le délai était de 67 jours. {SRC_APCIQ}</p>
      <h2 {H2}>Les vérifications avant l'offre</h2>
      <ol {OL}>
        <li><strong>Attestation du syndicat.</strong> Finances, assurances, travaux, sinistres, litiges. {L(CCQ_1068, "Art. 1068.1 C.c.Q.")}</li>
        <li><strong>Déclaration de copropriété.</strong> Animaux, location, rénovations, stationnement, parties communes à usage restreint.</li>
        <li><strong>Fonds de prévoyance et son étude.</strong> Depuis le 14 août 2025, les syndicats doivent obtenir un carnet d'entretien et une étude du fonds ; le premier délai va jusqu'au 15 août 2028 ({L(QC_COPRO, "Gouvernement du Québec")}).</li>
        <li><strong>Procès-verbaux et états financiers.</strong> Travaux votés, hausses de frais, infiltrations.</li>
        <li><strong>Certificat de localisation.</strong> Il doit montrer l'état actuel.</li>
        <li><strong>Budget total.</strong> Prix, droits de mutation, notaire, frais mensuels, taxes, assurance, réserve pour cotisation spéciale.</li>
      </ol>
      <h2 {H2}>Secteurs</h2>
      <p {P}>Des condos se trouvent dans Les Nations, au centre, à Fleurimont, à Rock Forest et à Lennoxville. Comparez des ventes du même type d'immeuble et du même secteur. Magog a un autre marché de copropriétés, parfois lié au lac. Pages : {L("regions/les-nations.html", "Les Nations")}, {L("regions/fleurimont.html", "Fleurimont")}, {L("condo-a-vendre-magog.html", "condo à Magog")}.</p>
      <h2 {H2}>Liste courte</h2>
      <ul {UL}>
        <li>Préautorisation qui tient compte des frais de copropriété.</li>
        <li>Documents du syndicat avant la fin des délais de l'offre.</li>
        <li>Inspection de l'unité, et lecture de l'état des parties communes.</li>
        <li>Règles de location, si vous pensez louer plus tard.</li>
      </ul>
    """,
})

# Hub
HUB_LINKS = [
    ("vendre-maintenant-ou-attendre.html", "Vendre maintenant ou attendre à Sherbrooke?", "po"),
    ("combien-coute-courtier-immobilier-sherbrooke.html", "Combien coûte un courtier immobilier à Sherbrooke?", "po"),
    ("combien-de-temps-vendre-maison-sherbrooke.html", "Combien de temps pour vendre une maison à Sherbrooke?", "po"),
    ("comment-choisir-courtier-immobilier-sherbrooke.html", "Comment choisir un courtier immobilier à Sherbrooke?", "po"),
    ("vendre-sans-courtier-sherbrooke.html", "Vendre sans courtier (DuProprio) ou avec un courtier à Sherbrooke?", "po"),
    ("vendre-immeuble-revenus-sherbrooke.html", "Comment vendre un immeuble à revenus ou un multilogement à Sherbrooke?", "marco"),
    ("evaluation-municipale-valeur-marchande-sherbrooke.html", "Évaluation municipale vs valeur marchande à Sherbrooke : quelle différence?", "po"),
    ("vendre-rapidement-bon-prix-sherbrooke.html", "Comment vendre rapidement au bon prix à Sherbrooke?", "po"),
    ("acheter-premiere-maison-sherbrooke.html", "Comment acheter sa première maison à Sherbrooke?", "jade"),
    ("combien-coute-courtier-acheteur-sherbrooke.html", "Combien coûte un courtier pour un acheteur à Sherbrooke?", "jade"),
    ("investir-plex-sherbrooke.html", "Investir dans un plex à Sherbrooke : par où commencer?", "marco"),
    ("acheter-condo-sherbrooke.html", "Acheter un condo à Sherbrooke : quoi vérifier?", "jade"),
]
hub_items = "".join(f'<li>{L(slug, title)}</li>' for slug, title, _ in HUB_LINKS)
_faqh = [
    ("Où trouver les questions pour vendre à Sherbrooke?",
     "Sur cette page, section Vendre : timing, coût du courtier, délai, choix du courtier, vente sans courtier, immeuble à revenus, évaluation municipale, et vente au bon prix."),
    ("Où trouver les questions pour acheter?",
     "Sur cette page, section Acheter : première maison, courtier acheteur, plex, et condo."),
    ("Les chiffres de marché sont-ils à jour?",
     "Les pages citent le baromètre APCIQ du 3e trimestre 2026, dernier portrait publié pour la région de Sherbrooke au moment de la rédaction. L'article marché est revu chaque trimestre."),
    ("Ces pages remplacent-elles un avis de valeur?",
     "Non. Elles répondent à une question générale. La valeur d'une adresse se lit après une visite et des ventes comparables."),
    ("Qui rédige ces pages?",
     "Les pages pour vendre sont signées par Pierre-Olivier Chiasson, les pages pour acheter par Jade Sirois, et les pages plex par Marco De Francesco."),
]
add({
    "slug": "questions-frequentes-sherbrooke.html",
    "author": "po",
    "hub": True,
    "kicker": "Questions fréquentes",
    "h1": "Questions fréquentes : vendre et acheter à Sherbrooke",
    "title": "Questions fréquentes : vendre et acheter à Sherbrooke",
    "description": "Questions fréquentes pour vendre et acheter à Sherbrooke : courtier, délais, plex, condo, première maison. Une page par question, sources publiques.",
    "en_bref": (
        f"Cette page regroupe les questions que vendeurs et acheteurs posent à Sherbrooke, avec une page par question. "
        f"Au 3e trimestre 2026, le prix médian d'une unifamiliale était de 450 494 $ dans la Ville de Sherbrooke, et les unifamiliales s'y vendaient en moyenne après 29 jours, selon l'{L(APCIQ, 'APCIQ par le système Centris')}. "
        "Chaque page répond d'abord en bref, cite ses sources, puis renvoie aux guides déjà publiés sur le site."
    ),
    "cta_text": "Pour une question liée à une adresse précise, un avis de valeur marchande ou un premier échange avec un courtier de l'équipe reste le bon point de départ.",
    "faq": _faqh,
    "faq_plain": _faqh,
    "sources": f'<li>APCIQ, 3e trimestre 2026 : {L(APCIQ, APCIQ)}</li>',
    "related": " · ".join([
        L("vendre.html", "Vendre"),
        L("acheter.html", "Acheter"),
        L("evaluation.html", "Évaluation"),
        L("blog.html", "Blogue"),
        L("article-marche-immobilier-sherbrooke.html", "Marché immobilier Sherbrooke"),
    ]),
    "body": f"""
      <h2 {H2}>Vendre à Sherbrooke</h2>
      <ul {UL}>
        <li>{L("vendre-maintenant-ou-attendre.html", "Vendre maintenant ou attendre à Sherbrooke?")}</li>
        <li>{L("combien-coute-courtier-immobilier-sherbrooke.html", "Combien coûte un courtier immobilier à Sherbrooke?")}</li>
        <li>{L("combien-de-temps-vendre-maison-sherbrooke.html", "Combien de temps pour vendre une maison à Sherbrooke?")}</li>
        <li>{L("comment-choisir-courtier-immobilier-sherbrooke.html", "Comment choisir un courtier immobilier à Sherbrooke?")}</li>
        <li>{L("vendre-sans-courtier-sherbrooke.html", "Vendre sans courtier (DuProprio) ou avec un courtier à Sherbrooke?")}</li>
        <li>{L("vendre-immeuble-revenus-sherbrooke.html", "Comment vendre un immeuble à revenus ou un multilogement à Sherbrooke?")}</li>
        <li>{L("evaluation-municipale-valeur-marchande-sherbrooke.html", "Évaluation municipale vs valeur marchande à Sherbrooke : quelle différence?")}</li>
        <li>{L("vendre-rapidement-bon-prix-sherbrooke.html", "Comment vendre rapidement au bon prix à Sherbrooke?")}</li>
      </ul>
      <h2 {H2}>Acheter à Sherbrooke</h2>
      <ul {UL}>
        <li>{L("acheter-premiere-maison-sherbrooke.html", "Comment acheter sa première maison à Sherbrooke?")}</li>
        <li>{L("combien-coute-courtier-acheteur-sherbrooke.html", "Combien coûte un courtier pour un acheteur à Sherbrooke?")}</li>
        <li>{L("investir-plex-sherbrooke.html", "Investir dans un plex à Sherbrooke : par où commencer?")}</li>
        <li>{L("acheter-condo-sherbrooke.html", "Acheter un condo à Sherbrooke : quoi vérifier?")}</li>
      </ul>
      <h2 {H2}>Guides déjà publiés, à ne pas confondre</h2>
      <p {P}>Ces pages questions renvoient aux guides existants, sans les remplacer : {L("article-delai-vente-estrie.html", "délai de vente en Estrie")}, {L("article-courtier-ou-vente-libre.html", "courtier ou vente libre")}, {L("article-premiere-maison-estrie.html", "première maison")}, {L("article-evaluation-marchande-estrie.html", "évaluation marchande")}, {L("plex-sherbrooke.html", "vendre un plex")}, {L("condo-a-vendre-sherbrooke.html", "condo à vendre")}, {L("article-marche-immobilier-sherbrooke.html", "marché immobilier Sherbrooke")}.</p>
      <h2 {H2}>Toutes les questions</h2>
      <ul {UL}>{hub_items}</ul>
    """,
})




