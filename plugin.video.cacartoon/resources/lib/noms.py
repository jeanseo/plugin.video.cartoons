"""Lecture des noms de fichiers. Aucun import Kodi, donc testable partout."""
import os
import re
import unicodedata

VIDEO = {'.mkv', '.mp4', '.avi', '.m4v', '.mpg', '.mpeg', '.mov', '.wmv', '.ts',
         '.m2ts', '.webm', '.ogm', '.divx', '.flv', '.vob', '.iso'}
# 1953x04, S1940E02, 1x04, S01E05, 0xSpecial 1
CODE = re.compile(r'(?<![a-z\d])S?\.?((?:18|19|20)\d\d|\d{1,2})(?:[xE](\d{1,3})(?!\d)|xSpecial (\d+))', re.I)
# « Tom & Jerry E014 The Million Dollar Cat »
EPISODE = re.compile(r'\bE(\d{2,3})\b')
AN = r'((?:18|19|20)\d\d)'
# Tout ce qui suit le titre : langue, définition, source, codec.
QUEUE = re.compile(
    r'(?:\s+-\s+|\s*[\[(]\s*|\s+)(?:'
    r'MULTI?|VOSTFR|TRUEFRENCH|FRENCH|VFF|VFQ|DOUBLON|'
    r'(?:2160|1080|720|576|480|360)[pi]|HDLight|DVD\w*|TVRip|Blu-?Ray\w*|BDRip|BRRip|WEB(?:-?DL|-?Rip)?|HDTV|'
    r'REMUX|[xh]\.? ?26[45]|HEVC|XviD|RARBG|OPTiK|Custom'
    r')(?![a-z]).*$', re.I)
# Les sigles courts ne comptent qu'après un tiret ou une parenthèse : « VO », « FR », « EN ».
QUEUE_COURTE = re.compile(r'(?:\s+-\s+|\s*[\[(]\s*)(?:VO|VF|FR|EN|ENG)\b(?![\'’]).*$')
LANGUES = [('MULTI', 'VF/VO'), ('MULT', 'VF/VO'), ('VOSTFR', 'VOSTFR'), ('TRUEFRENCH', 'VF'),
           ('FRENCH', 'VF'), ('VFF', 'VF'), ('VFQ', 'VF'), ('VF', 'VF'), ('FR', 'VF'),
           ('VO', 'VO'), ('EN', 'VO'), ('ENG', 'VO')]
PUBS = re.compile(r'^(rarbg|sample|proof)\b', re.I)


def cle(titre):
    """Forme comparable d'un titre : sans accents, ponctuation ni article initial."""
    t = titre.replace('&', ' and ').replace('½', '').replace('œ', 'oe')
    t = unicodedata.normalize('NFKD', t)
    t = ''.join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"['’`´]", '', t)
    t = re.sub(r'[^a-z0-9]+', ' ', t).strip()
    # « Titre, The » et « The Titre » donnent la même clé.
    t = re.sub(r'^(the|a|an) (?=.)', '', t)
    if re.search(r',\s*(the|a|an)\s*$', titre, re.I):
        t = re.sub(r' (the|a|an)$', '', t)
    return t.replace(' ', '')


def _langue(queue):
    for sigle, langue in LANGUES:
        if re.search(r'(?<![a-z])%s(?![a-z])' % sigle, queue, re.I):
            return langue
    return ''


def _propre(texte):
    return re.sub(r'\s+', ' ', texte).strip(' -_.')


def analyser(nom):
    """« Looney Tunes - 1953x04 - Duck Amuck - MULTI.1080p.mkv » -> dict."""
    base, ext = os.path.splitext(unicodedata.normalize('NFC', nom))
    if ext.lower() not in VIDEO or nom.startswith('.') or PUBS.match(base):
        return None
    base = base.replace('`', "'").replace('’', "'")
    if ' - ' not in base and base.count('.') > base.count(' '):
        base = base.replace('.', ' ').replace('_', ' ')
    infos = {'serie': '', 'code': '', 'episode': 0, 'annee': 0, 'langue': ''}
    reste = base
    code = CODE.search(base) or EPISODE.search(base)
    if code:
        if code.re is CODE:
            saison, numero = code.group(1), code.group(2)
            infos['code'] = '%sx%s' % (saison, numero.zfill(2) if numero else 'S' + code.group(3))
            if len(saison) == 4:
                infos['annee'] = int(saison)
        else:
            saison, numero = '', code.group(1)
        # Numéro absolu des Tom et Jerry : S1940E21 et E021 sont le même film.
        infos['episode'] = int(numero or 0) if saison in ('', '1940') else 0
        infos['serie'] = _propre(base[:code.start()])
        if cle(infos['serie']).startswith('tomandjerry'):
            infos['serie'] = 'Tom and Jerry'
        reste = base[code.end():]
    # Un espace en tête permet à QUEUE de reconnaître un nom sans titre.
    reste = ' ' + reste
    for motif in (QUEUE, QUEUE_COURTE):
        q = motif.search(reste)
        # « French Rarebit » : une langue en tête de nom fait partie du titre.
        if q and q.start() == 0 and re.match(r'\s*[a-z]+\b', q.group(), re.I) and not re.match(r'\s*\d', q.group()):
            q = motif.search(reste, len(q.group().split()[0]) + 1)
        if q:
            infos['langue'] = infos['langue'] or _langue(q.group())
            reste = reste[:q.start()]
    if not code:
        # « Série - 12 - Titre (1943) » ou « Série - 1949 - Titre - episode 05 »
        m = re.match(r'^\s*(.+?) - (\d{1,4}) - (.+)$', reste)
        if m:
            infos['serie'], reste = _propre(m.group(1)), m.group(3)
            if re.fullmatch(AN, m.group(2)):
                infos['annee'] = int(m.group(2))
        reste = re.sub(r' - [eé]pisode \d+\s*$', '', reste, flags=re.I)
        reste = re.sub(r'^\s*\d{1,3}\s+-\s+', '', reste)
    an = re.search(r'[(\[]?\b%s[)\]]' % AN, reste) or re.search(r'(?<=\S)\s+%s\s*$' % AN, reste)
    if an:
        infos['annee'] = int(an.group(1))
        reste = reste[:an.start()] + ' ' + reste[an.end():]
    elif infos['code'] and infos['annee'] % 10 == 0 and infos['serie'] == 'Tom and Jerry':
        # Tom et Jerry est rangé par décennie (S1940, S1950) : ce n'est pas l'année.
        infos['annee'] = 0
    infos['titre'] = _propre(reste)
    if not infos['titre']:
        infos['titre'] = _propre('%s E%02d' % (infos['serie'], int(numero or 0))) if code else _propre(base)
    return infos
