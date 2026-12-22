# Ça Cartoon

Plugin vidéo Kodi (20 ou plus récent) : parcourt un dossier de cartoons et ouvre pour chacun une fiche avec affiches, images et anecdotes.

- `resources/data/anecdotes.json` : anecdotes en français, chacune avec sa source. Catégories : `apparition`, `celebrite`, `film`, `prix`, `musique`, `coulisses`. Un titre est reconnu sans tenir compte des accents, de la ponctuation ni de l'article ; `alias` ajoute d'autres titres.
- `resources/data/mots_cles.json` : personnages et thèmes. Chaque ligne donne le titre, l'année, les personnages et les thèmes. `aussi` liste les autres mots que la recherche comprend.
- `resources/data/annees.json` : années des Tom et Jerry et des Tex Avery, absentes de certains noms de fichiers.
- `resources/lib/noms.py` : lecture des noms de fichiers.
- `resources/lib/wiki.py` : visuels et textes de Wikipédia et des wikis Fandom, mis en cache dans le profil Kodi.
- `resources/skins/Default/1080i/` : la fiche et la visionneuse.

Un visuel posé à côté de la vidéo (`nom-poster.jpg`, `nom-fanart.jpg`, `nom-thumb.jpg`) passe avant ceux d'Internet.

## Habillage

Décors, papiers, boutons et lettres sont des dessins originaux (`resources/media`, `resources/skins/Default/media`).
Le décor d'un cartoon dépend de son titre (`resources/lib/decors.py`) et reste toujours le même.
Lettrages tirés des polices Chango et Lobster (licence SIL OFL), livrés sous forme d'images.
