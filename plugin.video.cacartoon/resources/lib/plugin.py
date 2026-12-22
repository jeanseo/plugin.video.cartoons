"""Menus du plugin."""
import os
import random
import urllib.parse

import xbmc
import xbmcgui
import xbmcplugin

from . import collection, decors, fiche, infos, motscles, noms, wiki
from .commun import ADDON, AFFICHE_VIDE, FANART, MEDIA, log

TITRE = 'Ça Cartoon'
FENETRE_VIDEOS = 10025


def url(**params):
    return 'plugin://plugin.video.cacartoon/?' + urllib.parse.urlencode(params)


def choisir_dossier():
    if not xbmcgui.Dialog().yesno(TITRE, 'Où sont vos cartoons ? Choisissez le dossier qui les contient tous.',
                                  yeslabel='Choisir', nolabel='Plus tard'):
        return ''
    dossier = xbmcgui.Dialog().browseSingle(0, 'Dossier des cartoons', 'video')
    if dossier:
        ADDON.setSetting('dossier', dossier)
    return dossier


def cartoons(forcer=False):
    racine = ADDON.getSetting('dossier') or choisir_dossier()
    if not racine:
        return []
    liste = None if forcer else collection.charger(racine)
    if liste is not None:
        return liste
    barre = xbmcgui.DialogProgress()
    barre.create(TITRE, 'Lecture du dossier…')
    annule = []

    def avancement(dossier):
        barre.update(0, os.path.basename(dossier.rstrip('/\\')) or dossier)
        if barre.iscanceled():
            annule.append(1)
            return False
        return True

    try:
        liste = collection.scanner(racine, avancement)
    finally:
        barre.close()
    # Un parcours interrompu, ou un partage réseau éteint, n'écrase pas l'index.
    if annule:
        return collection.charger(racine) or liste
    if not liste:
        xbmcgui.Dialog().ok(TITRE, 'Aucune vidéo trouvée dans ce dossier. Vérifiez que le partage est bien allumé.')
        return collection.charger(racine) or []
    collection.enregistrer(racine, liste)
    log('%d cartoons trouvés' % len(liste))
    return liste


FONDS_CATEGORIES = {'apparition': 'rideau', 'celebrite': 'ville', 'film': 'ville', 'prix': 'rayons',
                    'coulisses': 'rideau', 'musique': 'iris'}


def vignette(icone, fond):
    """icone : une image du menu, ou l'adresse complète d'une autre image."""
    image = icone if '/' in icone or '\\' in icone else os.path.join(MEDIA, 'menus', icone + '.jpg')
    return {'icon': image, 'thumb': image, 'fanart': fond}


class Menu:
    def __init__(self, poignee):
        self.h = poignee
        xbmcplugin.setPluginFanart(poignee, FANART)

    def dossier(self, libelle, aide='', icone='tous', fond=FANART, **params):
        item = xbmcgui.ListItem(libelle)
        item.setArt(vignette(icone, fond))
        item.getVideoInfoTag().setPlot(aide)
        xbmcplugin.addDirectoryItem(self.h, url(**params), item, True)

    def action(self, libelle, aide='', icone='tous', fond=FANART, **params):
        item = xbmcgui.ListItem(libelle)
        item.setArt(vignette(icone, fond))
        item.getVideoInfoTag().setPlot(aide)
        xbmcplugin.addDirectoryItem(self.h, url(**params), item, False)

    def cartoon(self, c, base):
        f = base.pour(c)
        v = infos.visuels(c, infos.en_cache(c))
        item = xbmcgui.ListItem(c['titre'])
        item.setArt({'poster': v['affiche'], 'thumb': v['vignette'], 'icon': v['vignette'],
                     'fanart': v['fond']})
        tag = item.getVideoInfoTag()
        tag.setMediaType('video')
        tag.setTitle(c['titre'])
        if c['annee']:
            tag.setYear(c['annee'])
        tag.setPlot('\n\n'.join(a['texte'] for a in f['anecdotes']) if f else '')
        if f:
            tag.setTagLine('%d anecdote%s' % (len(f['anecdotes']), 's' * (len(f['anecdotes']) > 1)))
        item.addContextMenuItems([('Lire directement', 'RunPlugin(%s)' % url(mode='lire', id=c['id']))])
        xbmcplugin.addDirectoryItem(self.h, url(mode='fiche', id=c['id']), item, False)

    def fin(self, contenu='', tris=(), cache=True):
        if contenu:
            xbmcplugin.setContent(self.h, contenu)
        for t in tris:
            xbmcplugin.addSortMethod(self.h, t)
        xbmcplugin.endOfDirectory(self.h, cacheToDisc=cache)
        # Vue « Mur d'infos » d'Estuary : les affiches, avec les anecdotes à côté.
        if contenu and ADDON.getSettingBool('vue_affiches') and xbmc.getSkinDir() == 'skin.estuary':
            xbmc.sleep(200)
            xbmc.executebuiltin('Container.SetViewMode(54)')


def accueil(m, _):
    liste = cartoons()
    if not liste:
        m.action('Choisir le dossier des cartoons', mode='choisir', icone='choisir', fond=decors.image('maison'))
        return m.fin(cache=False)
    base = collection.Anecdotes()
    avec = [f for f in (base.pour(c) for c in liste) if f]
    m.dossier('Tous les cartoons (%d)' % len(liste), mode='liste')
    m.dossier('Par personnage', 'Titi, Sam le Pirate, Coyote…', mode='mots', sorte='personnages',
              icone='personnages', fond=decors.image('maison'))
    m.dossier('Par thème', 'Musique, Noël, cinéma, western…', mode='mots', sorte='themes',
              icone='themes', fond=decors.image('campagne'))
    m.dossier('Par année', mode='annees', icone='annees', fond=decors.image('rayons'))
    m.dossier('Par dossier', mode='dossiers', icone='dossiers', fond=decors.image('maison'))
    if avec:
        m.dossier('Avec anecdotes (%d)' % len(avec), mode='liste', filtre='anecdotes',
                  icone='anecdotes', fond=decors.image('iris'))
    for cat, nom in collection.CATEGORIES:
        n = sum(any(a['cat'] == cat for a in f['anecdotes']) for f in avec)
        if n:
            m.dossier('%s (%d)' % (nom, n), mode='liste', filtre='cat', valeur=cat,
                      icone=cat, fond=decors.image(FONDS_CATEGORIES[cat]))
    m.dossier('Rechercher', 'Un titre, un personnage, un thème, une célébrité. On peut les combiner : « titi noël ».',
              mode='recherche', icone='recherche', fond=decors.image('foret'))
    m.action('Un cartoon au hasard', mode='hasard', icone='hasard', fond=decors.image('desert'))
    m.action('Télécharger tous les visuels', 'Prépare affiches et images de toute la collection. '
             'Interruptible, et la reprise continue où elle en était.', mode='telecharger',
             icone='telecharger', fond=decors.image('campagne'))
    m.action('Relire le dossier', 'À faire après avoir ajouté des cartoons.', mode='relire',
             icone='relire', fond=decors.image('campagne'))
    m.fin(cache=False)


def filtrer(liste, base, p):
    filtre, valeur = p.get('filtre'), p.get('valeur', '')
    if filtre == 'anecdotes':
        return [c for c in liste if base.pour(c)]
    if filtre == 'cat':
        return [c for c in liste
                if any(a['cat'] == valeur for a in (base.pour(c) or {}).get('anecdotes', []))]
    if filtre == 'annee':
        return [c for c in liste if c['annee'] == int(valeur)]
    if filtre == 'dossier':
        return [c for c in liste if valeur in c['dossiers']]
    if filtre == 'texte':
        return motscles.MotsCles().rechercher(
            liste, valeur, lambda c: [a['texte'] for a in (base.pour(c) or {}).get('anecdotes', [])])
    if filtre in motscles.SORTES:
        mots = motscles.MotsCles()
        return [c for c in liste if mots.a(c, filtre, valeur)]
    return liste


def liste(m, p):
    base = collection.Anecdotes()
    for c in filtrer(cartoons(), base, p):
        m.cartoon(c, base)
    m.fin('movies', (xbmcplugin.SORT_METHOD_UNSORTED, xbmcplugin.SORT_METHOD_LABEL_IGNORE_THE,
                     xbmcplugin.SORT_METHOD_VIDEO_YEAR), cache=False)


def _groupes(m, valeurs, filtre, icone, fond):
    compte = {}
    for v in valeurs:
        compte[v] = compte.get(v, 0) + 1
    for v in sorted(compte):
        m.dossier('%s (%d)' % (v or 'Année inconnue', compte[v]), mode='liste',
                  filtre=filtre, valeur=v, icone=icone, fond=fond)
    m.fin(cache=False)


def mots(m, p):
    """La liste des personnages, ou celle des thèmes."""
    sorte, base = p['sorte'], motscles.MotsCles()
    trouves = base.compter(cartoons(), sorte)
    if sorte == 'personnages':
        # Les vedettes d'abord.
        ordre = sorted(trouves, key=lambda k: (-len(trouves[k]), base.nom(sorte, k)))
    else:
        ordre = sorted(trouves, key=lambda k: noms.cle(base.nom(sorte, k)))
    for k in ordre:
        if sorte == 'themes':
            icone = os.path.join(MEDIA, 'themes', k + '.jpg')
        else:
            icone = _portrait(trouves[k], k, base)
        m.dossier('%s (%d)' % (base.nom(sorte, k), len(trouves[k])), mode='liste', filtre=sorte, valeur=k,
                  icone=icone, fond=decors.pour(trouves[k][0]))
    m.fin(cache=False)


def _portrait(liste, personnage, base):
    """L'image d'un cartoon déjà téléchargé où le personnage tient la vedette."""
    for c in sorted(liste, key=lambda c: base.pour(c)['personnages'].index(personnage))[:12]:
        v = infos.visuels(c, infos.en_cache(c))['vignette']
        if v != AFFICHE_VIDE:
            return v
    return 'personnages'


def annees(m, _):
    _groupes(m, [c['annee'] for c in cartoons()], 'annee', 'annees', decors.image('rayons'))


def dossiers(m, _):
    _groupes(m, [d for c in cartoons() for d in c['dossiers']], 'dossier',
             'dossiers', decors.image('maison'))


def recherche(m, _):
    texte = xbmcgui.Dialog().input('Titre, personnage, thème, célébrité…')
    if not texte:
        return xbmcplugin.endOfDirectory(m.h, succeeded=False)
    liste(m, {'filtre': 'texte', 'valeur': texte})


def trouver(ident):
    return next((c for c in cartoons() if c['id'] == ident), None)


def jouer(c):
    fichiers = c['fichiers']
    n = 0
    if len(fichiers) > 1:
        n = xbmcgui.Dialog().select('Quelle version ?', ['%s  ·  %s' % (f['dossier'], f['nom']) for f in fichiers])
        if n < 0:
            return
    item = xbmcgui.ListItem(c['titre'], path=fichiers[n]['chemin'])
    v = infos.visuels(c, infos.en_cache(c))
    item.setArt({'poster': v['affiche'], 'thumb': v['vignette'], 'fanart': v['fond']})
    tag = item.getVideoInfoTag()
    tag.setTitle(c['titre'])
    if c['annee']:
        tag.setYear(c['annee'])
    xbmc.Player().play(fichiers[n]['chemin'], item)


def montrer(c):
    if not c:
        return
    choix = fiche.ouvrir(c, collection.Anecdotes().pour(c), motscles.MotsCles())
    if choix == 'lire':
        jouer(c)
    elif choix:
        sorte, mot = choix
        cible = url(mode='liste', filtre=sorte, valeur=mot)
        if xbmcgui.getCurrentWindowId() == FENETRE_VIDEOS:
            xbmc.executebuiltin('Container.Update(%s)' % cible)
        else:
            xbmc.executebuiltin('ActivateWindow(videos,%s,return)' % cible)


def telecharger():
    if not ADDON.getSettingBool('en_ligne'):
        xbmcgui.Dialog().ok(TITRE, 'La recherche sur Internet est désactivée dans les réglages.')
        return
    reste = [c for c in cartoons() if infos.en_cache(c) is None]
    if not reste:
        xbmcgui.Dialog().ok(TITRE, 'Tous les visuels sont déjà là.')
        return
    barre = xbmcgui.DialogProgress()
    barre.create(TITRE, 'Recherche des visuels…')
    moniteur, echecs, faits = xbmc.Monitor(), 0, 0
    for n, c in enumerate(reste):
        if barre.iscanceled() or moniteur.abortRequested():
            break
        barre.update(int(100 * n / len(reste)), '%s\n%d / %d' % (c['titre'], n + 1, len(reste)))
        try:
            infos.telecharger(c)
            echecs, faits = 0, faits + 1
        except wiki.Injoignable as e:
            log('%s : %s' % (c['titre'], e), xbmc.LOGWARNING)
            echecs += 1
            if echecs >= 5:
                break
        moniteur.waitForAbort(0.5)
    barre.close()
    if echecs >= 5:
        xbmcgui.Dialog().ok(TITRE, 'Les wikis ne répondent plus. Relancez plus tard, la reprise continuera ici.')
    else:
        xbmcgui.Dialog().notification(TITRE, '%d fiches préparées' % faits, os.path.join(MEDIA, 'icone.png'))
    xbmc.executebuiltin('Container.Refresh')


PAGES = {'': accueil, 'liste': liste, 'mots': mots, 'annees': annees, 'dossiers': dossiers, 'recherche': recherche}


def run(argv):
    poignee = int(argv[1]) if len(argv) > 1 else -1
    p = dict(urllib.parse.parse_qsl(argv[2].lstrip('?'))) if len(argv) > 2 else {}
    mode = p.get('mode', '')
    if mode in PAGES:
        PAGES[mode](Menu(poignee), p)
    elif mode == 'fiche':
        montrer(trouver(p['id']))
    elif mode == 'lire':
        c = trouver(p['id'])
        if c:
            jouer(c)
    elif mode == 'hasard':
        tous = cartoons()
        if tous:
            montrer(random.choice(tous))
    elif mode == 'telecharger':
        telecharger()
    elif mode == 'relire':
        n = len(cartoons(forcer=True))
        xbmcgui.Dialog().notification(TITRE, '%d cartoons' % n, os.path.join(MEDIA, 'icone.png'))
        xbmc.executebuiltin('Container.Refresh')
    elif mode == 'choisir':
        if choisir_dossier():
            xbmc.executebuiltin('Container.Refresh')
