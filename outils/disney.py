"""Ajoute à resources/data/mots_cles.json les personnages et les thèmes des courts métrages Disney.

Les personnages viennent de la colonne « Series » des filmographies de Wikipédia (Mickey Mouse,
Donald Duck…) et du titre (« Pluto's Blue Note »). Les thèmes viennent de mots du titre, plus
quelques ajouts à la main. Les cartoons déjà présents dans le fichier ne sont pas touchés.

À lancer depuis la racine du dépôt : python3 outils/disney.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'plugin.video.cacartoon',
                                'resources', 'lib'))
import noms  # noqa: E402
import realisateurs  # noqa: E402

FICHIER = 'plugin.video.cacartoon/resources/data/mots_cles.json'
PERSONNAGES = {
    'mickey': {'nom': 'Mickey', 'aussi': 'mickey mouse souris'},
    'minnie': {'nom': 'Minnie', 'aussi': 'minnie mouse'},
    'donald': {'nom': 'Donald', 'aussi': 'donald duck canard'},
    'dingo': {'nom': 'Dingo', 'aussi': 'goofy'},
    'pluto': {'nom': 'Pluto', 'aussi': 'chien'},
    'daisy': {'nom': 'Daisy', 'aussi': 'daisy duck'},
    'tictac': {'nom': 'Tic et Tac', 'aussi': 'chip dale tamias ecureuils'},
    'neveux': {'nom': 'Riri, Fifi et Loulou', 'aussi': 'huey dewey louie neveux'},
    'pat': {'nom': 'Pat Hibulaire', 'aussi': 'pete pat'},
    'figaro': {'nom': 'Figaro', 'aussi': 'chat'},
    'humphrey': {'nom': "Humphrey l'ours", 'aussi': 'humphrey bear'},
    'cochons': {'nom': 'Les Trois Petits Cochons', 'aussi': 'three little pigs'},
}
# Colonne « Series » ou titre -> personnages.
MOTIFS = [
    (r'\bMickey\b', ['mickey']), (r'\bMinnie\b', ['minnie']), (r'\bDonald\b', ['donald']),
    (r'\bGoofy\b', ['dingo']), (r'\bPluto\b', ['pluto']), (r'\bDaisy\b', ['daisy']),
    (r"\bChip (?:an'|'n'|and) Dale\b", ['tictac']), (r'\bFigaro\b', ['figaro']), (r'\bHumphrey\b', ['humphrey']),
    (r'\bThree Little Pigs\b', ['cochons', 'loup']), (r'\bNephews\b', ['neveux']),
]
THEMES = [
    ('noel', r'Christmas|Santa|Toyland'),
    ('sport', r'Hockey|Golf|Polo|Olympic|Football|Tennis|Skiing|Baseball|Bowling|Boxing|Champ|Basketball|Sport\w*'),
    ('hiver', r'Snow\w*|Winter|Ice|Skating|Arctic|Polar|Alpine|Penguins?'),
    ('mer', r'Sea|Beach|Boat\w*|Sailor|Pirates?|Whale\w*|Island|Ship\w*|Tugboat|Ocean|Fishing|Steamboat'),
    ('musique', r'Concert|Band|Symphony|Song|Opera|Jazz|Music\w*|Melody|Orchestra|Piano|Organ|Fiddl\w*|Revue|Follies'),
    ('cirque', r'Circus'),
    ('epouvante', r"Haunted|Ghosts?|Skeleton|Hell's|Witch|Spook\w*|Trick or Treat|Halloween"),
    ('ferme', r'Barn\w*|Farm\w*|Plowboy|Chickens?|Hen|Cow\w*'),
    ('espace', r'Space|Mars|Moon|Rocket'),
    ('western', r"Two-Gun|Ranch\w*|Rodeo|Gaucho|Cowboy|Wild West|Pecos"),
    ('contes', r'Pigs|Wolf|Goldilocks|Cinderella|Riding Hood|Pied Piper|Tailor|Mother Goose|Grasshopper|Tortoise|'
               r'Ugly Duckling|Giant\w*|Hiawatha|Beanstalk|Cock Robin|Noah'),
    ('guerre', r'Army|Drafted|Private|Commando|Trooper|Fuehrer|Victory|Defense|Soldier|Firing Line'),
    ('nourriture', r'Picnic|Dinner|Cake|Kitchen|Pie|Bakery|Barbecue|Popcorn|Honey'),
    ('voyage', r'Hawaiian|Mexic\w*|Africa\w*|Paris|Holiday|Trip|Vacation|Alaska|Tour'),
    ('technologie', r'Robot|Machine|Television|Radio|Invent\w*|Mechanical|Trailer'),
    ('police', r'Officer|Police|Cop|Crime|Detective|Jail|Prison|Chain Gang'),
    ('magie', r'Magician|Magic|Sorcer\w*|Hypnot\w*'),
    ('reve', r'Nightmare|Dream\w*'),
    ('cinema', r'Hollywood|Premier|Movie|Camera|Theatre|Opry House'),
    ('chasse', r'Hunt\w*|Hunter|Hunting'),
    ('bebe', r'Bab(?:y|ies)|Stork'),
    ('moyen_age', r'Knights?|Olden Days|Dragon'),
]
# Ce que le titre ne dit pas.
AJOUTS = {
    ('Mickey\'s Gala Premier', 1933): (['mickey'], ['cinema', 'celebrites']),
    ('Mother Goose Goes Hollywood', 1938): ([], ['cinema', 'celebrites', 'contes']),
    ('The Big Bad Wolf', 1934): (['cochons', 'loup'], ['contes']),
    ('Three Little Wolves', 1936): (['cochons', 'loup'], ['contes']),
    ('The Practical Pig', 1939): (['cochons', 'loup'], ['contes']),
    ('Education for Death', 1943): ([], ['guerre']),
    ('Reason and Emotion', 1943): ([], ['guerre']),
    ('Chicken Little', 1943): ([], ['guerre', 'contes']),
    ('The Vanishing Private', 1942): (['donald'], ['guerre']),
    ('Fall Out Fall In', 1943): (['donald'], ['guerre']),
    ('The Old Army Game', 1943): (['donald', 'pat'], ['guerre']),
    ('Don Donald', 1937): (['donald', 'daisy'], ['amour', 'voyage']),
    ('Mr. Duck Steps Out', 1940): (['donald', 'daisy', 'neveux'], ['amour', 'musique']),
    ('Private Pluto', 1943): (['pluto', 'tictac'], ['guerre']),
    ('The Wise Little Hen', 1934): (['donald'], ['ferme', 'contes']),
    ('Steamboat Willie', 1928): (['mickey', 'minnie', 'pat'], ['mer', 'musique']),
    ('Plane Crazy', 1929): (['mickey', 'minnie'], ['celebrites']),
    ('The Gallopin\' Gaucho', 1928): (['mickey', 'minnie', 'pat'], ['western']),
    ('Two-Gun Mickey', 1934): (['mickey', 'minnie', 'pat'], ['western']),
    ('The Band Concert', 1935): (['mickey', 'donald'], ['musique']),
    ('Lonesome Ghosts', 1937): (['mickey', 'donald', 'dingo'], ['epouvante']),
    ('Clock Cleaners', 1937): (['mickey', 'donald', 'dingo'], []),
    ('Brave Little Tailor', 1938): (['mickey', 'minnie'], ['contes', 'moyen_age']),
    ('Donald\'s Nephews', 1938): (['donald', 'neveux'], []),
    ('Mickey\'s Revue', 1932): (['mickey', 'minnie', 'dingo'], ['musique']),
    ('Der Fuehrer\'s Face', 1943): (['donald'], ['guerre', 'reve']),
    ('Lend a Paw', 1941): (['mickey', 'pluto', 'figaro'], []),
    ('Ferdinand the Bull', 1938): ([], ['sport', 'voyage']),
    ('Toot, Whistle, Plunk and Boom', 1953): ([], ['musique']),
}


def personnages(*textes):
    trouves = []
    for texte in textes:
        for motif, qui in MOTIFS:
            if re.search(motif, texte):
                trouves += [q for q in qui if q not in trouves]
    return trouves


def themes(titre):
    return [t for t, motif in THEMES if re.search(r'\b(?:%s)\b' % motif, titre)]


def ecrire(base):
    """Le même format que le fichier d'origine : un cartoon par ligne."""
    tete = json.dumps({k: v for k, v in base.items() if k != 'cartoons'}, ensure_ascii=False, indent=1)
    lignes = ',\n'.join('  ' + json.dumps(c, ensure_ascii=False) for c in base['cartoons'])
    with open(FICHIER, 'w', encoding='utf-8') as f:
        f.write(tete[:-2] + ',\n "cartoons": [\n' + lignes + '\n ]\n}\n')


def main():
    with open(FICHIER, encoding='utf-8') as f:
        base = json.load(f)
    for k, v in PERSONNAGES.items():
        base['personnages'].setdefault(k, v)
    connus = {(noms.cle(t), a) for t, a, _, _ in base['cartoons']}
    ajoutes = 0
    for page in realisateurs.DISNEY:
        for titre, an, _, serie in realisateurs.disney(realisateurs.lire(page)):
            if any((noms.cle(titre), a) in connus for a in (an - 1, an, an + 1)):
                continue
            qui, quoi = personnages(serie, titre), themes(titre)
            plus = AJOUTS.get((titre, an), ([], []))
            qui += [p for p in plus[0] if p not in qui]
            quoi += [t for t in plus[1] if t not in quoi]
            base['cartoons'].append([titre, an, qui, quoi])
            connus.add((noms.cle(titre), an))
            ajoutes += 1
    ecrire(base)
    print('%d cartoons Disney ajoutés' % ajoutes)


if __name__ == '__main__':
    main()
