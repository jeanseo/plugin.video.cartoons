"""Fabrique resources/data/realisateurs.json depuis les filmographies de Wikipédia.

À lancer depuis la racine du dépôt : python3 outils/realisateurs.py
"""
import json
import re
import time
import urllib.parse
import urllib.request

AGENT = 'CaCartoon-outils/0.1 (Kodi add-on data builder)'
WIKI = 'https://en.wikipedia.org/w/index.php?action=raw&title='
LOONEY = ['Looney_Tunes_and_Merrie_Melodies_filmography_(%s)' % d
          for d in ('1930–1939', '1940–1949', '1950–1959', '1960–1969')]
TOM_JERRY = 'Tom_and_Jerry_filmography'
# Tom et Jerry : un réalisateur par époque, sauf mention contraire dans les notes.
EPOQUES = [('Hanna-Barbera', ['William Hanna', 'Joseph Barbera']), ('Gene Deitch', ['Gene Deitch']),
           ('Chuck Jones', ['Chuck Jones'])]
SORTIE = 'plugin.video.cacartoon/resources/data/realisateurs.json'
# Absents des tableaux de Wikipédia (colonne vide ou manquante), mais crédités au générique.
COMPLEMENTS = [('The Great Carrot Train Robbery', 1969, ['Robert McKimson'])]


def lire(page):
    requete = urllib.request.Request(WIKI + urllib.parse.quote(page), headers={'User-Agent': AGENT})
    with urllib.request.urlopen(requete, timeout=30) as r:
        texte = r.read().decode('utf-8')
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
