"""Traduction des textes anglais affichés par le plugin : notes des wikis, résumés.

Les traductions sont gardées dans resources/data/traductions.json ({anglais: français}), livré
avec l'extension. Le plugin les montre à la place de l'anglais.

    python3 outils/traductions.py extraire    # textes à traduire -> outils/lots/lot-NNN.json
    (traduire chaque lot-NNN.json en lot-NNN.fr.json : la même liste, dans le même ordre)
    python3 outils/traductions.py fusionner   # lots traduits -> traductions.json
    python3 outils/traductions.py etat        # ce qui reste à faire

À lancer depuis la racine du dépôt, après outils/telecharger.py.
"""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import telecharger  # noqa: E402

LOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lots')
SORTIE = os.path.join(telecharger.PLUGIN, 'resources', 'data', 'traductions.json')
TAILLE = 12000  # caractères par lot


def lire(chemin, defaut):
    try:
        with open(chemin, encoding='utf-8') as f:
            return json.load(f)
    except OSError:
        return defaut


def ecrire(chemin, donnees):
    with open(chemin + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(donnees, f, ensure_ascii=False, indent=0, sort_keys=isinstance(donnees, dict))
        f.write('\n')
    os.replace(chemin + '.tmp', chemin)


def textes_anglais(args):
    """Les textes anglais que le plugin peut afficher, dans l'ordre des cartoons."""
    telecharger.faux_kodi(args.profil)
    from resources.lib import collection, infos
    textes, sans_cache = [], 0
    for c in collection.assembler(telecharger.episodes(args.base)):
        trouve = infos.en_cache(c)
        if trouve is None:
            sans_cache += 1
            continue
        textes += trouve.get('notes', [])
        if trouve.get('resume') and trouve.get('langue') == 'en':
            textes.append(trouve['resume'])
        elif not trouve.get('resume') and c['biblio']['resume']:
            # Résumé de TheTVDB, en anglais, montré faute de page Wikipédia.
            textes.append(c['biblio']['resume'].strip())
    vus = set()
    return [t for t in textes if t and not (t in vus or vus.add(t))], sans_cache


def typographie(texte):
    """Espaces insécables dans les « » et devant ; : ! ? (seulement là où il y a déjà une espace)."""
    texte = re.sub(r'« ', '«\u00a0', texte.strip())
    texte = re.sub(r' »', '\u00a0»', texte)
    return re.sub(r' (?=[;:!?](?:\s|$|»|\)))', '\u00a0', texte)


def extraire(args):
    faites = lire(SORTIE, {})
    textes, sans_cache = textes_anglais(args)
    reste = [t for t in textes if t not in faites]
    os.makedirs(LOTS, exist_ok=True)
    for vieux in glob.glob(os.path.join(LOTS, 'lot-*.json')):
        if not vieux.endswith('.fr.json') or not os.path.exists(vieux.replace('.fr.json', '.json')):
            os.remove(vieux)
    lots, courant, taille = [], [], 0
    for t in reste:
        if courant and taille + len(t) > TAILLE:
            lots.append(courant)
            courant, taille = [], 0
        courant.append(t)
        taille += len(t)
    if courant:
        lots.append(courant)
    for n, lot in enumerate(lots, 1):
        ecrire(os.path.join(LOTS, 'lot-%03d.json' % n), lot)
    print('%d textes déjà traduits, %d à traduire (%d caractères) en %d lots dans %s'
          % (len(textes) - len(reste), len(reste), sum(map(len, reste)), len(lots), LOTS))
    if sans_cache:
        print('Attention : %d cartoons pas encore téléchargés (outils/telecharger.py)' % sans_cache)


def fusionner(_):
    faites = lire(SORTIE, {})
    ajoutees = 0
    for fr in sorted(glob.glob(os.path.join(LOTS, 'lot-*.fr.json'))):
        en = fr.replace('.fr.json', '.json')
        anglais, francais = lire(en, []), lire(fr, [])
        if len(anglais) != len(francais) or not all(isinstance(t, str) and t.strip() for t in francais):
            print('%s : %d textes pour %d attendus, ou texte vide : ignoré'
                  % (os.path.basename(fr), len(francais), len(anglais)))
            continue
        faites.update(zip(anglais, map(typographie, francais)))
        ajoutees += len(anglais)
        os.remove(en)
        os.remove(fr)
    ecrire(SORTIE, faites)
    print('%d traductions ajoutées, %d au total' % (ajoutees, len(faites)))


def etat(args):
    faites = lire(SORTIE, {})
    textes, sans_cache = textes_anglais(args)
    reste = [t for t in textes if t not in faites]
    print('%d textes anglais, %d traduits, %d à traduire (%d caractères), %d cartoons pas téléchargés'
          % (len(textes), len(textes) - len(reste), len(reste), sum(map(len, reste)), sans_cache))


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('action', choices=('extraire', 'fusionner', 'etat'))
    p.add_argument('--base', default=telecharger.base_kodi())
    p.add_argument('--profil', default=telecharger.PROFIL)
    args = p.parse_args()
    {'extraire': extraire, 'fusionner': fusionner, 'etat': etat}[args.action](args)


if __name__ == '__main__':
    main()
