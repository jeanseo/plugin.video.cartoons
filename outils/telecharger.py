"""Télécharge les infos des wikis pour tous les cartoons de la médiathèque Kodi, hors de Kodi.

Les réponses vont dans le cache du plugin (addon_data/plugin.video.cacartoon/wikis), là où
Kodi les cherche : visuels, résumés et notes sont ensuite prêts. On peut interrompre (Ctrl+C)
et relancer, le script reprend où il en était.

À lancer depuis la racine du dépôt :
    python3 outils/telecharger.py [--base MyVideosNNN.db] [--profil dossier]
"""
import argparse
import glob
import os
import sqlite3
import sys
import time
import types

KODI = os.path.expanduser('~/Library/Application Support/Kodi/userdata')
PLUGIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'plugin.video.cacartoon')
PROFIL = os.path.join(KODI, 'addon_data', 'plugin.video.cacartoon')
PAUSE = 1.5  # secondes entre deux cartoons, pour ménager les wikis


def base_kodi():
    """La base vidéo de Kodi la plus récente (MyVideos131.db pour Kodi 21)."""
    bases = glob.glob(os.path.join(KODI, 'Database', 'MyVideos*.db'))
    return max(bases, key=lambda b: int(''.join(filter(str.isdigit, os.path.basename(b)))), default=None)


def faux_kodi(profil):
    """Juste assez des modules de Kodi pour importer le code du plugin."""
    xbmc = types.ModuleType('xbmc')
    xbmc.LOGDEBUG, xbmc.LOGINFO, xbmc.LOGWARNING = 0, 1, 2
    xbmc.log = lambda *a: None
    xbmcvfs = types.ModuleType('xbmcvfs')
    xbmcvfs.translatePath = lambda p: p
    xbmcaddon = types.ModuleType('xbmcaddon')

    class Addon:
        def __init__(self, *a):
            pass

        def getAddonInfo(self, cle):
            return os.path.abspath(PLUGIN) if cle == 'path' else profil

        def getSettingBool(self, cle):
            return False

    xbmcaddon.Addon = Addon
    sys.modules.update(xbmc=xbmc, xbmcvfs=xbmcvfs, xbmcaddon=xbmcaddon)
    sys.path.insert(0, os.path.abspath(PLUGIN))


def episodes(base):
    """[(série, épisodes)] au format de JSON-RPC, lus dans la base vidéo de Kodi."""
    from resources.lib import collection
    voulues = {s['tvdb']: s['nom'] for s in collection.SERIES}
    con = sqlite3.connect('file:%s?mode=ro' % base, uri=True)
    series = []
    for ident, tvdb in con.execute("select idShow, uniqueid_value from tvshow_view where uniqueid_type = 'tvdb'"):
        if tvdb not in voulues:
            continue
        liste = [{'title': t, 'season': int(s), 'episode': int(e), 'firstaired': a or '', 'file': f,
                  'episodeid': i, 'art': {}, 'plot': p or '', 'playcount': 0, 'resume': {}}
                 for i, t, s, e, a, f, p in con.execute(
                     'select idEpisode, c00, c12, c13, c05, c18, c01 from episode_view where idShow = ?', (ident,))]
        series.append((voulues[tvdb], liste))
    return series


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--base', default=base_kodi(), help='base vidéo de Kodi')
    p.add_argument('--profil', default=PROFIL, help='dossier de données du plugin')
    args = p.parse_args()
    faux_kodi(args.profil)
    from resources.lib import collection, infos, wiki

    cartoons = collection.assembler(episodes(args.base))
    reste = [c for c in cartoons if infos.en_cache(c) is None]
    print('%d cartoons, %d déjà en cache, %d à télécharger' % (len(cartoons), len(cartoons) - len(reste), len(reste)),
          flush=True)
    echecs = []
    for n, c in enumerate(reste, 1):
        while True:
            try:
                trouve = infos.telecharger(c)
                etat = 'partiel, à refaire' if trouve.get('partiel') else '%d images, %d notes' % (
                    len(trouve['images']), len(trouve['notes']))
                if trouve.get('partiel'):
                    echecs.append(c['titre'])
            except wiki.Ralenti as e:
                print('   wiki ralenti, pause de %d s' % e.attente, flush=True)
                time.sleep(e.attente)
                continue
            except wiki.Injoignable as e:
                etat = 'échec : %s' % e
                echecs.append(c['titre'])
            break
        print('%4d/%d  %s (%s) : %s' % (n, len(reste), c['titre'], c['annee'] or '?', etat), flush=True)
        time.sleep(PAUSE)
    print('Terminé. %d échecs%s' % (len(echecs), ' (relancer le script pour les reprendre)' if echecs else ''))


if __name__ == '__main__':
    main()
