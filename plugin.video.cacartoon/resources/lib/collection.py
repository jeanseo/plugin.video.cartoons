"""Les cartoons des séries de la médiathèque, et la base d'anecdotes."""
import json
import os
import re

import xbmc

from . import noms
from .commun import DONNEES, lire_json

# Séries reconnues comme cartoons, par leur identifiant TheTVDB.
SERIES = lire_json(os.path.join(DONNEES, 'series.json'))
CATEGORIES = [
    ('apparition', 'Premières apparitions'),
    ('celebrite', 'Célébrités'),
    ('film', "Clins d'œil et parodies"),
    ('prix', 'Oscars et palmarès'),
    ('musique', 'Musique'),
    ('coulisses', 'Coulisses'),
]
with open(os.path.join(DONNEES, 'annees.json'), encoding='utf-8') as _f:
    _ANNEES = {serie: {noms.cle(t): a for t, a in films.items()} for serie, films in json.load(_f).items()}


class Anecdotes:
    def __init__(self):
        self.par_cle = {}
        with open(os.path.join(DONNEES, 'anecdotes.json'), encoding='utf-8') as f:
            for fiche in json.load(f):
                for titre in [fiche['titre']] + fiche.get('alias', []):
                    self.par_cle.setdefault(noms.cle(titre), []).append(fiche)

    def pour(self, cartoon):
        for fiche in self.par_cle.get(noms.cle(cartoon['titre']), []):
            an = cartoon.get('annee')
            # Un an d'écart toléré : les sources ne datent pas toutes pareil.
            if not an or abs(an - fiche['annee']) <= 1:
                return fiche
        return None


def _rpc(methode, **params):
    rep = json.loads(xbmc.executeJSONRPC(json.dumps(
        {'jsonrpc': '2.0', 'id': 1, 'method': methode, 'params': params})))
    return rep.get('result') or {}


def series_presentes():
    """[(tvshowid, réglage de series.json)] : les séries de la médiathèque reconnues par leur identifiant TVDB."""
    voulues = {s['tvdb']: s for s in SERIES}
    trouvees = []
    for s in _rpc('VideoLibrary.GetTVShows', properties=['title', 'uniqueid']).get('tvshows', []):
        reglage = voulues.get(str((s.get('uniqueid') or {}).get('tvdb', '')))
        if reglage:
            trouvees.append((s['tvshowid'], reglage))
    return trouvees


def garder(reglage, episodes):
    """« MGM Cartoons » mêle Tex Avery, Tom et Jerry et les autres : `seulement` ne garde qu'une liste de titres."""
    liste = _ANNEES.get(reglage.get('seulement'))
    if liste is None:
        return episodes
    return [e for e in episodes if noms.cle(e.get('title') or '') in liste]


def depuis_mediatheque():
    """Les cartoons des séries reconnues, lus dans la médiathèque de Kodi."""
    series = []
    for ident, reglage in series_presentes():
        episodes = _rpc('VideoLibrary.GetEpisodes', tvshowid=ident,
                        properties=['title', 'season', 'episode', 'firstaired', 'file', 'art', 'plot',
                                    'playcount', 'resume'])
        series.append((reglage['nom'], garder(reglage, episodes.get('episodes', []))))
    return assembler(series)


def assembler(series):
    """series : [(nom, épisodes de JSON-RPC)]. Un même épisode peut avoir plusieurs fichiers.

    Plusieurs séries TVDB peuvent porter le même nom (Disney, Tex Avery) et se recouper :
    un film présent dans deux d'entre elles ne compte qu'une fois.
    """
    groupes = {}
    for n, (nom, episodes) in enumerate(series):
        for e in episodes:
            groupes.setdefault((nom, n, e['season'], e['episode']), []).append(e)
    cartoons, deja = [], {}
    for (nom, n, _, _), versions in groupes.items():
        c = _cartoon(nom, versions)
        cle = (nom, noms.cle(c['titre']))
        autre = next((a for a, m in deja.get(cle, []) if m != n and abs(a['annee'] - c['annee']) <= 1), None)
        if autre:
            _fusionner(autre, c)
            continue
        deja.setdefault(cle, []).append((c, n))
        cartoons.append(c)
    cartoons.sort(key=lambda c: (c['annee'] or 9999, c['serie'], c['code'], c['titre'].lower()))
    return cartoons


def _fusionner(c, autre):
    """Ajoute à `c` les fichiers d'un doublon venu d'une autre série."""
    chemins = {f['chemin'] for f in c['fichiers']}
    c['fichiers'] += [f for f in autre['fichiers'] if f['chemin'] not in chemins]
    c['vu'] = max(c['vu'], autre['vu'])
    if autre.get('reprise') and not c.get('reprise'):
        c['reprise'] = autre['reprise']
    for k, v in autre['biblio']['art'].items():
        c['biblio']['art'].setdefault(k, v)
    c['biblio']['resume'] = c['biblio']['resume'] or autre['biblio']['resume']


def marquer(cartoon, vu):
    """Marque toutes les versions du cartoon comme vues ou non vues."""
    for f in cartoon['fichiers']:
        _rpc('VideoLibrary.SetEpisodeDetails', episodeid=f['episodeid'], playcount=1 if vu else 0,
             resume={'position': 0, 'total': 0})


def _annee_connue(c):
    # Les Tom et Jerry et les Tex Avery ne portent pas toujours leur année.
    contexte = noms.cle(' '.join([c['serie']] + c['dossiers']))
    for serie, films in _ANNEES.items():
        if serie in contexte:
            return films.get(noms.cle(c['titre']), 0)
    return 0


def _nom_fichier(chemin):
    return re.split(r'[/\\]', chemin.rstrip('/\\'))[-1]


def _cartoon(serie, versions):
    e = versions[0]
    fichiers = []
    for v in versions:
        nom = _nom_fichier(v['file'])
        lu = noms.analyser(nom) or {}
        fichiers.append({'chemin': v['file'], 'langue': lu.get('langue', ''), 'nom': nom, 'dossier': serie,
                         'episodeid': v['episodeid']})
    titre = e.get('title') or (noms.analyser(fichiers[0]['nom']) or {}).get('titre') or e.get('label', '')
    an = re.match(r'(1[89]|20)\d\d', e.get('firstaired') or '')
    c = {'titre': titre, 'annee': int(an.group()) if an else 0,
         'code': '%sx%02d' % (e['season'], e['episode']),
         'serie': serie, 'dossiers': [serie], 'art': {}, 'fichiers': fichiers,
         'biblio': {'art': {r: u for r, u in (e.get('art') or {}).items() if r in ('thumb', 'fanart')},
                    'resume': e.get('plot', '')}}
    # Vu si l'une des versions l'a été ; la reprise vient de la version entamée.
    c['vu'] = max(v.get('playcount') or 0 for v in versions)
    reprise = next((v['resume'] for v in versions if (v.get('resume') or {}).get('position')), None)
    if reprise:
        c['reprise'] = [reprise['position'], reprise['total']]
    # Tom et Jerry est rangé par décennie (saison 1940, 1950) : ce n'est pas l'année.
    if not c['annee'] and len(str(e['season'])) == 4 and serie != 'Tom and Jerry':
        c['annee'] = e['season']
    if not c['annee']:
        c['annee'] = _annee_connue(c)
    c['id'] = '%s-%s' % (noms.cle(c['titre']), c['code'] or c['annee'])
    return c
