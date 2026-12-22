"""Assemble ce qui est connu d'un cartoon : disque, bibliothèque Kodi, wikis."""
import hashlib
import json
import os

import xbmc

from . import decors, wiki
from .commun import ADDON, AFFICHE_VIDE, PROFIL, ecrire_json, lire_json


def _cache(cartoon):
    nom = hashlib.md5(cartoon['id'].encode('utf-8')).hexdigest()
    return os.path.join(PROFIL, 'wikis', nom + '.json')


def en_cache(cartoon):
    return lire_json(_cache(cartoon))


def telecharger(cartoon):
    """Interroge les wikis et garde la réponse. Lève wiki.Injoignable."""
    trouve = wiki.chercher(cartoon)
    if not trouve.get('partiel'):
        ecrire_json(_cache(cartoon), trouve)
    return trouve


def bibliotheque(cartoon):
    """Visuels et résumé déjà connus de Kodi, si la vidéo est dans la bibliothèque."""
    for fichier in cartoon['fichiers']:
        dossier, nom = os.path.split(fichier['chemin'])
        for methode, cle in (('VideoLibrary.GetEpisodes', 'episodes'),
                             ('VideoLibrary.GetMovies', 'movies')):
            rep = json.loads(xbmc.executeJSONRPC(json.dumps({
                'jsonrpc': '2.0', 'id': 1, 'method': methode,
                'params': {'properties': ['art', 'plot', 'file'],
                           'filter': {'field': 'filename', 'operator': 'is', 'value': nom}}})))
            for e in rep.get('result', {}).get(cle, []):
                if e['file'] == fichier['chemin'] or len(rep['result'][cle]) == 1:
                    return {'art': e.get('art', {}), 'resume': e.get('plot', '')}
    return {'art': {}, 'resume': ''}


def visuels(cartoon, trouve=None, biblio=None):
    """Affiche, fond et galerie, du plus sûr au plus général."""
    images = (trouve or {}).get('images', [])
    art, art_biblio = cartoon.get('art', {}), (biblio or {}).get('art', {})
    galerie, vues = [], set()

    def ajouter(url, nom):
        if url and url not in vues:
            vues.add(url)
            galerie.append({'url': url, 'nom': nom})

    ajouter(art.get('poster'), 'Affiche')
    for i in images:
        libelle = {'affiche': 'Affiche', 'titre': 'Carton de titre', 'dessin': 'Dessin de production',
                   'generique': 'Générique'}.get(i['genre'], '')
        ajouter(i['url'], libelle)
    for role, libelle in (('poster', 'Affiche'), ('thumb', ''), ('fanart', 'Illustration')):
        ajouter(art_biblio.get(role), libelle)
    ajouter(art.get('fanart'), 'Illustration')
    ajouter(art.get('thumb'), '')
    affiches = [i['url'] for i in images if i['genre'] == 'affiche']
    titres = [i['url'] for i in images if i['genre'] == 'titre']
    autres = [i['url'] for i in images if i['genre'] in ('image', 'dessin')]
    premiere = (affiches or titres or autres or [None])[0]
    return {
        'affiche': art.get('poster') or premiere or art_biblio.get('poster')
        or art.get('thumb') or art_biblio.get('thumb') or AFFICHE_VIDE,
        'vignette': (titres or autres or [None])[0] or art.get('thumb')
        or art_biblio.get('thumb') or premiere or AFFICHE_VIDE,
        'fond': decors.pour(cartoon) if ADDON.getSettingBool('decors') else (
            art.get('fanart') or (autres or [None])[0] or art_biblio.get('fanart') or decors.pour(cartoon)),
        'galerie': galerie or [{'url': AFFICHE_VIDE, 'nom': ''}],
    }


def cartes(fiche, trouve, biblio):
    """Les anecdotes à afficher, dans l'ordre."""
    liste = [(a['cat'], a['texte']) for a in (fiche or {}).get('anecdotes', [])]
    trouve = trouve or {}
    resume = trouve.get('resume', '') if trouve.get('langue') == 'fr' else ''
    resume = resume or (biblio or {}).get('resume') or trouve.get('resume', '')
    if resume:
        if len(resume) > 520:
            resume = resume[:520].rsplit(' ', 1)[0] + '…'
        liste.append(('resume', resume))
    if ADDON.getSettingBool('notes_wiki'):
        liste += [('wiki', n) for n in trouve.get('notes', [])]
    return liste
