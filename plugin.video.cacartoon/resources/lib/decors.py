"""Les décors peints : chaque cartoon garde toujours le même."""
import os
import re
import zlib

from .commun import MEDIA

# Un mot du titre ou du dossier peut imposer le décor.
INDICES = (
    ('desert', r'\b(bip bip|road ?runner|coyote|beep|desert|western|west|sheriff|cactus|gopher|mexic\w*|'
               r'speedy|gonzales\w*|bandit|wagon|texas|drag-a-long)\b'),
    ('foret', r'\b(forest|woods?|hunt\w*|hunter|bears?|wabbit|rabbit seasoning|rabbit fire|duck! rabbit|'
              r'riding hood|hiawatha|squirrel)\b'),
    ('ville', r'\b(city|night|moon|street|alley|skyscraper|manhattan|broadway|gangster|detective|mars|space|dodgers|martian)\b'),
    ('rideau', r'\b(opera|concerto|hollywood|show|stage|symphony|rhapsody|movie|premiere|curtain|magic\w*)\b'),
    ('campagne', r'\b(farm|barnyard|leghorn|chicken|hen|rooster|cow|country|picnic|garden|spring)\b'),
    ('maison', r'\b(tom (and|et|&) jerry|house|home|mouse|kitchen|room|dinner)\b'),
)
TOUS = ('rayons', 'iris', 'rideau', 'desert', 'campagne', 'ville', 'maison', 'foret')


def nom(cartoon):
    titre = cartoon['titre'].lower()
    contexte = ' '.join([cartoon.get('serie') or ''] + cartoon.get('dossiers', [])).lower()
    for texte in (titre, contexte):
        for decor, motif in INDICES:
            # « Tom et Jerry » : la moitié des films seulement, pour varier.
            if re.search(motif, texte) and (texte is titre or decor != 'maison' or _numero(cartoon) % 2):
                return decor
    return TOUS[_numero(cartoon) % len(TOUS)]


def _numero(cartoon):
    return zlib.crc32(cartoon['titre'].lower().encode('utf-8'))


def image(decor):
    return os.path.join(MEDIA, 'decors', decor + '.jpg')


def pour(cartoon):
    return image(nom(cartoon))
