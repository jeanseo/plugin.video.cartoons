"""Parcours du dossier, regroupement des doublons et base d'anecdotes."""
import difflib
import json
import os
import time

import xbmcvfs

from . import noms
from .commun import DONNEES, PROFIL, lire_json, ecrire_json

INDEX = os.path.join(PROFIL, 'collection.json')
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


def _joindre(dossier, nom):
    sep = '\\' if '\\' in dossier and '/' not in dossier else '/'
    return dossier.rstrip('/\\') + sep + nom


def _fichiers(racine, avancement):
    pile = [(racine, '')]
    while pile:
        dossier, haut = pile.pop()
        if avancement and avancement(dossier) is False:
            return
        sous, fichiers = xbmcvfs.listdir(dossier.rstrip('/\\') + '/')
        bas = {f.lower(): f for f in fichiers}
        for nom in fichiers:
            yield dossier, haut, nom, bas
        for s in sous:
            if not s.startswith(('.', '@', '#')):
                pile.append((_joindre(dossier, s), haut or s))


def _visuels_locaux(dossier, nom, voisins):
    base = os.path.splitext(nom)[0].lower()
    trouves = {}
    for role, suffixes in (('poster', ('-poster',)), ('fanart', ('-fanart',)),
                           ('thumb', ('-thumb', ''))):
        for suffixe in suffixes:
            for ext in ('.jpg', '.png', '.webp'):
                if role not in trouves and base + suffixe + ext in voisins:
                    trouves[role] = _joindre(dossier, voisins[base + suffixe + ext])
    return trouves


def scanner(racine, avancement=None):
    """Retourne la collection, un même cartoon pouvant avoir plusieurs fichiers."""
    par_cle = {}
    for dossier, haut, nom, voisins in _fichiers(racine, avancement):
        infos = noms.analyser(nom)
        if not infos:
            continue
        infos.update(chemin=_joindre(dossier, nom), nom=nom, dossier=haut or 'À la racine',
                     art=_visuels_locaux(dossier, nom, voisins))
        par_cle.setdefault(_cle_groupe(infos), []).append(infos)
    groupes = []
    for versions in par_cle.values():
        # Deux codes d'années différentes : un remake du même titre, pas un doublon.
        annees = sorted({v['annee'] for v in versions if len(v['code'].split('x')[0]) == 4 and v['annee']})
        if len(annees) > 1 and annees[-1] - annees[0] > 1:
            paquets = {a: [] for a in annees}
            for v in versions:
                paquets[min(annees, key=lambda a: abs(a - (v['annee'] or annees[0])))].append(v)
            groupes += [g for g in paquets.values() if g]
        else:
            groupes.append(versions)
    cartoons = [_cartoon(g) for g in _rapprocher(groupes)]
    cartoons.sort(key=lambda c: (c['annee'] or 9999, c['code'], c['titre'].lower()))
    return cartoons


def _cle_groupe(infos):
    # Les Tom et Jerry portent le même numéro partout, alors que certains titres sont abîmés.
    if infos['episode'] and infos['serie'] == 'Tom and Jerry':
        return 'tomandjerry%03d' % infos['episode']
    return noms.cle(infos['titre']) or infos['nom']


def _qualite(infos):
    """Le mieux nommé donne son titre et son année au cartoon."""
    return (bool(infos['code']) and bool(infos['annee']), bool(infos['code']), bool(infos['annee']))


def _rapprocher(groupes):
    """Réunit « Bedeviled Rabbit » et « Bedevilled Rabbit », même année."""
    par_annee, sortie = {}, []
    for g in sorted(groupes, key=lambda g: not any(v['code'] for v in g)):
        chef = max(g, key=_qualite)
        cle = noms.cle(chef['titre'])
        voisins = par_annee.setdefault(chef['annee'], [])
        if chef['annee'] and not chef['code'] and len(cle) > 8:
            proche = next((v for k, v in voisins if difflib.SequenceMatcher(None, k, cle).ratio() >= 0.93), None)
            if proche is not None:
                proche.extend(g)
                continue
        voisins.append((cle, g))
        sortie.append(g)
    return sortie


def _annee_connue(c):
    # Les Tom et Jerry et les Tex Avery ne portent pas toujours leur année.
    contexte = noms.cle(' '.join([c['serie']] + c['dossiers']))
    for serie, films in _ANNEES.items():
        if serie in contexte:
            return films.get(noms.cle(c['titre']), 0)
    return 0


def _cartoon(versions):
    versions = sorted(versions, key=_qualite, reverse=True)
    chef = versions[0]
    c = {'titre': chef['titre'], 'annee': chef['annee'], 'code': chef['code'],
         'serie': next((v['serie'] for v in versions if v['serie']), ''),
         'dossiers': sorted({v['dossier'] for v in versions}), 'art': {},
         'fichiers': [{'chemin': v['chemin'], 'langue': v['langue'], 'nom': v['nom'],
                       'dossier': v['dossier']} for v in versions]}
    for v in versions:
        c['annee'] = c['annee'] or v['annee']
        for role, chemin in v['art'].items():
            c['art'].setdefault(role, chemin)
    if not c['annee']:
        c['annee'] = _annee_connue(c)
    c['id'] = '%s-%s' % (noms.cle(c['titre']), c['code'] or c['annee'])
    return c


def charger(racine):
    index = lire_json(INDEX)
    if index and index.get('racine') == racine:
        return index['cartoons']
    return None


def enregistrer(racine, cartoons):
    ecrire_json(INDEX, {'racine': racine, 'date': time.time(), 'cartoons': cartoons})
