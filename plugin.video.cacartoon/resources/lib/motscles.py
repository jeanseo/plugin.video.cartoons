"""Personnages, thèmes et réalisateurs de chaque cartoon, et recherche par mots."""
import difflib
import os
import re

from . import noms
from .commun import DONNEES, lire_json

SORTES = ('personnages', 'themes', 'realisateurs')


def _mots(*textes):
    """Les mots d'un texte, sans accents ni majuscules."""
    return {noms.cle(m) for t in textes for m in re.split(r"[^\w½]+", t.replace('_', ' ')) if m}


class _Index:
    """Des fiches retrouvées par titre et par année."""

    def __init__(self):
        self.par_cle, self.par_annee = {}, {}

    def ajouter(self, titre, annee, fiche):
        cle = noms.cle(titre)
        self.par_cle.setdefault(cle, []).append((annee, fiche))
        self.par_annee.setdefault(annee, []).append((cle, fiche))

    def trouver(self, cartoon):
        cle, an = noms.cle(cartoon['titre']), cartoon.get('annee')
        for annee, fiche in self.par_cle.get(cle, []):
            # Un an d'écart toléré : les sources ne datent pas toutes pareil.
            if not an or abs(an - annee) <= 1:
                return fiche
        # Titre abîmé ou à rallonge : le plus proche la même année.
        if an and len(cle) >= 8:
            for autre, fiche in self.par_annee.get(an, []):
                if len(autre) >= 8 and (cle.startswith(autre) or cle.endswith(autre)):
                    return fiche
            proches = [(difflib.SequenceMatcher(None, cle, autre).ratio(), n)
                       for n, (autre, _) in enumerate(self.par_annee.get(an, []))]
            if proches and max(proches)[0] >= 0.85:
                return self.par_annee[an][max(proches)[1]][1]
        return None


class MotsCles:
    def __init__(self):
        base = lire_json(os.path.join(DONNEES, 'mots_cles.json'))
        self.libelles = {s: base[s] for s in SORTES if s in base}
        self.index, self._connus = _Index(), {}
        for titre, annee, personnages, themes in base['cartoons']:
            self.index.ajouter(titre, annee, {'personnages': personnages, 'themes': themes})
        # Les réalisateurs viennent des filmographies de Wikipédia (outils/realisateurs.py).
        self.realisateurs = _Index()
        self.libelles['realisateurs'] = {}
        for titre, annee, qui in lire_json(os.path.join(DONNEES, 'realisateurs.json')) or []:
            self.realisateurs.ajouter(titre, annee, qui)
            for nom in qui:
                self.libelles['realisateurs'][nom] = {'nom': nom, 'aussi': ''}

    def pour(self, cartoon):
        if cartoon['id'] not in self._connus:
            self._connus[cartoon['id']] = self._chercher(cartoon)
        return self._connus[cartoon['id']]

    def _chercher(self, cartoon):
        fiche = self.index.trouver(cartoon)
        if fiche is None and cartoon.get('serie') == 'Tom and Jerry':
            fiche = {'personnages': ['tom', 'jerry'], 'themes': []}
        fiche = dict(fiche or {'personnages': [], 'themes': []})
        fiche['realisateurs'] = self.realisateurs.trouver(cartoon) or []
        return fiche

    def a(self, cartoon, sorte, mot):
        return mot in self.pour(cartoon)[sorte]

    def nom(self, sorte, mot):
        return self.libelles[sorte].get(mot, {}).get('nom', mot)

    def noms(self, cartoon, sorte):
        return [self.nom(sorte, m) for m in self.pour(cartoon)[sorte]]

    def compter(self, cartoons, sorte):
        """[(mot, cartoons)] pour les mots présents dans la collection."""
        trouves = {}
        for c in cartoons:
            for m in self.pour(c)[sorte]:
                trouves.setdefault(m, []).append(c)
        return trouves

    def rechercher(self, cartoons, texte, anecdotes):
        """Chaque mot tapé doit se trouver dans le titre, les mots-clés ou les anecdotes.

        « titi noël » donne donc les cartoons de Noël avec Titi. Les cartoons trouvés
        par leur titre ou leurs mots-clés passent avant ceux trouvés par une anecdote.
        """
        demandes = [m for m in _mots(texte) if len(m) > 2] or list(_mots(texte))
        phrase = noms.cle(texte)
        if not demandes or not phrase:
            return []
        surs, autres = [], []
        for c in cartoons:
            fiche = self.pour(c)
            mots = _mots(c['titre'], *(t for s in SORTES for m in fiche[s]
                                       for t in self.libelles[s][m].values()))
            if phrase in noms.cle(c['titre']) or _tous(demandes, mots):
                surs.append(c)
            elif _tous(demandes, mots | _mots(*anecdotes(c))):
                autres.append(c)
        return surs + autres


def enumerer(noms_):
    """['A', 'B', 'C'] -> « A, B et C »."""
    return ' et '.join(filter(None, [', '.join(noms_[:-1]), noms_[-1]])) if noms_ else ''


def _tous(demandes, mots):
    return all(any(m.startswith(d) for m in mots) for d in demandes)
