"""Menus du plugin."""
import os
import random
import time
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


_LISTE = []


def cartoons():
    """Les cartoons de la médiathèque, lus une fois par appel du plugin."""
    if not _LISTE:
        _LISTE.extend(collection.depuis_mediatheque())
        log('%d cartoons dans la médiathèque' % len(_LISTE), xbmc.LOGDEBUG)
    return _LISTE


def noms_series():
    return ', '.join(s.get('titre', s['nom']) for s in collection.SERIES)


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

    def cartoon(self, c, base, cles):
        f = base.pour(c)
        v = infos.visuels(c, infos.en_cache(c))
        item = xbmcgui.ListItem(c['titre'])
        # Pas d'affiche : Estuary la préférerait à la vignette, en case verticale.
        item.setArt({'thumb': v['vignette'], 'icon': v['vignette'], 'fanart': v['fond']})
        tag = item.getVideoInfoTag()
        tag.setMediaType('video')
        tag.setTitle(c['titre'])
        if c['annee']:
            tag.setYear(c['annee'])
        tag.setPlot('\n\n'.join(a['texte'] for a in f['anecdotes']) if f else '')
        realisateurs = cles.pour(c)['realisateurs']
        tag.setDirectors(realisateurs)
        # Le Mur d'infos d'Estuary montre l'accroche au-dessus des anecdotes, pas le réalisateur.
        accroche = ['Réalisé par ' + motscles.enumerer(realisateurs)] if realisateurs else []
        if f:
            accroche.append('%d anecdote%s' % (len(f['anecdotes']), 's' * (len(f['anecdotes']) > 1)))
        tag.setTagLine('  ·  '.join(accroche))
        tag.setPlaycount(c.get('vu', 0))
        if c.get('reprise'):
            tag.setResumePoint(*c['reprise'])
        vu = ('Marquer comme non vu', 'nonvu') if c.get('vu') else ('Marquer comme vu', 'vu')
        item.addContextMenuItems([('Lire directement', 'RunPlugin(%s)' % url(mode='lire', id=c['id'])),
                                  (vu[0], 'RunPlugin(%s)' % url(mode=vu[1], id=c['id']))])
        xbmcplugin.addDirectoryItem(self.h, url(mode='fiche', id=c['id']), item, False)

    def fin(self, contenu='', tris=(), cache=True):
        if contenu:
            xbmcplugin.setContent(self.h, contenu)
        for t in tris:
            xbmcplugin.addSortMethod(self.h, t)
        xbmcplugin.endOfDirectory(self.h, cacheToDisc=cache)
        # Vue « Mur d'infos » d'Estuary : les vignettes, avec les anecdotes à côté.
        if contenu and ADDON.getSettingBool('vue_affiches') and xbmc.getSkinDir() == 'skin.estuary':
            xbmc.sleep(200)
            xbmc.executebuiltin('Container.SetViewMode(54)')


def accueil(m, _):
    liste = cartoons()
    if not liste:
        m.action('Aucun cartoon dans la médiathèque',
                 'Ajoutez vos cartoons à la médiathèque comme séries TV, avec le scraper The TVDB. '
                 'Séries reconnues : %s.' % noms_series(),
                 mode='relire', icone='choisir', fond=decors.image('maison'))
        return m.fin(cache=False)
    base = collection.Anecdotes()
    avec = [f for f in (base.pour(c) for c in liste) if f]
    m.dossier('Tous les cartoons (%d)' % len(liste), mode='liste')
    pas_vus = sum(1 for c in liste if not c.get('vu'))
    if pas_vus:
        m.dossier('Pas encore vus (%d)' % pas_vus, mode='liste', filtre='pasvus')
    m.dossier('Par personnage', 'Titi, Coyote, Droopy, Mickey…', mode='mots', sorte='personnages',
              icone='personnages', fond=decors.image('maison'))
    m.dossier('Par thème', 'Musique, Noël, cinéma, western…', mode='mots', sorte='themes',
              icone='themes', fond=decors.image('campagne'))
    m.dossier('Par réalisateur', 'Chuck Jones, Tex Avery, Jack Hannah…', mode='mots', sorte='realisateurs',
              icone='coulisses', fond=decors.image('rideau'))
    m.dossier('Par année', mode='annees', icone='annees', fond=decors.image('rayons'))
    if len({c['serie'] for c in liste}) > 1:
        m.dossier('Par série', mode='series', icone='dossiers', fond=decors.image('maison'))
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
    m.action('Mettre à jour la médiathèque', 'À faire après avoir ajouté des cartoons. '
             'Séries reconnues : %s.' % noms_series(), mode='relire',
             icone='relire', fond=decors.image('campagne'))
    m.fin(cache=False)


def filtrer(liste, base, p):
    filtre, valeur = p.get('filtre'), p.get('valeur', '')
    if filtre == 'pasvus':
        return [c for c in liste if not c.get('vu')]
    if filtre == 'anecdotes':
        return [c for c in liste if base.pour(c)]
    if filtre == 'cat':
        return [c for c in liste
                if any(a['cat'] == valeur for a in (base.pour(c) or {}).get('anecdotes', []))]
    if filtre == 'annee':
        return [c for c in liste if c['annee'] == int(valeur)]
    if filtre == 'serie':
        return [c for c in liste if c['serie'] == valeur]
    if filtre == 'texte':
        return motscles.MotsCles().rechercher(
            liste, valeur, lambda c: [a['texte'] for a in (base.pour(c) or {}).get('anecdotes', [])])
    if filtre in motscles.SORTES:
        mots = motscles.MotsCles()
        return [c for c in liste if mots.a(c, filtre, valeur)]
    return liste


def liste(m, p):
    base, cles = collection.Anecdotes(), motscles.MotsCles()
    trouves = filtrer(cartoons(), base, p)
    for c in trouves:
        m.cartoon(c, base, cles)
    # « videos » : cases horizontales dans le Mur d'infos d'Estuary, proches du 4/3 des cartoons.
    m.fin('videos', (xbmcplugin.SORT_METHOD_UNSORTED, xbmcplugin.SORT_METHOD_LABEL_IGNORE_THE,
                     xbmcplugin.SORT_METHOD_VIDEO_YEAR), cache=False)
    demander_visuels(trouves)


# Téléchargement des visuels en arrière-plan. L'état est gardé dans les propriétés de la
# fenêtre d'accueil de Kodi, partagées par tous les appels du plugin et effacées au redémarrage.
ACCUEIL = 10000
FILE, ACTIF, ECHECS = 'cacartoon.file', 'cacartoon.actif', 'cacartoon.echecs'
RAFRAICHIR_TOUTES = 10  # secondes
PAUSE = 1.5  # secondes entre deux cartoons, pour ménager Wikipédia


def demander_visuels(liste):
    """Met en file les cartoons affichés sans visuels, et lance le téléchargement si besoin."""
    if not ADDON.getSettingBool('en_ligne'):
        return
    w = xbmcgui.Window(ACCUEIL)
    echecs = set(w.getProperty(ECHECS).split())
    manquants = [c['id'] for c in liste if c['id'] not in echecs and infos.en_cache(c) is None]
    # La liste affichée passe avant celle d'avant : on remplace la file.
    w.setProperty(FILE, ' '.join(manquants))
    if manquants and not w.getProperty(ACTIF):
        w.setProperty(ACTIF, '1')
        xbmc.executebuiltin('RunPlugin(%s)' % url(mode='fond'))


def _rafraichir_liste():
    """Rafraîchit la liste de cartoons si elle est toujours à l'écran."""
    chemin = xbmc.getInfoLabel('Container.FolderPath')
    if (xbmc.getCondVisibility('Window.IsActive(videos)') and chemin.startswith('plugin://plugin.video.cacartoon/')
            and 'mode=liste' in chemin):
        xbmc.executebuiltin('Container.Refresh')


def telecharger_en_fond():
    w = xbmcgui.Window(ACCUEIL)
    moniteur = xbmc.Monitor()
    par_id = {c['id']: c for c in cartoons()}
    faits, de_suite, dernier = 0, 0, time.time()
    try:
        while not moniteur.abortRequested():
            file = w.getProperty(FILE).split()
            if not file:
                break
            w.setProperty(FILE, ' '.join(file[1:]))
            c = par_id.get(file[0])
            if not c or infos.en_cache(c) is not None:
                continue
            try:
                trouve = infos.telecharger(c)
                if trouve.get('partiel'):
                    raise wiki.Injoignable('un wiki n\'a pas répondu')
                de_suite, faits = 0, faits + 1
            except wiki.Ralenti as e:
                # Le cartoon repasse en tête de file, et on patiente le temps demandé.
                log('%s : %s' % (c['titre'], e), xbmc.LOGINFO)
                w.setProperty(FILE, ' '.join([c['id']] + w.getProperty(FILE).split()))
                if moniteur.waitForAbort(e.attente):
                    break
                continue
            except wiki.Injoignable as e:
                # Écarté jusqu'au redémarrage de Kodi, pour ne pas le redemander à chaque rafraîchissement.
                w.setProperty(ECHECS, (w.getProperty(ECHECS) + ' ' + c['id']).strip())
                log('%s : %s' % (c['titre'], e), xbmc.LOGWARNING)
                de_suite += 1
                if de_suite >= 5:
                    log('Les wikis ne répondent plus, téléchargement en arrière-plan arrêté', xbmc.LOGWARNING)
                    break
            if faits and time.time() - dernier >= RAFRAICHIR_TOUTES:
                _rafraichir_liste()
                faits, dernier = 0, time.time()
            moniteur.waitForAbort(PAUSE)
    finally:
        w.clearProperty(ACTIF)
    if faits:
        _rafraichir_liste()


def _groupes(m, valeurs, filtre, icone, fond):
    compte = {}
    for v in valeurs:
        compte[v] = compte.get(v, 0) + 1
    for v in sorted(compte):
        m.dossier('%s (%d)' % (v or 'Année inconnue', compte[v]), mode='liste',
                  filtre=filtre, valeur=v, icone=icone, fond=fond)
    m.fin(cache=False)


def mots(m, p):
    """La liste des personnages, des réalisateurs ou des thèmes."""
    sorte, base = p['sorte'], motscles.MotsCles()
    trouves = base.compter(cartoons(), sorte)
    if sorte in ('personnages', 'realisateurs'):
        # Les vedettes d'abord.
        ordre = sorted(trouves, key=lambda k: (-len(trouves[k]), base.nom(sorte, k)))
    else:
        ordre = sorted(trouves, key=lambda k: noms.cle(base.nom(sorte, k)))
    for k in ordre:
        if sorte == 'themes':
            icone = os.path.join(MEDIA, 'themes', k + '.jpg')
        else:
            icone = _portrait(trouves[k], sorte, k, base)
        m.dossier('%s (%d)' % (base.nom(sorte, k), len(trouves[k])), mode='liste', filtre=sorte, valeur=k,
                  icone=icone, fond=decors.pour(trouves[k][0]))
    m.fin(cache=False)


def _portrait(liste, sorte, mot, base):
    """L'image d'un cartoon déjà téléchargé où le personnage (ou le réalisateur) tient la vedette."""
    for c in sorted(liste, key=lambda c: base.pour(c)[sorte].index(mot))[:12]:
        v = infos.visuels(c, infos.en_cache(c))['vignette']
        if v != AFFICHE_VIDE:
            return v
    return 'personnages' if sorte == 'personnages' else 'coulisses'


def annees(m, _):
    _groupes(m, [c['annee'] for c in cartoons()], 'annee', 'annees', decors.image('rayons'))


def series(m, _):
    _groupes(m, [c['serie'] for c in cartoons()], 'serie', 'dossiers', decors.image('maison'))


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
        n = xbmcgui.Dialog().select('Quelle version ?', [f['nom'] for f in fichiers])
        if n < 0:
            return
    item = xbmcgui.ListItem(c['titre'], path=fichiers[n]['chemin'])
    v = infos.visuels(c, infos.en_cache(c))
    item.setArt({'poster': v['affiche'], 'thumb': v['vignette'], 'fanart': v['fond']})
    tag = item.getVideoInfoTag()
    tag.setTitle(c['titre'])
    if c['annee']:
        tag.setYear(c['annee'])
    # Rattachée à son épisode, la lecture met à jour « vu » et la reprise dans la médiathèque.
    tag.setMediaType('episode')
    tag.setDbId(fichiers[n]['episodeid'])
    if c.get('reprise'):
        position = int(c['reprise'][0])
        choix = xbmcgui.Dialog().contextmenu(['Reprendre à %d:%02d' % divmod(position, 60), 'Depuis le début'])
        if choix < 0:
            return
        if choix == 0:
            item.setProperty('StartOffset', str(position))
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
        while True:
            try:
                infos.telecharger(c)
                echecs, faits = 0, faits + 1
            except wiki.Ralenti as e:
                # Wikipédia demande d'attendre : on patiente puis on redemande le même cartoon.
                fin = time.time() + e.attente
                while time.time() < fin and not barre.iscanceled() and not moniteur.abortRequested():
                    barre.update(int(100 * n / len(reste)), '%s\nWikipédia demande une pause : %d s'
                                 % (c['titre'], fin - time.time()))
                    moniteur.waitForAbort(1)
                if barre.iscanceled() or moniteur.abortRequested():
                    break
                continue
            except wiki.Injoignable as e:
                log('%s : %s' % (c['titre'], e), xbmc.LOGWARNING)
                echecs += 1
            break
        if echecs >= 5:
            break
        moniteur.waitForAbort(PAUSE)
    barre.close()
    if echecs >= 5:
        xbmcgui.Dialog().ok(TITRE, 'Les wikis ne répondent plus. Relancez plus tard, la reprise continuera ici.')
    else:
        xbmcgui.Dialog().notification(TITRE, '%d fiches préparées' % faits, os.path.join(MEDIA, 'icone.png'))
    xbmc.executebuiltin('Container.Refresh')


PAGES = {'': accueil, 'liste': liste, 'mots': mots, 'annees': annees, 'series': series, 'recherche': recherche}


def run(argv):
    poignee = int(argv[1]) if len(argv) > 1 else -1
    p = dict(urllib.parse.parse_qsl(argv[2].lstrip('?'))) if len(argv) > 2 else {}
    mode = p.get('mode', '')
    if mode in PAGES:
        return PAGES[mode](Menu(poignee), p)
    if poignee >= 0:
        # Une action ouverte comme une page (par JSON-RPC, par exemple) doit quand même
        # rendre une liste à Kodi, sinon il attend en vain et peut planter.
        xbmcplugin.endOfDirectory(poignee, succeeded=False)
    if mode == 'fiche':
        montrer(trouver(p['id']))
    elif mode in ('vu', 'nonvu'):
        c = trouver(p['id'])
        if c:
            collection.marquer(c, mode == 'vu')
            xbmc.executebuiltin('Container.Refresh')
    elif mode == 'lire':
        c = trouver(p['id'])
        if c:
            jouer(c)
    elif mode == 'hasard':
        tous = cartoons()
        if tous:
            montrer(random.choice(tous))
    elif mode == 'fond':
        telecharger_en_fond()
    elif mode == 'telecharger':
        telecharger()
    elif mode == 'relire':
        # La fin de la mise à jour n'est pas signalée ici : Kodi rafraîchit la page de lui-même.
        xbmc.executebuiltin('UpdateLibrary(video)')
        xbmcgui.Dialog().notification(TITRE, 'Mise à jour de la médiathèque lancée',
                                      os.path.join(MEDIA, 'icone.png'))
