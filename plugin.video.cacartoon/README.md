# Ça Cartoon

Plugin vidéo Kodi (20 ou plus récent) : reprend les cartoons de la médiathèque et ouvre pour chacun une fiche avec affiches, images et anecdotes.

- `resources/data/anecdotes.json` : anecdotes en français, chacune avec sa source. Catégories : `apparition`, `celebrite`, `film`, `prix`, `musique`, `coulisses`. Un titre est reconnu sans tenir compte des accents, de la ponctuation ni de l'article ; `alias` ajoute d'autres titres.
- `resources/data/mots_cles.json` : personnages et thèmes (ceux des Disney ajoutés par `outils/disney.py`). Chaque ligne donne le titre, l'année, les personnages et les thèmes. `aussi` liste les autres mots que la recherche comprend.
- `resources/data/realisateurs.json` : réalisateurs de chaque cartoon (titre, année, noms), tirés des filmographies de Wikipédia par `outils/realisateurs.py` (Looney Tunes, Tom et Jerry, Tex Avery chez MGM, Disney).
- `resources/data/traductions.json` : traductions françaises (`{anglais: français}`) des notes des wikis et des résumés anglais, faites par `outils/traductions.py`.
- `resources/data/series.json` : séries de la médiathèque reconnues comme cartoons, par leur identifiant TheTVDB. Plusieurs séries peuvent porter le même `nom` (Disney, Tex Avery) : leurs doublons sont fusionnés. `seulement` ne garde que les titres d'une liste de `annees.json` (les Tex Avery de « MGM Cartoons »).
- `resources/data/annees.json` : années des Tom et Jerry et des Tex Avery, quand la médiathèque n'a pas de date de diffusion.
- `resources/lib/collection.py` : lecture de la médiathèque (JSON-RPC).
- `resources/lib/noms.py` : clé de comparaison des titres, et langue lue dans le nom du fichier.
- `resources/lib/wiki.py` : visuels et textes de Wikipédia et des wikis Fandom, mis en cache dans le profil Kodi.
- `resources/skins/Default/1080i/` : la fiche et la visionneuse.

## Habillage

Décors, papiers, boutons et lettres sont des dessins originaux (`resources/media`, `resources/skins/Default/media`).
Le décor d'un cartoon dépend de son titre (`resources/lib/decors.py`) et reste toujours le même.
Lettrages tirés des polices Chango et Lobster (licence SIL OFL), livrés sous forme d'images.
