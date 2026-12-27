"""La fiche illustrée d'un cartoon et la visionneuse d'images."""
import threading

import xbmc
import xbmcgui

from . import infos, lettrage, motscles, wiki
from .commun import ADDON, CHEMIN, log

RETOUR = (xbmcgui.ACTION_PREVIOUS_MENU, xbmcgui.ACTION_NAV_BACK, xbmcgui.ACTION_STOP)
LIRE, AFFICHES, FERMER, VOIR = 9001, 9002, 9003, 9004
CARTES, GALERIE = 9100, 9200


class Visionneuse(xbmcgui.WindowXMLDialog):
    def __init__(self, *args, **kwargs):
        super().__init__()
        self.fond = kwargs.get('fond', '')
        self.images, self.depart = kwargs['images'], kwargs.get('depart', 0)

    def onInit(self):
        self.setProperty('fond', self.fond)
        liste = self.getControl(9300)
        liste.reset()
        for n, i in enumerate(self.images, 1):
            item = xbmcgui.ListItem(i['nom'], '%d / %d' % (n, len(self.images)))
            item.setArt({'thumb': i['url']})
            liste.addItem(item)
        liste.selectItem(self.depart)
        self.setFocusId(9300)

    def onAction(self, action):
        if action.getId() in RETOUR:
            self.close()

    def onClick(self, controle):
        self.close()


class Fiche(xbmcgui.WindowXMLDialog):
    def __init__(self, *args, **kwargs):
        super().__init__()
        self.cartoon, self.anecdotes = kwargs['cartoon'], kwargs['anecdotes']
        self.mots = kwargs['mots']
        self.choix = None
        self.galerie = []
        self.fermee = False
        self.prete = False

    def onInit(self):
        # Kodi rappelle onInit au retour de la visionneuse.
        if self.prete:
            return
        self.prete = True
        c = self.cartoon
        lignes = [avant + ', '.join(liste) for avant, liste in (
            ('Avec ', self.mots.noms(c, 'personnages')), ('Thèmes : ', self.mots.noms(c, 'themes'))) if liste]
        realisateurs = self.mots.noms(c, 'realisateurs')
        if realisateurs:
            lignes.insert(0, 'Réalisé par ' + motscles.enumerer(realisateurs))
        self.setProperty('mots', '[CR]'.join(lignes))
        self.addControls(lettrage.composer(c['titre'], 634, 44, 1220, 150))
        self.biblio = infos.bibliotheque(c)
        trouve = infos.en_cache(c)
        self.remplir(trouve)
        self.setFocusId(LIRE)
        if trouve is None and ADDON.getSettingBool('en_ligne'):
            self.setProperty('etat', "Recherche d'affiches et d'anecdotes…")
            threading.Thread(target=self.chercher, daemon=True).start()

    def chercher(self):
        message = ''
        try:
            trouve = infos.telecharger(self.cartoon)
            if not self.fermee:
                self.remplir(trouve)
        except wiki.Injoignable as e:
            log('wikis injoignables : %s' % e, xbmc.LOGWARNING)
            message = 'Wikis injoignables pour l’instant'
        if not self.fermee:
            self.setProperty('etat', message)

    def remplir(self, trouve):
        c = self.cartoon
        langues = sorted({x for f in c['fichiers'] for x in f['langue'].split('/') if x})
        self.setProperty('ligne', '  ·  '.join(x for x in (
            (trouve or {}).get('titre_fr'), str(c['annee'] or ''), c['serie'] or c['dossiers'][0],
            ' + '.join(langues)) if x))
        v = infos.visuels(c, trouve, self.biblio)
        self.galerie = v['galerie']
        self.setProperty('affiche', v['affiche'])
        self.setProperty('fond', v['fond'])
        cartes = infos.cartes(self.anecdotes, trouve, self.biblio)
        vide = not cartes
        if vide:
            cartes = [('', "Pas encore d'anecdote pour ce cartoon.")]
        self.setProperty('nb_anecdotes', '' if vide else str(len(cartes)))
        items = []
        for n, (cat, texte) in enumerate(cartes, 1):
            item = xbmcgui.ListItem('', '' if vide else '%d / %d' % (n, len(cartes)))
            item.setProperty('texte', texte)
            if cat:
                item.setArt({'thumb': 'bandeau-%s.png' % cat})
            items.append(item)
        self.changer(CARTES, items)
        items = []
        for i in self.galerie:
            item = xbmcgui.ListItem(i['nom'])
            item.setArt({'thumb': i['url']})
            items.append(item)
        self.changer(GALERIE, items)

    def changer(self, controle, items):
        liste = self.getControl(controle)
        position = liste.getSelectedPosition()
        liste.reset()
        liste.addItems(items)
        if 0 < position < len(items):
            liste.selectItem(position)

    def montrer(self, depart=0):
        v = Visionneuse('cacartoon-visionneuse.xml', CHEMIN, 'Default', '1080i',
                        images=self.galerie, depart=depart,
                        fond=self.getProperty('fond'))
        v.doModal()
        del v

    def onAction(self, action):
        if action.getId() in RETOUR:
            self.fermer()

    def onClick(self, controle):
        if controle == LIRE:
            self.choix = 'lire'
            self.fermer()
        elif controle == AFFICHES:
            self.montrer()
        elif controle == GALERIE:
            self.montrer(self.getControl(GALERIE).getSelectedPosition())
        elif controle == VOIR:
            self.voir_aussi()
        elif controle == FERMER:
            self.fermer()

    def voir_aussi(self):
        fiche = self.mots.pour(self.cartoon)
        choix = [(s, m) for s in ('personnages', 'realisateurs', 'themes') for m in fiche[s]]
        if not choix:
            xbmcgui.Dialog().ok('Voir aussi', "Ce cartoon n'a pas encore de personnage, de réalisateur ni de thème.")
            return
        n = xbmcgui.Dialog().select('Voir les autres cartoons', [
            ('Réalisés par ' if s == 'realisateurs' else '') + self.mots.nom(s, m) for s, m in choix])
        if n >= 0:
            self.choix = choix[n]
            self.fermer()

    def fermer(self):
        self.fermee = True
        self.close()


def ouvrir(cartoon, anecdotes, mots):
    """Affiche la fiche. Retourne 'lire', un mot-clé choisi (sorte, mot), ou None."""
    f = Fiche('cacartoon-fiche.xml', CHEMIN, 'Default', '1080i',
              cartoon=cartoon, anecdotes=anecdotes, mots=mots)
    f.doModal()
    choix = f.choix
    del f
    return choix
