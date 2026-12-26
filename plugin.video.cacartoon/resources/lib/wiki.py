"""Visuels et textes depuis Wikipédia et Fandom (API MediaWiki, sans clé).

Aucun import Kodi, donc testable avec un faux serveur.
"""
import difflib
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request

from . import noms

AGENT = 'CaCartoon/0.1 (Kodi add-on)'
WIKI_EN = 'https://en.wikipedia.org/w/api.php'
WIKI_FR = 'https://fr.wikipedia.org/w/api.php'
FANDOM = 'https://%s.fandom.com/api.php'
# Mots cherchés dans la série et les dossiers -> wiki spécialisé.
WIKIS = [
    (('looney', 'merrie', 'warner', 'bugs bunny', 'bip bip', 'daffy', 'titi'), 'looneytunes'),
    (('tom et jerry', 'tom and jerry', 'tom & jerry', 'tom.and.jerry'), 'tomandjerry'),
    (('tex avery', 'mgm', 'droopy'), 'metro-goldwyn-mayer-cartoons'),
    (('disney', 'mickey', 'donald', 'silly symphon', 'dingo', 'pluto'), 'disney'),
]
# Les pages des wikis montrent surtout les jaquettes des éditions vidéo : on les écarte.
JAQUETTES = re.compile(r'logo|icon|wordmark|commons-|wiki(pedia|quote|data)|ambox|edit-|question|'
                       r'dvd|vhs|vcd|blu-?ray|laser ?disc|box ?set|cover|collection|volume|\bvol\b|'
                       r'^lt[ _-]|^lt(gc|pc|ce|spb|sc)|^t&?j|golden age|spotlight|showcase|bumper|'
                       r'jubilee|collector|vault|repro\b|8x10|front|^LT |essential|birthday|anniversary|superstars|movie ?stars|film label', re.I)
AFFICHES = re.compile(r'lobby ?card|poster|one ?sheet|\bog card|affiche|-PC\d', re.I)
DESSINS = re.compile(r'background|painting|layout|drawing|draft|model ?sheet|storyboard|concept|cel\b|\bpan(o|orama)?\b', re.I)


class Injoignable(Exception):
    pass


class Ralenti(Injoignable):
    """Le wiki demande d'attendre (HTTP 429) : ce n'est pas une panne."""

    def __init__(self, attente):
        Injoignable.__init__(self, 'trop de requêtes, attendre %d s' % attente)
        self.attente = attente


def appeler(api, **params):
    params.update(format='json', formatversion='2')
    requete = urllib.request.Request(api + '?' + urllib.parse.urlencode(params),
                                     headers={'User-Agent': AGENT})
    try:
        with urllib.request.urlopen(requete, timeout=12) as r:
            return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            try:
                attente = int(e.headers.get('Retry-After', 0))
            except ValueError:
                attente = 0
            raise Ralenti(max(attente, 30))
        raise Injoignable(str(e))
    except (OSError, ValueError) as e:
        raise Injoignable(str(e))


def fandom_pour(cartoon):
    contexte = ' '.join([cartoon.get('serie', '')] + cartoon.get('dossiers', [])).lower()
    for mots, nom in WIKIS:
        if any(m in contexte for m in mots):
            return FANDOM % nom
    return None


def _est_un_cartoon(page, annee):
    texte = page.get('extract', '')
    if page.get('missing') or not re.search(
            r'cartoon|animated|animation|Merrie Melodies|Looney Tunes', texte, re.I):
        return False
    annees = [int(a) for a in re.findall(r'\b(19\d\d|20\d\d)\b', texte)]
    return not annee or not annees or any(abs(a - annee) <= 1 for a in annees)


def page_wikipedia(titre, annee):
    page = _page_wikipedia(titre, annee)
    if page is None:
        autre = resoudre(WIKI_EN, titre)
        if autre and autre != titre:
            page = _page_wikipedia(autre, annee)
    return page


def _page_wikipedia(titre, annee):
    candidats = [titre, titre + ' (film)', titre + ' (cartoon)']
    if annee:
        candidats.append('%s (%d film)' % (titre, annee))
    rep = appeler(WIKI_EN, action='query', titles='|'.join(c.replace('|', ' ') for c in candidats),
                  redirects=1, prop='extracts|langlinks', exintro=1, explaintext=1,
                  exlimit=20, lllang='fr', lllimit=20)
    pages = [p for p in rep.get('query', {}).get('pages', []) if _est_un_cartoon(p, annee)]
    # Le titre le plus précis d'abord : « X (1953 film) » avant « X ».
    pages.sort(key=lambda p: -len(p['title']))
    return pages[0] if pages else None


def resoudre(api, titre):
    """Le vrai nom de la page, malgré une majuscule ou une ponctuation différente."""
    rep = appeler(api, action='query', titles=titre.replace('|', ' '), redirects=1)
    for p in rep.get('query', {}).get('pages', []):
        if not p.get('missing') and not p.get('invalid'):
            return p['title']
    rep = appeler(api, action='query', list='search', srsearch=titre, srlimit=5)
    voulu = noms.cle(titre)
    for r in rep.get('query', {}).get('search', []):
        trouve = noms.cle(re.sub(r'\s*\([^)]*\)$', '', r['title']))
        if difflib.SequenceMatcher(None, voulu, trouve).ratio() >= 0.9:
            return r['title']
    return None


def _resume(page):
    liens = page.get('langlinks') or []
    if liens:
        rep = appeler(WIKI_FR, action='query', titles=liens[0]['title'], redirects=1,
                      prop='extracts', exintro=1, explaintext=1)
        for p in rep.get('query', {}).get('pages', []):
            if p.get('extract'):
                return p['extract'].strip(), 'fr'
    return page.get('extract', '').strip(), 'en'


def images(api, titre):
    rep = appeler(api, action='query', titles=titre, redirects=1, generator='images',
                  gimlimit=50, prop='imageinfo', iiprop='url|size|mime', iiurlwidth=1280)
    trouvees = []
    for p in rep.get('query', {}).get('pages', []):
        info = (p.get('imageinfo') or [{}])[0]
        nom = p.get('title', '').split(':', 1)[-1]
        if info.get('mime') not in ('image/jpeg', 'image/png', 'image/webp'):
            continue
        g = genre(nom, info.get('width', 0), info.get('height', 0), titre,
                  sur=api in (WIKI_EN, WIKI_FR))
        if g:
            trouvees.append({'url': info.get('thumburl') or info['url'], 'nom': nom, 'genre': g})
    return trouvees


def genre(nom, largeur, hauteur, titre, sur=False):
    """affiche, titre, image, dessin, generique, ou None si l'image est à écarter.

    `sur` : la page ne contient que des images du film (cas de Wikipédia).
    """
    n = re.sub(r'\.\w{3,4}$', '', nom).replace('_', ' ')
    if largeur < 240 or hauteur < 180 or JAQUETTES.search(n):
        return None
    if AFFICHES.search(n):
        return 'affiche'
    rapport = largeur / hauteur
    if rapport > 2.4 or rapport < 0.55:
        return None
    parle_du_film = noms.cle(titre) in noms.cle(n)
    if DESSINS.search(n):
        return 'dessin'
    if re.search(r'credits?\d*\b', n, re.I):
        return 'generique'
    if re.search(r'title|\bTC\b|TC$|restored', n, re.I) or noms.cle(n) == noms.cle(titre):
        return 'titre'
    if sur or (1.15 < rapport < 1.9 and (parle_du_film or largeur >= 600)):
        return 'image'
    return None


def nettoyer(texte):
    """Wikitexte -> texte simple."""
    texte = re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->', '', texte, flags=re.S)
    while re.search(r'\{\{[^{}]*\}\}', texte):
        texte = re.sub(r'\{\{[^{}]*\}\}', '', texte)
    texte = re.sub(r'\[\[(?:File|Image|Category):[^\]]*\]\]', '', texte, flags=re.I)
    texte = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', texte)
    texte = re.sub(r'\[https?://\S+\s*([^\]]*)\]', r'\1', texte)
    texte = re.sub(r"'{2,}|<[^>]+>", '', texte)
    return re.sub(r'\s+', ' ', html.unescape(texte)).strip()


def notes(api, titre):
    rep = appeler(api, action='parse', page=titre, prop='wikitext', redirects=1)
    texte = rep.get('parse', {}).get('wikitext', '')
    liste = []
    for section in re.finditer(
            r'^==\s*(?:Notes|Trivia|Notes and trivia)\s*==\s*$(.*?)(?=^==[^=]|\Z)',
            texte, re.S | re.M | re.I):
        for ligne in re.findall(r'^\*+\s*(.+)$', section.group(1), re.M):
            propre = nettoyer(ligne)
            if 25 <= len(propre) <= 420:
                liste.append(propre)
    return liste[:12]


def chercher(cartoon, avec_notes=True):
    """Tout ce que les wikis savent d'un cartoon. Lève Injoignable sans réseau."""
    resultat = {'images': [], 'resume': '', 'langue': '', 'notes': [], 'source': '', 'titre_fr': ''}
    vues = set()
    echecs = ralenti = 0

    def ajouter(liste):
        for i in liste:
            if i['nom'].lower() not in vues:
                vues.add(i['nom'].lower())
                resultat['images'].append(i)

    fandom = fandom_pour(cartoon)
    if fandom:
        try:
            titre = resoudre(fandom, cartoon['titre'])
            if titre:
                ajouter(images(fandom, titre))
                if avec_notes:
                    resultat['notes'] = notes(fandom, titre)
        except Ralenti as e:
            ralenti = max(ralenti, e.attente)
        except Injoignable:
            echecs += 1
    try:
        page = page_wikipedia(cartoon['titre'], cartoon.get('annee'))
        if page:
            resultat['resume'], resultat['langue'] = _resume(page)
            resultat['source'] = page['title']
            liens = page.get('langlinks') or []
            if liens:
                titre_fr = re.sub(r'\s*\([^)]*\)$', '', liens[0]['title'])
                resultat['titre_fr'] = titre_fr if titre_fr != cartoon['titre'] else ''
            ajouter(images(WIKI_EN, page['title']))
    except Ralenti as e:
        ralenti = max(ralenti, e.attente)
    except Injoignable:
        echecs += 1
    if ralenti:
        # Rien n'est gardé : le cartoon sera redemandé après l'attente.
        raise Ralenti(ralenti)
    if echecs:
        # Un wiki muet ne doit pas figer un résultat incomplet dans le cache.
        if not resultat['images'] and not resultat['resume']:
            raise Injoignable('aucun wiki joignable')
        resultat['partiel'] = True
    ordre = {'affiche': 0, 'titre': 1, 'image': 2, 'dessin': 3, 'generique': 4}
    resultat['images'].sort(key=lambda i: ordre[i['genre']])
    del resultat['images'][24:]
    return resultat
