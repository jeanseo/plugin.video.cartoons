"""Fabrique resources/data/realisateurs.json depuis les filmographies de Wikipédia.

À lancer depuis la racine du dépôt : python3 outils/realisateurs.py
"""
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

AGENT = 'CaCartoon-outils/0.1 (Kodi add-on data builder)'
WIKI = 'https://en.wikipedia.org/w/index.php?action=raw&title='
LOONEY = ['Looney_Tunes_and_Merrie_Melodies_filmography_(%s)' % d
          for d in ('1930–1939', '1940–1949', '1950–1959', '1960–1969')]
TOM_JERRY = 'Tom_and_Jerry_filmography'
DISNEY = ['List_of_Walt_Disney_Productions_short_films_(%s)' % d
          for d in ('1928–1939', '1940–1949', '1950–1959')]
AVERY = 'List_of_films_directed_by_Tex_Avery'
# Tom et Jerry : un réalisateur par époque, sauf mention contraire dans les notes.
EPOQUES = [('Hanna-Barbera', ['William Hanna', 'Joseph Barbera']), ('Gene Deitch', ['Gene Deitch']),
           ('Chuck Jones', ['Chuck Jones'])]
SORTIE = 'plugin.video.cacartoon/resources/data/realisateurs.json'
# Absents des tableaux de Wikipédia (colonne vide ou manquante), mais crédités au générique.
COMPLEMENTS = [('The Great Carrot Train Robbery', 1969, ['Robert McKimson']),
               # Les derniers Droopy, après le départ de Tex Avery.
               ('One Droopy Knight', 1957, ['Michael Lah']), ('Sheep Wrecked', 1958, ['Michael Lah']),
               ('Mutts About Racing', 1958, ['Michael Lah']), ('Droopy Leprechaun', 1958, ['Michael Lah'])]


def lire(page):
    requete = urllib.request.Request(WIKI + urllib.parse.quote(page), headers={'User-Agent': AGENT})
    for essai in range(4):
        try:
            with urllib.request.urlopen(requete, timeout=30) as r:
                texte = r.read().decode('utf-8')
            break
        except urllib.error.HTTPError as e:
            # Wikipédia répond 429 aux appels trop rapprochés : on attend de plus en plus.
            if e.code != 429 or essai == 3:
                raise
            time.sleep(20 * (essai + 1))
    time.sleep(3)  # Wikipédia limite les appels trop rapprochés.
    return texte


def bloc(texte, debut):
    """Le modèle {{…}} qui commence à `debut`."""
    profondeur, i = 0, debut
    while i < len(texte):
        if texte.startswith('{{', i):
            profondeur, i = profondeur + 1, i + 2
        elif texte.startswith('}}', i):
            profondeur, i = profondeur - 1, i + 2
            if not profondeur:
                return texte[debut:i]
        else:
            i += 1
    return texte[debut:]


def champs(modele):
    """Les paramètres « |Clé = valeur » d'un modèle, sans couper les liens ni les sous-modèles."""
    morceaux, courant, profondeur = [], '', 0
    corps = modele[2:-2]
    i = 0
    while i < len(corps):
        deux = corps[i:i + 2]
        if deux in ('{{', '[['):
            profondeur, courant, i = profondeur + 1, courant + deux, i + 2
        elif deux in ('}}', ']]'):
            profondeur, courant, i = profondeur - 1, courant + deux, i + 2
        elif corps[i] == '|' and not profondeur:
            morceaux.append(courant)
            courant, i = '', i + 1
        else:
            courant, i = courant + corps[i], i + 1
    morceaux.append(courant)
    return {k.strip(): v.strip() for k, _, v in (m.partition('=') for m in morceaux[1:]) if _}


def texte_simple(wiki):
    wiki = re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->', '', wiki, flags=re.S)
    while re.search(r'\{\{[^{}]*\}\}', wiki):
        wiki = re.sub(r'\{\{[^{}]*\}\}', '', wiki)
    wiki = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', wiki)
    wiki = re.sub(r'\[https?://\S+\s*([^\]]*)\]', r'\1', wiki)
    wiki = re.sub(r"'{2,}", '', wiki)
    return wiki


def personnes(wiki):
    """« [[Chuck Jones]]<br />''Co-Director:'' Maurice Noble » -> ['Chuck Jones', 'Maurice Noble']."""
    texte = texte_simple(re.sub(r'<br\s*/?>', ',', wiki))
    texte = re.sub(r'<[^>]+>|\([^)]*\)|Co-Directors?:', '', texte)
    noms = []
    for n in re.split(r',|&|\band\b', texte):
        n = re.sub(r'\s+', ' ', n).strip(' .')
        if n and n not in ('N/A', 'Unknown') and n not in noms:
            noms.append(n)
    return noms


def titre(wiki):
    # {{sort|Bear's Tale, The|…}}, {{vanchor|Titre}}, {{nowrap|Titre}} : on garde le titre.
    wiki = re.sub(r'\[\[(?:File|Image):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]', '', wiki, flags=re.I)
    wiki = re.sub(r'\{\{(?:sort|vanchor|nowrap|anchor)\|((?:\[\[[^\]]*\]\]|[^|{}])*)[^{}]*\}\}', r'\1', wiki,
                  flags=re.I)
    return re.sub(r'\s+', ' ', texte_simple(wiki)).strip()


def looney(texte):
    for m in re.finditer(r'\{\{#invoke:Episode list\|list', texte):
        f = champs(bloc(texte, m.start()))
        an = re.search(r'\{\{Start date\|(\d{4})', f.get('OriginalAirDate', ''))
        realisateurs = personnes(f.get('DirectedBy', ''))
        if an and realisateurs and f.get('RTitle'):
            yield titre(f['RTitle']), int(an.group(1)), realisateurs


def _hors_liens(texte, sep):
    """Découpe `texte` sur `sep`, sauf dans les [[liens]] et les {{modèles}}."""
    morceaux, courant, profondeur, i = [], '', 0, 0
    while i < len(texte):
        deux = texte[i:i + 2]
        if deux in ('[[', '{{'):
            profondeur, courant, i = profondeur + 1, courant + deux, i + 2
        elif deux in (']]', '}}'):
            profondeur, courant, i = max(profondeur - 1, 0), courant + deux, i + 2
        elif not profondeur and texte.startswith(sep, i):
            morceaux.append(courant)
            courant, i = '', i + len(sep)
        else:
            courant, i = courant + texte[i], i + 1
    return morceaux + [courant]


def _cellule(texte):
    """« rowspan="2" | Titre » -> (2, 'Titre')."""
    morceaux = _hors_liens(texte, '|')
    attributs, contenu = ('', texte) if len(morceaux) == 1 else (morceaux[0], '|'.join(morceaux[1:]))
    if "''" in attributs or (attributs.strip() and '=' not in attributs):
        attributs, contenu = '', texte
    rangs = re.search(r'rowspan\s*=\s*"?(\d+)', attributs)
    return (int(rangs.group(1)) if rangs else 1), contenu.strip()


def tableaux(texte):
    """Les rangées des tableaux wiki, en dicts {en-tête: cellule}, avec l'intertitre qui les précède.

    Les cellules fusionnées (rowspan) sont recopiées dans les rangées suivantes.
    """
    intertitre = ''
    for morceau in re.split(r'^(\{\|.*?^\|\})', texte, flags=re.M | re.S):
        if not morceau.startswith('{|'):
            titres = re.findall(r'^=+\s*(.*?)\s*=+\s*$', morceau, re.M)
            intertitre = titres[-1] if titres else intertitre
            continue
        entetes, attente = [], {}
        for rangee in re.split(r'^\|-.*$', morceau, flags=re.M):
            cellules = []
            for ligne in rangee.strip('\n').split('\n'):
                if ligne.startswith(('{|', '|}', '|+')):
                    continue
                if ligne[:1] in ('|', '!'):
                    sep = '!!' if ligne[0] == '!' and '!!' in ligne else '||'
                    cellules += [[ligne[0], c] for c in _hors_liens(ligne[1:], sep)]
                elif cellules:
                    cellules[-1][1] += '\n' + ligne
            if cellules and all(k == '!' for k, _ in cellules) and not entetes:
                entetes = [_cellule(c)[1] for _, c in cellules]
                entetes = [re.sub(r'\{\{[^{}]*\}\}', '', e).strip().lower() for e in entetes]
                continue
            if not entetes or not cellules:
                continue
            ligne_finale, restes = [], [_cellule(c) for _, c in cellules]
            for col in range(len(entetes)):
                if attente.get(col):
                    n, valeur = attente[col]
                    attente[col] = (n - 1, valeur) if n > 1 else None
                    ligne_finale.append(valeur)
                elif restes:
                    n, valeur = restes.pop(0)
                    if n > 1:
                        attente[col] = (n - 1, valeur)
                    ligne_finale.append(valeur)
            yield intertitre, dict(zip(entetes, ligne_finale))


def disney(texte):
    """Les courts métrages Disney : (titre, année, réalisateurs, série)."""
    for intertitre, r in tableaux(texte):
        an = re.match(r'(19\d\d|20\d\d)$', intertitre)
        if an and r.get('title') and r.get('director'):
            yield titre(r['title']), int(an.group(1)), personnes(r['director']), titre(r.get('series', ''))


def avery_mgm(texte):
    """Les cartoons de Tex Avery chez MGM, avec les coréalisateurs signalés dans les notes."""
    for intertitre, r in tableaux(texte):
        an = re.search(r'\b(19\d\d)\b', r.get('year', ''))
        if 'MGM' not in intertitre or not an or not r.get('title'):
            continue
        qui = ['Tex Avery']
        for autre in re.findall(r'(?:[Cc]o-directed|[Ff]inished) by (\[\[[^\]]+\]\]|[A-Z][a-z]+ [A-Z][a-z]+)',
                                r.get('notes', '')):
            nom = texte_simple(autre).strip()
            if nom not in qui:
                qui.append(nom)
        yield titre(r['title']), int(an.group(1)), qui


def tom_et_jerry(texte):
    epoque = None
    for section in re.split(r'^(?===[^=])', texte, flags=re.M):
        entete = section.split('\n', 1)[0]
        if entete.startswith('== '):
            epoque = next((noms for mot, noms in EPOQUES if mot in entete), None)
            if not re.match(r'== \d{4}', entete):
                epoque = None
        if epoque is None:
            continue
        for rangee in section.split('\n|-')[1:]:
            cellules = [c.strip() for c in re.findall(r'^\|(?!\})(.*)$', rangee, re.M)]
            cellules = [re.sub(r'^scope="row"\s*\|\s*', '', c) for c in cellules]
            if len(cellules) < 3:
                continue
            an = re.search(r'\b(19\d\d|20\d\d)\b', cellules[2])
            notes = cellules[3] if len(cellules) > 3 else ''
            autre = re.search(r'Direct(?:ed by|ion credited to) (.+?)(?:,? with |\.(?:\s|$)|$)', notes)
            if an:
                yield titre(cellules[1]), int(an.group(1)), personnes(autre.group(1)) if autre else epoque


def main():
    cartoons = []
    for page in LOONEY:
        cartoons += looney(lire(page))
    cartoons += tom_et_jerry(lire(TOM_JERRY))
    cartoons += avery_mgm(lire(AVERY))
    for page in DISNEY:
        cartoons += [c[:3] for c in disney(lire(page))]
    connus = {(t, a) for t, a, _ in cartoons}
    cartoons += [c for c in COMPLEMENTS if c[:2] not in connus]
    compte = {}
    for _, _, noms in cartoons:
        for n in noms:
            compte[n] = compte.get(n, 0) + 1
    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(c, ensure_ascii=False) for c in cartoons) + '\n]\n')
    print('%d cartoons' % len(cartoons))
    for n, k in sorted(compte.items(), key=lambda x: -x[1]):
        print('%5d  %s' % (k, n))


if __name__ == '__main__':
    main()
