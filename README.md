# Ça Cartoon

Extension vidéo pour Kodi 20 ou plus récent. Elle reprend les vieux cartoons de votre médiathèque Kodi (Looney Tunes, Tom et Jerry, Tex Avery chez MGM, courts métrages Disney) et ouvre pour chacun une fiche illustrée : affiches d'époque, images, et anecdotes en français (célébrités caricaturées, clins d'œil à des films, premières apparitions, Oscars).

![Écran titre](images/titre.jpg)

![Une fiche](images/fiche.jpg)

## Chercher un cartoon

- **Par personnage** : Titi, Sam le Pirate, Coyote, Charlie le Coq, Tom, Droopy, Mickey, Donald, Dingo…
- **Par thème** : musique, Noël, cinéma, western, sport, espace, contes, cirque…
- **Par réalisateur** : Friz Freleng, Chuck Jones, Robert McKimson, Hanna et Barbera, Tex Avery, Jack Hannah… Les plus prolifiques d'abord.
- **Rechercher** : un titre, un personnage, un thème ou une célébrité. Les mots se combinent : « titi noël » trouve *Gift Wrapped*.
- **Voir aussi**, sur une fiche, ouvre les autres cartoons du même personnage, du même réalisateur ou du même thème.

## Installer

Par le dépôt Kodi, qui installe aussi les mises à jour :

1. Téléchargez `repository.cacartoon-1.0.0.zip` ([lien direct](https://github.com/jeanseo/plugin.video.cartoons/raw/main/depot/repository.cacartoon/repository.cacartoon-1.0.0.zip)).
2. Dans Kodi : Extensions > icône de boîte ouverte > Installer depuis un fichier zip. Kodi demande d'autoriser les sources inconnues.
3. Toujours dans la boîte ouverte : Installer depuis un dépôt > Dépôt Ça Cartoon > Extensions vidéo > Ça Cartoon.
4. Ajoutez vos cartoons à la médiathèque comme séries TV, avec le scraper **The TVDB** (Extensions > Télécharger > Informations séries TV). Pour une série rangée dans un seul dossier, cochez « Le dossier sélectionné contient une seule série TV ».

On peut aussi installer directement le zip de l'extension, sans mises à jour : `depot/plugin.video.cacartoon/`.

L'extension reconnaît les séries par leur identifiant TheTVDB :

- Looney Tunes (72514) et Tom and Jerry (72860) ;
- Tex Avery : MGM Cartoons (241901, dont seuls les films de Tex Avery sont gardés), Droopy (81323) et George and Junior (413855) ;
- Disney : Disney Animated Shorts (78988) et Silly Symphony (378003).

Un film présent dans deux de ces séries (un Droopy dans MGM Cartoons, une Silly Symphony dans Disney Animated Shorts) n'apparaît qu'une fois, avec ses deux fichiers. La liste se trouve dans `plugin.video.cacartoon/resources/data/series.json`.

L'extension ne contient et ne télécharge aucune vidéo : elle lit celles que vous possédez déjà. Elle a été testée avec Kodi 20.5 et 21.3.

## Contenu du dépôt

- `plugin.video.cacartoon/` : l'extension.
- `repository.cacartoon/` : l'extension du dépôt Kodi.
- `depot/` : le dépôt Kodi servi par GitHub (zips, `addons.xml`). `outils/depot.py` le refait après chaque changement de version.
- `outils/` : les scripts qui fabriquent les données (`build_data.py`, `annees.py`, `realisateurs.py`, `disney.py`, `telecharger.py` puis `traductions.py` pour traduire en français les notes et résumés anglais), l'écran de la fiche (`skin.py`) et les décors (`retro/`). Les scripts de `retro/` se lancent depuis leur dossier : `decors.py`, puis `habillage.py lettres`. Il faut Pillow, NumPy, fontTools et Google Chrome.

![Les décors](images/decors.jpg)

## Sources et licences

- Code, décors et textes : licence MIT (voir `LICENSE`).
- Polices Chango et Lobster : licence SIL OFL 1.1 (voir `outils/retro/OFL-*.txt`).
- Les réalisateurs viennent des filmographies Looney Tunes, Tom et Jerry, Tex Avery et Disney de Wikipédia. Les personnages des Disney viennent des mêmes filmographies.
- Les personnages et les thèmes viennent des distributions, catégories et résumés des wikis Fandom, triés puis relus.
- Les anecdotes sont rédigées d'après Wikipédia et les wikis Fandom. Chacune indique sa page source dans `anecdotes.json`.
- Les affiches et images des cartoons ne sont pas dans ce dépôt. L'extension les cherche en ligne, et elles restent la propriété de leurs ayants droit.

Projet non officiel, sans lien avec Warner Bros., MGM, Disney ni Kodi.
