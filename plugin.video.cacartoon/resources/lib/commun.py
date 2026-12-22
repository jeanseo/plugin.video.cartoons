import json
import os

import xbmc
import xbmcaddon
import xbmcvfs

ADDON = xbmcaddon.Addon('plugin.video.cacartoon')
CHEMIN = xbmcvfs.translatePath(ADDON.getAddonInfo('path'))
PROFIL = xbmcvfs.translatePath(ADDON.getAddonInfo('profile'))
DONNEES = os.path.join(CHEMIN, 'resources', 'data')
MEDIA = os.path.join(CHEMIN, 'resources', 'media')
FANART = os.path.join(MEDIA, 'fond.jpg')
AFFICHE_VIDE = os.path.join(MEDIA, 'affiche-retro.jpg')
TEXTURES = os.path.join(CHEMIN, 'resources', 'skins', 'Default', 'media')


def log(message, niveau=xbmc.LOGINFO):
    xbmc.log('[Ça Cartoon] %s' % message, niveau)


def lire_json(chemin):
    try:
        with open(chemin, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def ecrire_json(chemin, donnees):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    provisoire = chemin + '.tmp'
    with open(provisoire, 'w', encoding='utf-8') as f:
        json.dump(donnees, f, ensure_ascii=False)
    os.replace(provisoire, chemin)
