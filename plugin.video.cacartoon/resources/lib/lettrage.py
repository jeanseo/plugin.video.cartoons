"""Compose un titre avec les lettres dessinées, car Kodi ne charge pas les polices d'une extension."""
import os
import unicodedata
import zlib

import xbmcgui

from .commun import DONNEES, TEXTURES, lire_json

_M = lire_json(os.path.join(DONNEES, 'lettres.json'))
REMPLACEMENTS = {"'": '\u2019', '`': '\u2019', '\u2018': '\u2019', '\u201c': '"', '\u201d': '"', '\u2014': '\u2013', '½': ' 1/2'}


def _codes(texte):
    """Code de chaque lettre, None pour une espace. Une lettre inconnue perd son accent."""
    for c in ''.join(REMPLACEMENTS.get(c, c) for c in texte):
        if c.isspace():
            yield None
            continue
        for essai in (c, unicodedata.normalize('NFD', c)[0]):
            if '%04x' % ord(essai) in _M['avances']:
                yield '%04x' % ord(essai)
                break


def composer(texte, x, y, largeur, hauteur):
    """Les images qui forment le titre, centrées en hauteur et réduites s'il est long."""
    codes = list(_codes(texte))
    total = sum(_M['avances'][c] if c else _M['espace'] for c in codes) or 1
    ech = min(hauteur / _M['hauteur'], largeur / (total + 2 * _M['marge']))
    h = int(_M['hauteur'] * ech)
    y += (hauteur - h) // 2
    reliefs, faces, plume = [], [], x
    for n, c in enumerate(codes):
        if c is None:
            plume += _M['espace'] * ech
            continue
        avance = _M['avances'][c]
        # Petit sautillement, toujours le même pour un titre donné.
        saut = (zlib.crc32(('%d%s' % (n, texte)).encode('utf-8')) % 9 - 4) * ech
        for lot, couche in ((reliefs, 'r'), (faces, 'f')):
            lot.append(xbmcgui.ControlImage(
                int(plume), int(y + saut), int((int(avance) + 2 * _M['marge'] + 6) * ech), h,
                os.path.join(TEXTURES, 'lettres', c + couche + '.png')))
        plume += avance * ech
    # Tous les reliefs d'abord, sinon l'ombre d'une lettre couvre la précédente.
    return reliefs + faces
