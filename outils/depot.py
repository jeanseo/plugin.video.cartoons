"""Fabrique le dépôt Kodi (dossier depot/) servi par GitHub.

Pour chaque extension : depot/<id>/<id>-<version>.zip (les anciennes versions sont supprimées), plus ses images (icône, fond) que Kodi
affiche avant l'installation. Puis depot/addons.xml, la liste que Kodi consulte, et son .md5.

À lancer depuis la racine du dépôt, après avoir augmenté la version dans addon.xml :
    python3 outils/depot.py
puis commiter et pousser depot/ : Kodi verra la nouvelle version.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTENSIONS = ['plugin.video.cacartoon', 'repository.cacartoon']
DEPOT = os.path.join(RACINE, 'depot')


def fichiers(dossier):
    """Les fichiers suivis par git ou nouveaux, sans ceux que .gitignore écarte (__pycache__…)."""
    sortie = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z', dossier],
                            cwd=RACINE, check=True, capture_output=True).stdout.decode('utf-8')
    return sorted(f for f in sortie.split('\0') if f and os.path.isfile(os.path.join(RACINE, f)))


def contenu(liste):
    """Empreinte du contenu, pour repérer une version modifiée sans changer de numéro."""
    h = hashlib.md5()
    for f in liste:
        h.update(f.encode('utf-8'))
        with open(os.path.join(RACINE, f), 'rb') as fichier:
            h.update(fichier.read())
    return h.hexdigest()


def empreinte_zip(chemin):
    h = hashlib.md5()
    with zipfile.ZipFile(chemin) as z:
        for nom in sorted(n for n in z.namelist() if not n.endswith('/')):
            h.update(nom.encode('utf-8'))
            h.update(z.read(nom))
    return h.hexdigest()


def construire(ident):
    texte = open(os.path.join(RACINE, ident, 'addon.xml'), encoding='utf-8').read()
    addon = ET.fromstring(texte.encode('utf-8'))
    version = addon.get('version')
    liste = fichiers(ident)
    dossier = os.path.join(DEPOT, ident)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, '%s-%s.zip' % (ident, version))
    if os.path.exists(chemin):
        if empreinte_zip(chemin) != contenu(liste):
            sys.exit('%s %s est déjà publié avec un autre contenu : augmentez la version dans %s/addon.xml'
                     % (ident, version, ident))
        print('%s %s : inchangé' % (ident, version))
    else:
        dossiers = sorted({os.path.dirname(f[:i]) + '/' for f in liste for i in
                           [m.end() for m in re.finditer('/', f)]})
        with zipfile.ZipFile(chemin, 'w', zipfile.ZIP_DEFLATED) as z:
            # Les entrées de dossier d'abord, comme dans un zip fait à la main.
            for d in dossiers:
                z.writestr(d, '')
            for f in liste:
                z.write(os.path.join(RACINE, f), f)
        print('%s %s : %d fichiers' % (ident, version, len(liste)))
    # Kodi n'installe que la dernière version : les anciens zips ne font qu'alourdir le dépôt.
    for ancien in os.listdir(dossier):
        if ancien.startswith(ident + '-') and ancien.endswith('.zip') and ancien != os.path.basename(chemin):
            os.remove(os.path.join(dossier, ancien))
            print('%s : ancien zip %s supprimé' % (ident, ancien))
    # Les images annoncées dans <assets>, lues par Kodi à côté du zip.
    for image in addon.iter('assets'):
        for element in image:
            if element.text:
                source = os.path.join(RACINE, ident, element.text)
                cible = os.path.join(dossier, element.text)
                os.makedirs(os.path.dirname(cible), exist_ok=True)
                shutil.copyfile(source, cible)
    # Le texte d'addon.xml tel quel, sans sa déclaration XML.
    return re.sub(r'^\s*<\?xml[^>]*\?>\s*', '', texte).strip()


def main():
    blocs = [construire(ident) for ident in EXTENSIONS]
    liste = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n%s\n</addons>\n' % '\n'.join(blocs)
    with open(os.path.join(DEPOT, 'addons.xml'), 'w', encoding='utf-8') as f:
        f.write(liste)
    with open(os.path.join(DEPOT, 'addons.xml.md5'), 'w', encoding='utf-8') as f:
        f.write(hashlib.md5(liste.encode('utf-8')).hexdigest())
    print('depot/addons.xml à jour')


if __name__ == '__main__':
    main()
