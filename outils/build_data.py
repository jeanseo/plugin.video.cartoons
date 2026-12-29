import json
W='https://en.wikipedia.org/wiki/'
F3=W+'Looney_Tunes_and_Merrie_Melodies_filmography_(1929–1939)'
F4=W+'Looney_Tunes_and_Merrie_Melodies_filmography_(1940–1949)'
F5=W+'Looney_Tunes_and_Merrie_Melodies_filmography_(1950–1959)'
L='https://looneytunes.fandom.com/wiki/Looney_Tunes_and_Merrie_Melodies_filmography_'
L3,L4,L6=L+'(1930-39)',L+'(1940-49)',L+'(1960-present)'
D=[]
def c(titre,an,src,*an_):
    D.append({"titre":titre,"annee":an,"anecdotes":[{"cat":a[0],"texte":a[1],"source":a[2] if len(a)>2 else src} for a in an_]})
A,C,K,P,X,M='apparition','celebrite','film','prix','coulisses','musique'
c("What's Opera, Doc?",1957,W+"What's_Opera,_Doc%3F",
 (P,"En 1992, c'est le premier court métrage d'animation inscrit au National Film Registry américain. En 1994, un millier de professionnels l'ont classé n° 1 des 50 plus grands cartoons."),
 (K,"Le film condense Wagner : la Tétralogie, Tannhäuser et Le Vaisseau fantôme. Il parodie aussi Fantasia de Disney."),
 (X,"Prévue sur cinq semaines, la production en a pris sept. L'équipe aurait trafiqué ses feuilles de présence pour cacher le dépassement."),
 (X,"Les couleurs de Maurice Noble étaient si inhabituelles que l'atelier d'encrage et de peinture aurait cru à des erreurs."),
 (X,"L'idée de Bugs en walkyrie sur un cheval obèse vient du scénariste Michael Maltese, qui l'avait déjà utilisée dans Herr Meets Hare (1945)."),
 (X,"C'est l'un des trois courts Warner où Elmer bat Bugs, avec Hare Brush et Rabbit Rampage."))
c("Duck Amuck",1953,W+"Duck_Amuck",
 (P,"Classé n° 2 des 50 plus grands cartoons en 1994, juste derrière What's Opera, Doc?, et inscrit au National Film Registry en 1999."),
 (X,"Le dessinateur invisible qui torture Daffy se révèle à la fin : c'est Bugs, avec son « Ain't I a stinker? »."),
 (K,"L'idée a été reprise dans Rabbit Rampage (1955), où c'est Elmer qui tient le crayon, et a donné un jeu sur Nintendo DS en 2007."))
c("One Froggy Evening",1955,W+"One_Froggy_Evening",
 (A,"Première apparition de la grenouille chantante. Elle n'avait pas de nom à l'époque : Chuck Jones l'a baptisée plus tard Michigan J. Frog, d'après la chanson « The Michigan Rag » écrite pour le film."),
 (C,"Steven Spielberg l'a qualifié de « Citizen Kane du court métrage d'animation »."),
 (K,"Le point de départ s'inspire librement de Once Upon a Time (1944), film avec Cary Grant où une chenille danse dans une boîte."),
 (K,"Mel Brooks lui rend hommage dans La Folle Histoire de l'espace (Spaceballs), où une créature façon Alien chante « Hello! Ma Baby »."),
 (X,"Il n'y a aucun dialogue : la seule voix du film est celle de la grenouille qui chante."),
 (P,"N° 5 des 50 plus grands cartoons en 1994, inscrit au National Film Registry en 2003."))
c("A Wild Hare",1940,W+"A_Wild_Hare",
 (A,"Warner considère ce film comme les vrais débuts de Bugs Bunny. Tex Avery y ajoute la réplique « What's up, Doc? »."),
 (C,"Dans le jeu « devine qui c'est », Elmer citait Carole Lombard. Après la mort de l'actrice en 1942, la réédition de 1944 l'a remplacée par Barbara Stanwyck."),
 (K,"Bob Clampett affirmait que Bugs devait beaucoup à Clark Gable dans New York-Miami (1934). Tex Avery l'a démenti."),
 (P,"Nommé à l'Oscar du meilleur court métrage d'animation, battu par The Milky Way (MGM)."))
c("Elmer's Candid Camera",1940,F4,(A,"Première apparition d'Elmer Fudd sous son nouveau dessin, et première fois qu'Arthur Q. Bryan lui prête sa voix. Le lapin est encore un prototype de Bugs Bunny."))
c("I Haven't Got a Hat",1935,L3,(A,"Première apparition de Porky Pig, et aussi du chat Beans."))
c("Porky's Romance",1937,L3,(A,"Première apparition de Petunia Pig."))
c("Porky's Duck Hunt",1937,L3,(A,"Première apparition de Daffy Duck, encore sans nom."),(X,"C'est aussi le premier film où Mel Blanc double Porky."))
c("Daffy Duck & Egghead",1938,L3,(A,"Daffy porte son nom pour la première fois."))
c("Porky's Poppa",1938,L3,(X,"Première mention de la société ACME dans un cartoon Warner."))
c("Sinkin' in the Bathtub",1930,L3,(X,"Premier cartoon Warner sorti officiellement en salles."),(A,"Première apparition de Honey, la compagne de Bosko."))
c("Lady, Play Your Mandolin!",1931,F3,(X,"Tout premier Merrie Melodies."),(A,"Première apparition de Foxy."))
c("It's Got Me Again!",1932,L3,(P,"Premier cartoon Warner nommé à l'Oscar."))
c("Honeymoon Hotel",1934,F3,(X,"Premier cartoon Warner en couleurs."))
c("Porky's Poultry Plant",1936,L3,(X,"Premier cartoon réalisé par Frank Tashlin, et première partition de Carl Stalling pour Warner."))
c("The Night Watchman",1938,L3,(X,"Premier cartoon réalisé par Chuck Jones."))
c("Naughty but Mice",1939,L3,(A,"Première apparition de la souris Sniffles."))
c("Porky's Badtime Story",1937,L3,(X,"Premier cartoon réalisé par Bob Clampett."))
c("I Love to Singa",1936,W+"I_Love_to_Singa",
 (C,"Le petit hibou se fait appeler « Owl Jolson », clin d'œil au chanteur Al Jolson. L'animateur du concours radio, « Jack Bunny », caricature Jack Benny."),
 (K,"Le film rend hommage au Chanteur de jazz (1927). La chanson vient de The Singing Kid (1936), où Al Jolson la chantait avec Cab Calloway."),
 (K,"Cartman danse sur la chanson du hibou dans le pilote de South Park (1997)."))
c("Porky in Wackyland",1938,W+"Porky_in_Wackyland",
 (C,"Un canard caricature Al Jolson, et une créature porte les trois têtes des Trois Stooges."),
 (P,"N° 8 des 50 plus grands cartoons en 1994, inscrit au National Film Registry en 2000."),
 (X,"Le film a été refait en couleurs en 1949 sous le titre Dough for the Do-Do, avec des décors à la Dalí."))
c("Dough for the Do-Do",1949,W+"Porky_in_Wackyland",(X,"Remake en couleurs de Porky in Wackyland (1938), avec des décors dans le style de Salvador Dalí."))
c("You Ought to Be in Pictures",1940,W+"You_Ought_to_Be_in_Pictures",
 (C,"Le producteur Leon Schlesinger joue son propre rôle. Le gardien du studio est le scénariste Michael Maltese, doublé par Mel Blanc. Chuck Jones et Bob Clampett passent aussi à l'image."),
 (C,"Pour franchir la grille du studio, Porky se déguise en Oliver Hardy."),
 (K,"Ce mélange de dessins et de prises de vues réelles aurait inspiré Qui veut la peau de Roger Rabbit (1988)."),
 (X,"La course de Porky dans les décors réutilise des images d'un western, California Mail (1936)."))
c("Hollywood Steps Out",1941,W+"Hollywood_Steps_Out",
 (C,"Qui est qui ? On croise Cary Grant, Greta Garbo en vendeuse de cigarettes, Edward G. Robinson, James Cagney, Humphrey Bogart, Bing Crosby, James Stewart, les Trois Stooges, Peter Lorre, Buster Keaton..."),
 (C,"Clark Gable suit une mystérieuse jeune femme toute la soirée. Sous la robe se cache Groucho Marx."),
 (K,"Mickey Rooney, Judy Garland et Lewis Stone renvoient à la série de films Andy Hardy. La tenue de Tarzan de Johnny Weissmuller est au vestiaire."),
 (X,"À la table du producteur Leon Schlesinger se trouve Henry Binder, son bras droit au studio."))
c("Slick Hare",1947,W+"Slick_Hare",
 (C,"C'est Humphrey Bogart qui commande un lapin frit à Elmer, et Lauren Bacall l'accompagne. On voit aussi Gregory Peck, Frank Sinatra, Ray Milland, Carmen Miranda et Sydney Greenstreet."),
 (C,"Pour échapper à Elmer, Bugs se déguise en Groucho Marx."),
 (X,"Le club « Mocrumbo » parodie le Mocambo de Los Angeles. Le décorateur Paul Julian est allé voir ses cuisines, et en est ressorti dégoûté."))
c("Book Revue",1946,W+"Book_Revue",
 (C,"Les couvertures de livres prennent vie avec Harry James à la trompette, Frank Sinatra tout maigre, Tommy Dorsey, Gene Krupa et Benny Goodman."),
 (C,"L'accent russe de Daffy imite les personnages de Danny Kaye."),
 (X,"Le titre joue sur « revue » (spectacle) et « review » (critique). La réédition de 1951 a gâché le jeu de mots en l'écrivant Book Review."),
 (P,"N° 45 des 50 plus grands cartoons en 1994."))
c("8 Ball Bunny",1950,W+"8_Ball_Bunny",
 (C,"Le mendiant qui réclame une pièce en Martinique est Humphrey Bogart."),
 (K,"Il sort tout droit du Trésor de la Sierra Madre."),
 (A,"Deuxième aventure du petit pingouin en haut-de-forme, apparu dans Frigid Hare (1949)."))
c("Frigid Hare",1949,W+"8_Ball_Bunny",(A,"Première apparition du petit pingouin Playboy Penguin, qui reviendra dans 8 Ball Bunny."))
c("The Great Piggy Bank Robbery",1946,W+"The_Great_Piggy_Bank_Robbery",
 (K,"Assommé, Daffy se rêve en « Duck Twacy », d'après le détective de BD Dick Tracy et sa galerie de méchants difformes."),
 (C,"John Kricfalusi, créateur de Ren et Stimpy, en a fait son cartoon préféré : « Il a complètement changé ma vie. »"),
 (X,"Bob Clampett l'a réalisé peu avant de quitter Warner : c'est son avant-dernier cartoon pour le studio."),
 (P,"N° 16 des 50 plus grands cartoons en 1994."))
c("Rabbit of Seville",1950,W+"Rabbit_of_Seville",
 (M,"Tout le film est réglé sur l'ouverture du Barbier de Séville de Rossini. Carl Stalling l'a dirigée plus vite pour tenir dans la durée."),
 (X,"Lisez l'affiche de l'opéra : Eduardo Selzeri, Michele Maltese et Carlo Jonzi sont le producteur Selzer, le scénariste Maltese et le réalisateur Jones."),
 (X,"Pendant le massage du crâne, Bugs a brièvement cinq doigts au lieu de quatre, pour pouvoir suivre le piano."),
 (P,"N° 12 des 50 plus grands cartoons en 1994."))
c("Bully for Bugs",1953,W+"Bully_for_Bugs",
 (X,"Selon Chuck Jones, le producteur Eddie Selzer avait décrété que les corridas n'avaient rien de drôle et les interdisait. Jones en a donc fait une."),
 (X,"Les bruits de la foule et du taureau ont été enregistrés pendant une vraie corrida à Barcelone."))
c("The Scarlet Pumpernickel",1950,W+"The_Scarlet_Pumpernickel",
 (C,"Le « J.L. » à qui Daffy présente son scénario est Jack L. Warner, patron du studio."),
 (K,"Le titre parodie Le Mouron rouge (The Scarlet Pimpernel)."),
 (A,"Melissa reçoit ici son nom pour la première fois."),
 (X,"Mel Blanc double Elmer en imitant Arthur Q. Bryan, sa voix habituelle. Il l'a fait à contrecœur."))
c("Falling Hare",1943,W+"Falling_Hare",
 (X,"Il devait s'appeler Bugs Bunny and the Gremlin. Disney préparait un film sur les gremlins, d'après Roald Dahl, et avait demandé aux autres studios d'éviter le sujet."),
 (K,"Le livre que lit Bugs se moque de Victory Through Air Power, long métrage de Disney."),
 (X,"L'avion s'arrête net à la fin, faute d'essence : un gag sur le rationnement pendant la guerre."))
c("Rhapsody Rabbit",1946,W+"Rhapsody_Rabbit",
 (M,"Bugs joue la Rhapsodie hongroise n° 2 de Liszt. Le vrai pianiste, non crédité, est Jakob Gimpel."),
 (X,"La même année, Tom et Jerry jouaient le même morceau dans The Cat Concerto. Les deux studios se sont accusés de plagiat, et c'est MGM qui a gagné l'Oscar."),
 (X,"Premier cartoon diffusé par Cartoon Network à son lancement, le 1er octobre 1992."))
c("Duck Dodgers in the 24½th Century",1953,W+"Duck_Dodgers_in_the_24½th_Century",
 (K,"Parodie de Buck Rogers, héros de science-fiction des pulps et des comics."),
 (C,"George Lucas voulait le faire projeter avant La Guerre des étoiles. Il y est parvenu dans une salle de San Francisco."),
 (K,"On l'aperçoit dans une scène de Rencontres du troisième type (1977) de Steven Spielberg."),
 (P,"N° 4 des 50 plus grands cartoons en 1994."))
c("The Honey-Mousers",1956,F5,(K,"Parodie de la série télé The Honeymooners, avec des souris."))
c("Cheese It, the Cat!",1957,F5,(K,"Nouvelle parodie de la série The Honeymooners, après The Honey-Mousers."))
c("Half-Fare Hare",1956,F5,(C,"Les deux vagabonds du train sont calqués sur Ralph et Ed, de la série The Honeymooners."))
c("Racketeer Rabbit",1946,W+"Racketeer_Rabbit",
 (C,"Les deux gangsters sont Edward G. Robinson (Rocky) et Peter Lorre (Hugo)."),
 (K,"Bugs fait sauter une pièce dans sa main comme George Raft dans Scarface (1932)."))
c("Bugs and Thugs",1954,W+"Bugs_and_Thugs",
 (X,"Quasi-remake de Racketeer Rabbit (1946), du même réalisateur Friz Freleng."),
 (M,"Premier cartoon Warner avec Milt Franklyn comme directeur musical."),
 (K,"Les deux films figurent en bonus dans l'édition Blu-ray des Affranchis (Goodfellas)."))
c("Long-Haired Hare",1949,W+"Long-Haired_Hare",
 (C,"Quand Bugs dirige le chanteur en cassant sa baguette, il parodie le chef d'orchestre Leopold Stokowski, perruque comprise."),
 (M,"Giovanni Jones chante avec la voix du baryton Nicolai Shutorev, non crédité. Ce serait son seul rôle au cinéma."),
 (X,"« Longhair » désignait en argot les amateurs de musique classique, d'où le jeu de mots avec « hare », le lièvre."))
c("Three Little Bops",1957,W+"Three_Little_Bops",
 (M,"Les trois petits cochons version jazz, sur une musique du trompettiste Shorty Rogers."),
 (C,"Stan Freberg fait toutes les voix et il est crédité, chose rare à l'époque. Mel Blanc n'y participe pas du tout."),
 (C,"Le cochon pianiste imite Liberace : « I wish my brother George was here. »"),
 (X,"L'un des rares Looney Tunes qui ne se termine pas par « That's all, Folks »."))
D[-1]["alias"]=["The Three Little Bops"]
c("Rabbit Hood",1949,W+"Rabbit_Hood",
 (C,"Errol Flynn apparaît en personne à la fin, dans un extrait des Aventures de Robin des Bois (1938). En échange, il aurait demandé une copie du film."),
 (X,"Le « Duke of Brittingham » est une blague d'initiés : Brittingham's était un bar en face du studio d'animation."))
c("Hair-Raising Hare",1946,W+"Hair-Raising_Hare",
 (A,"Première apparition du monstre orange et poilu, connu plus tard sous le nom de Gossamer."),
 (C,"Le savant fou est une caricature de Peter Lorre."),
 (K,"Le gag « Y a-t-il un médecin dans la salle ? » se trouvait déjà dans Plumes de cheval, avec les Marx Brothers."))
c("Feed the Kitty",1952,W+"Feed_the_Kitty",
 (A,"Première apparition du bouledogue Marc Antony et du chaton Pussyfoot."),
 (K,"Dans Monstres & Cie (2001), Sulli croit Bouh écrasée et réagit exactement comme Marc Antony."),
 (P,"N° 36 des 50 plus grands cartoons en 1994."))
c("A Corny Concerto",1943,W+"A_Corny_Concerto",
 (K,"Parodie de Fantasia et des Silly Symphonies de Disney."),
 (C,"Elmer joue le présentateur à la manière du musicologue Deems Taylor dans Fantasia."),
 (M,"Le film est construit sur deux valses de Strauss : Légendes de la forêt viennoise et Le Beau Danube bleu."),
 (P,"N° 47 des 50 plus grands cartoons en 1994."))
c("The Dover Boys",1942,W+"The_Dover_Boys",
 (X,"Ses mouvements stylisés ont tellement déplu à la direction qu'elle a voulu renvoyer Chuck Jones. La pénurie de main-d'œuvre due à la guerre l'aurait sauvé."),
 (C,"Le méchant Dan Backslide est la caricature de Ken Harris, animateur de l'équipe."),
 (P,"N° 49 des 50 plus grands cartoons en 1994."))
D[-1]["alias"]=["The Dover Boys at Pimento University","The Dover Boys at Pimento University; or, The Rivals of Roquefort Hall"]
c("Swooner Crooner",1944,W+"Swooner_Crooner",
 (C,"Les coqs chanteurs sont Frank Sinatra et Bing Crosby. À l'audition défilent aussi Al Jolson, Jimmy Durante et Cab Calloway."),
 (K,"Le coq Sinatra chante « As Time Goes By », la chanson de Casablanca."),
 (P,"Nommé à l'Oscar, battu par Tom et Jerry (Mouse Trouble)."))
c("Rabbit Fire",1951,W+"Rabbit_Fire",
 (A,"Premier cartoon qui réunit Bugs et Daffy en vedettes, avec Elmer entre les deux."),
 (X,"Premier volet de la « trilogie de la chasse », suivi de Rabbit Seasoning (1952) et Duck! Rabbit, Duck! (1953)."),
 (X,"Mel Blanc s'y livre à un tour de force : Bugs qui imite Daffy, et Daffy qui imite Bugs."))
c("Rabbit Seasoning",1952,W+"Rabbit_Fire",(X,"Deuxième volet de la « trilogie de la chasse », entre Rabbit Fire et Duck! Rabbit, Duck!."),(P,"N° 30 des 50 plus grands cartoons."))
c("Duck! Rabbit, Duck!",1953,W+"Rabbit_Fire",(X,"Dernier volet de la « trilogie de la chasse », après Rabbit Fire et Rabbit Seasoning."))
c("Fast and Furry-ous",1949,W+"Fast_and_Furry-ous",
 (A,"Première aventure de Bip Bip et Coyote."),
 (X,"La marque ACME ne fournit pas encore tous les gadgets du Coyote."),
 (X,"Le « beep beep » est la voix de Paul Julian, décorateur du studio, non crédité."))
c("Operation: Rabbit",1952,F5,(A,"Le Coyote parle pour la première fois."))
c("Devil May Hare",1954,W+"Devil_May_Hare",
 (A,"Première apparition du Diable de Tasmanie, Taz."),
 (X,"Le titre joue sur « devil-may-care », qui veut dire insouciant."))
c("A Tale of Two Kitties",1942,W+"A_Tale_of_Two_Kitties",
 (A,"Première apparition de Titi, rose, sans plumes, et surnommé Orson en interne. Il dit déjà « I tawt I taw a puddy tat! »."),
 (C,"Les chats Babbit et Catstello imitent le duo Abbott et Costello."),
 (C,"D'après Bob Clampett, le caractère de Titi vient du « Mean Widdle Kid » de l'humoriste Red Skelton, et son physique de ses propres photos de bébé."))
c("Tweetie Pie",1947,W+"Tweetie_Pie",
 (A,"Première rencontre de Titi et Grosminet."),
 (P,"Premier Oscar du studio d'animation Warner. Il met fin à quatre ans de règne de Tom et Jerry."),
 (X,"Le producteur Selzer ne voulait pas de Titi dans le film. Freleng l'aurait mis au défi de le faire lui-même."))
c("Life with Feathers",1945,F4,(A,"Première apparition de Sylvestre, alias Grosminet."),(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("For Scent-imental Reasons",1949,W+"For_Scent-imental_Reasons",
 (P,"Oscar du meilleur court métrage d'animation, le premier pour un film de Chuck Jones."),
 (M,"Le titre joue sur la chanson « (I Love You) For Sentimental Reasons »."))
c("Odor-able Kitty",1945,F4,(A,"Première apparition de Pépé le putois."))
c("Hare Trigger",1945,F4,(A,"Première apparition de Sam le pirate (Yosemite Sam)."))
c("Haredevil Hare",1948,W+"Haredevil_Hare",
 (A,"Première apparition de Marvin le Martien et de son chien K-9. Aucun des deux n'est nommé dans le film."),
 (X,"Regardez bien les rochers de la Lune : quelqu'un y a écrit « Kilroy was here », le graffiti fétiche des soldats américains."))
c("Walky Talky Hawky",1946,F4,(A,"Première apparition de Charlie le coq (Foghorn Leghorn)."),(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("The Squawkin' Hawk",1942,F4,(A,"Première apparition du petit faucon Henery Hawk."))
c("The Aristo-Cat",1943,L4,(A,"Première apparition des souris Hubie et Bertie, et du chat Claude."))
c("The Goofy Gophers",1947,F4,(A,"Première apparition des deux spermophiles si polis, Mac et Tosh."))
D[-1]["alias"]=["Goofy Gophers"]
c("Hop, Look and Listen",1948,F4,(A,"Première apparition du bébé kangourou Hippety Hopper, que Sylvestre prend pour une souris géante."))
c("Gorilla My Dreams",1948,L4,(A,"Première apparition du gorille Gruesome."))
c("Rabbit Punch",1948,L4,(A,"Première apparition du catcheur Crusher."))
c("Mississippi Hare",1949,L4,(A,"Première apparition du colonel Shuffle."))
c("An Egg Scramble",1950,F5,(A,"Première apparition de la poule Miss Prissy."))
c("Little Boy Boo",1954,F5,(A,"Première apparition du poussin surdoué Egghead Jr."))
c("Cat-Tails for Two",1953,F5,(A,"Première apparition de Speedy Gonzales, avec un dessin très différent de celui qu'on connaît."))
c("Speedy Gonzales",1955,F5,(P,"Oscar du meilleur court métrage d'animation."),(A,"Première rencontre de Speedy et Sylvestre, avec le Speedy redessiné par l'équipe de Freleng."))
c("Don't Give Up the Sheep",1953,F5,(A,"Premier épisode de la série avec Ralph le loup et Sam le chien de berger."))
c("Bewitched Bunny",1954,W+"Bewitched_Bunny",
 (A,"Première apparition de la sorcière Hazel."),
 (K,"Bugs renvoie le Prince charmant, perdu dans le mauvais conte : « Vous cherchez Blanche-Neige. »"))
c("Knighty Knight Bugs",1958,W+"Knighty_Knight_Bugs",
 (P,"Le seul Bugs Bunny à avoir remporté l'Oscar. C'est aussi le dernier Oscar du studio, fermé en 1963."))
c("Birds Anonymous",1957,W+"Birds_Anonymous",
 (P,"Oscar du meilleur court métrage d'animation. Il battait un autre Warner, Tabasco Road, avec Speedy Gonzales."),
 (C,"La statuette est revenue plus tard à Mel Blanc, qui en avait fait son cartoon préféré à doubler."),
 (K,"Parodie des Alcooliques anonymes, filmée comme un film noir."))
c("Back Alley Oproar",1948,W+"Back_Alley_Oproar",
 (X,"Remake de Notes to You (1941). Freleng refera l'histoire en 1967 avec l'Inspecteur, dans Le Quiet Squad."),
 (M,"Le final à plusieurs voix est le sextuor de Lucia di Lammermoor."),
 (X,"Une des rares fois où Sylvestre gagne."))
c("Rhapsody in Rivets",1941,F4,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."),(M,"Un immeuble se construit au rythme de la Rhapsodie hongroise n° 2 de Liszt, que Freleng reprendra dans Rhapsody Rabbit.",W+"Rhapsody_Rabbit"))
c("Pigs in a Polka",1943,F4,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("Hiawatha's Rabbit Hunt",1941,F4,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("Greetings Bait",1943,F4,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."),(C,"Le ver chanteur imite le comique moustachu Jerry Colonna."))
c("Mouse Wreckers",1949,F4,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("From A to Z-Z-Z-Z",1954,F5,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("Sandy Claws",1955,F5,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("Tabasco Road",1957,F5,(P,"Nommé à l'Oscar du meilleur court métrage d'animation, battu par Birds Anonymous.",W+"Birds_Anonymous"))
c("Mexicali Shmoes",1959,F5,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
for t,a in(("Mouse and Garden",1960),("High Note",1960),("Nelly's Folly",1961),("Beep Prepared",1961),("Now Hear This",1963)):
    c(t,a,L6,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
c("Rocket Squad",1956,F5,(K,"Parodie des séries policières Dragnet et Racket Squad."))
c("Deduce, You Say!",1956,F5,(K,"Daffy en « Doorlock Holmes », parodie de Sherlock Holmes.",W+"The_Great_Piggy_Bank_Robbery"))
c("Robin Hood Daffy",1958,F5,(K,"Parodie de Robin des Bois."))
c("China Jones",1959,F5,(K,"Parodie de la série télé China Smith."))
c("This Is a Life?",1955,F5,(K,"Parodie de l'émission This Is Your Life."))
c("Hyde and Hare",1955,F5,(K,"Parodie de Docteur Jekyll et Mister Hyde."))
c("Dr. Jerkyl's Hide",1954,F5,(K,"Parodie de Docteur Jekyll et Mister Hyde."))
c("Hoppy-Go-Lucky",1952,F5,(K,"Clin d'œil à Des souris et des hommes, avec un gros chat nommé Benny."))
c("The Mouse That Jack Built",1959,F5,(C,"Jack Benny et la troupe de son émission de radio doublent leurs propres souris. Benny apparaît en chair et en os à la fin."))
c("Lumber Jack-Rabbit",1953,F5,(X,"Ce cartoon avait été annoncé comme un film en 3D (relief)."),(K,"Bugs y croise Paul Bunyan, le bûcheron géant des légendes américaines."))
c("The Hole Idea",1955,F5,(X,"Robert McKimson, le réalisateur, a animé tout le film lui-même."))
c("The Ducktators",1942,F4,(C,"Hitler, Mussolini et Tojo y sont caricaturés en volailles de basse-cour."))
c("Ain't That Ducky",1945,F4,(C,"Le chasseur est dessiné d'après l'acteur Victor Moore, qui lui prête aussi sa voix."))
c("Hollywood Canine Canteen",1946,F4,(C,"Les vedettes de Hollywood y sont caricaturées en chiens."))
c("A-Lad-In His Lamp",1948,F4,(C,"Le génie est dessiné d'après l'acteur Jim Backus, qui lui prête aussi sa voix."))
c("The Hep Cat",1942,F4,(X,"Premier cartoon en couleurs de la série Looney Tunes."))
c("Little Red Riding Rabbit",1944,F4,(X,"Premier cartoon où Mel Blanc est crédité à l'écran pour les voix."))
c("Coyote Falls",2010,L6,(X,"Premier cartoon Looney Tunes en images de synthèse."))
c("Box Office Bunny",1991,L6,(X,"Premier Bugs Bunny depuis 1964."))
c("Pancho's Hideaway",1964,L6,(X,"Premier cartoon produit par DePatie-Freleng pour Warner."))
c("Cool Cat",1967,L6,(A,"Première apparition du tigre Cool Cat et du colonel Rimfire."))
c("Merlin the Magic Mouse",1967,L6,(A,"Première apparition de la souris magicienne Merlin et de son assistant Second Banana."))

c("Red Hot Riding Hood",1943,W+"Red_Hot_Riding_Hood",
 (A,"Première apparition de Red, la chanteuse de cabaret qui rend le loup fou. Elle a largement inspiré Jessica Rabbit."),
 (X,"La censure a exigé des coupes dans les réactions du loup. Des copies intégrales auraient quand même été projetées aux soldats américains à l'étranger."),
 (X,"Une première fin mariait le loup devant un juge de paix à la tête de Tex Avery. Elle a été animée, puis abandonnée."),
 (P,"N° 7 des 50 plus grands cartoons en 1994, le mieux classé de la MGM."))
c("King-Size Canary",1947,W+"King-Size_Canary",
 (K,"La souris lit The Lost Squeekend, d'après The Lost Weekend, le roman porté à l'écran sous le titre Le Poison."),
 (X,"La souris refuse d'être mangée parce qu'elle a déjà vu ce dessin animé."),
 (P,"N° 10 des 50 plus grands cartoons en 1994."))
c("Bad Luck Blackie",1949,W+"Bad_Luck_Blackie",
 (K,"Le titre joue sur Boston Blackie, une série radio populaire. Le livre où finit le chaton, « Kitty Foiled », renvoie au roman Kitty Foyle."),
 (C,"Marv Wolfman s'en est inspiré pour créer la Chatte noire (Black Cat) dans Spider-Man."),
 (M,"Les Stray Cats en ont repris des extraits dans leur clip « Stray Cat Strut »."),
 (P,"N° 15 des 50 plus grands cartoons en 1994."))
c("Blitz Wolf",1942,W+"Blitz_Wolf",
 (X,"Premier cartoon de Tex Avery pour la MGM."),
 (C,"Le loup, Adolf Wolf, est une caricature de Hitler. Le sergent Pork tient son nom du sergent York, héros américain de 1914-1918."),
 (C,"Pinto Colvig double le cochon prévoyant, comme il l'avait fait dans Les Trois Petits Cochons de Disney."),
 (P,"Nommé à l'Oscar, battu par Der Fuehrer's Face de Disney."))
c("Dumb-Hounded",1943,W+"Dumb-Hounded",(A,"Première apparition de Droopy."),(X,"Tex Avery a repris la même idée dans Northwest Hounded Police (1946)."))
c("Northwest Hounded Police",1946,W+"Dumb-Hounded",(X,"Reprend l'idée de Dumb-Hounded (1943), le premier Droopy, avec de nouveaux gags."))
c("Screwball Squirrel",1944,W+"Screwball_Squirrel",(A,"Première apparition de l'écureuil Screwy, qui n'aura que cinq films. Tex Avery aurait fini par ne plus le supporter."))
c("Lonesome Lenny",1946,W+"Screwball_Squirrel",(K,"Parodie de Des souris et des hommes de John Steinbeck."))
c("Magical Maestro",1952,W+"Magical_Maestro",
 (P,"Inscrit au National Film Registry en 1993."),
 (M,"Poochini, d'après Puccini, chante l'air de Figaro du Barbier de Séville. Sa voix est celle de Carlos Julio Ramírez, reprise d'un enregistrement fait pour Escale à Hollywood."),
 (C,"Parmi ses transformations, Poochini devient Carmen Miranda et chante « Mamãe eu quero »."),
 (X,"Le poil qui tremble en bas de l'image est un gag. Avery l'avait déjà utilisé dans Aviation Vacation (1941)."))
c("Aviation Vacation",1941,W+"Magical_Maestro",(X,"On y trouve déjà le gag du poil coincé dans le projecteur, que Tex Avery reprendra dans Magical Maestro."))
c("Little Rural Riding Hood",1949,W+"Little_Rural_Riding_Hood",
 (K,"Suite de Red Hot Riding Hood, croisée avec la fable du rat des villes et du rat des champs."),
 (C,"Daws Butler double le loup des villes en imitant l'acteur George Sanders."),
 (P,"N° 23 des 50 plus grands cartoons en 1994."))
c("Swing Shift Cinderella",1945,W+"Red_Hot_Riding_Hood",(X,"Suite de Red Hot Riding Hood, avec le même loup et la même chanteuse."))
c("The Shooting of Dan McGoo",1945,W+"Red_Hot_Riding_Hood",(A,"La chanteuse de Red Hot Riding Hood y revient."))
c("Wild and Woolfy",1945,W+"Red_Hot_Riding_Hood",(A,"La chanteuse de Red Hot Riding Hood y revient."))
c("The Hick Chick",1946,W+"Red_Hot_Riding_Hood",(A,"La chanteuse de Red Hot Riding Hood y fait une apparition."))
c("Symphony in Slang",1951,W+"Symphony_in_Slang",(X,"Le film se compose surtout d'images fixes, au style très dépouillé."),(C,"Les trois personnages ont la voix de l'acteur de radio John Brown."))
TJ=W+'Tom_and_Jerry_filmography'
c("Puss Gets the Boot",1940,W+"Puss_Gets_the_Boot",
 (A,"Premier Tom et Jerry, sauf que Tom s'appelle ici Jasper."),
 (X,"Les noms Tom et Jerry viennent d'un concours interne au studio. L'animateur John Carr a gagné 50 dollars."),
 (X,"Hanna et Barbera ont réalisé le film, mais seul le producteur Rudolf Ising est crédité."),
 (P,"Nommé à l'Oscar, battu par un autre film de la MGM, The Milky Way."))
c("The Cat Concerto",1947,W+"The_Cat_Concerto",
 (M,"Tom joue la Rhapsodie hongroise n° 2 de Liszt. Le pianiste Lang Lang dit que ce film lui a donné envie de jouer."),
 (X,"Bugs Bunny jouait le même morceau, avec des gags presque identiques, dans Rhapsody Rabbit (1946). Chaque studio a accusé l'autre de plagiat."),
 (P,"Oscar du meilleur court métrage d'animation, le quatrième d'affilée pour la série. N° 42 des 50 plus grands cartoons en 1994."))
for t,a in(("The Yankee Doodle Mouse",1943),("Mouse Trouble",1944),("Quiet Please!",1945),("The Little Orphan",1949),("The Two Mouseketeers",1952),("Johann Mouse",1953)):
    c(t,a,TJ,(P,"Oscar du meilleur court métrage d'animation."))
for t,a in(("The Night Before Christmas",1941),("Dr. Jekyll and Mr. Mouse",1947),("Hatch Up Your Troubles",1949),("Jerry's Cousin",1951),("Touché, Pussy Cat!",1954)):
    c(t,a,TJ,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
for t,a,x in(("Dog Trouble",1942,"du bouledogue Spike, encore sans nom"),("Puss n' Toots",1942,"de la chatte Toots"),("Sufferin' Cats!",1943,"du chat de gouttière Meathead"),("Baby Puss",1943,"des chats Butch et Topsy"),("Springtime for Thomas",1946,"de la belle Toodles Galore"),("The Milky Waif",1946,"du souriceau Nibbles"),("Kitty Foiled",1948,"du canari Cuckoo"),("Old Rockin' Chair Tom",1948,"du chat roux Lightning"),("Love That Pup",1949,"de Tyke, le fils de Spike"),("Little Quacker",1950,"du caneton Quacker"),("Pecos Pest",1955,"de l'oncle Pecos"),("Busy Buddies",1956,"de la baby-sitter Jeannie et du bébé"),("Triplet Trouble",1952,"des trois chatons Fluff, Muff et Puff")):
    c(t,a,TJ,(A,"Première apparition "+x+"."))
c("Dr. Jekyll and Mr. Mouse",1947,TJ,(K,"Parodie de Docteur Jekyll et Mister Hyde."))
prev=[d for d in D[:-1] if d["titre"]=="Dr. Jekyll and Mr. Mouse"][0]; prev["anecdotes"]+=D.pop()["anecdotes"]
prev=[d for d in D if d["titre"]=="The Milky Waif"][0]; prev["alias"]=["The Milky Wall"]
# Disney
DS=W+'List_of_Walt_Disney_Productions_short_films_(1928–1939)'
DS4=W+'List_of_Walt_Disney_Productions_short_films_(1940–1949)'
DS5=W+'List_of_Walt_Disney_Productions_short_films_(1950–1959)'
c("Steamboat Willie",1928,W+"Steamboat_Willie",
 (A,"Premier Mickey sorti en salle, et premier dessin animé Disney à son synchronisé.",DS),
 (K,"Le titre parodie Steamboat Bill, Jr., le film de Buster Keaton sorti la même année."),
 (X,"Walt Disney fait lui-même la voix de Mickey."),
 (P,"Inscrit au National Film Registry en 1998. Il est entré dans le domaine public aux États-Unis le 1er janvier 2024."))
c("Plane Crazy",1929,W+"Plane_Crazy",
 (A,"Le tout premier Mickey produit, d'abord montré muet en 1928, puis ressorti sonorisé.",DS),
 (C,"Mickey s'y prend pour Charles Lindbergh, qui venait de traverser l'Atlantique en avion."))
c("The Skeleton Dance",1929,W+"The_Skeleton_Dance",
 (A,"Premier épisode des Silly Symphonies.",DS),
 (X,"Animé presque entièrement par Ub Iwerks, sur une musique de Carl Stalling."))
c("The Chain Gang",1930,W+"Pluto_(Disney)",(A,"Première apparition d'un chien qui deviendra Pluto. Il prend ce nom dans The Moose Hunt (1931)."))
c("Mickey's Revue",1932,W+"Goofy",(A,"Première apparition de Dingo, alors appelé Dippy Dawg."))
c("Flowers and Trees",1932,W+"Flowers_and_Trees",
 (X,"Premier dessin animé commercial tourné en Technicolor trichrome. Commencé en noir et blanc, il a été refait en couleurs."),
 (P,"Premier Oscar du court métrage d'animation, la première année où ce prix a été décerné."))
c("Three Little Pigs",1933,W+"Three_Little_Pigs_(film)",
 (P,"Oscar du meilleur court métrage d'animation."),
 (M,"Sa chanson « Who's Afraid of the Big Bad Wolf? » est devenue un hymne de l'Amérique de la Grande Dépression."),
 (A,"Première apparition du Grand Méchant Loup, qui reviendra dans plusieurs suites."))
c("Mickey's Gala Premier",1933,W+"Mickey's_Gala_Premier",(C,"Les vedettes d'Hollywood viennent à la première d'un film de Mickey : Laurel et Hardy, les Marx Brothers, Greta Garbo et bien d'autres."))
c("The Wise Little Hen",1934,W+"The_Wise_Little_Hen",(A,"Première apparition de Donald Duck, avec la voix de Clarence Nash."))
c("The Band Concert",1935,W+"The_Band_Concert",
 (X,"Premier Mickey en couleurs sorti en salle."),
 (M,"Mickey dirige l'ouverture de Guillaume Tell de Rossini, que Donald sabote en jouant Turkey in the Straw."),
 (P,"N° 3 des 50 plus grands cartoons en 1994."))
c("The Tortoise and the Hare",1935,W+"The_Tortoise_and_the_Hare_(film)",
 (P,"Oscar du meilleur court métrage d'animation."),
 (X,"Le lièvre Max Hare est souvent cité parmi les inspirations de Bugs Bunny."))
c("The Old Mill",1937,W+"The_Old_Mill",
 (X,"Premier film tourné avec la caméra multiplane de Disney, qui donne de la profondeur aux décors. Un banc d'essai pour Blanche-Neige."),
 (P,"Oscar du meilleur court métrage d'animation."))
c("Don Donald",1937,W+"Daisy_Duck",(A,"Première apparition d'une amoureuse de Donald, Donna Duck, ancêtre de Daisy. Daisy elle-même arrive dans Mr. Duck Steps Out (1940)."))
c("Mr. Duck Steps Out",1940,W+"Daisy_Duck",(A,"Première apparition de Daisy Duck."))
c("Mother Goose Goes Hollywood",1938,W+"Mother_Goose_Goes_Hollywood",(C,"Les comptines de ma mère l'Oie jouées par des stars caricaturées : Katharine Hepburn, W. C. Fields, Laurel et Hardy, les Marx Brothers…"))
c("Donald's Nephews",1938,W+"Huey,_Dewey,_and_Louie",(A,"Première apparition de Riri, Fifi et Loulou."))
c("Private Pluto",1943,W+"Chip_'n'_Dale",(A,"Première apparition de Tic et Tac, encore sans nom."))
c("Der Fuehrer's Face",1943,W+"Der_Fuehrer's_Face",
 (P,"Oscar du meilleur court métrage d'animation."),
 (X,"Donald rêve qu'il travaille dans une usine d'obus de l'Allemagne nazie."),
 (M,"La chanson du titre, enregistrée par Spike Jones, a eu du succès avant même la sortie du film."))
c("Lend a Paw",1941,W+"Lend_a_Paw",(P,"Oscar du meilleur court métrage d'animation."),(X,"Remake de Mickey's Pal Pluto (1933)."))
c("Toot, Whistle, Plunk and Boom",1953,W+"Toot,_Whistle,_Plunk_and_Boom",(P,"Oscar du meilleur court métrage d'animation."),(X,"Premier dessin animé tourné en CinemaScope."))
for t,a in(("Three Orphan Kittens",1935),("The Country Cousin",1936),("Ferdinand the Bull",1938),("The Ugly Duckling",1939)):
    c(t,a,DS,(P,"Oscar du meilleur court métrage d'animation."))
for t,a,s in(("Mickey's Orphans",1931,DS),("Building a Building",1933,DS),("Who Killed Cock Robin?",1935,DS),("Good Scouts",1938,DS),("Brave Little Tailor",1938,DS),("The Pointer",1939,DS),
             ("Truant Officer Donald",1941,DS4),("Reason and Emotion",1943,DS4),("How to Play Football",1944,DS4),("Donald's Crime",1945,DS4),("Squatter's Rights",1946,DS4),("Chip an' Dale",1947,DS4),("Pluto's Blue Note",1947,DS4),("Mickey and the Seal",1948,DS4),("Tea for Two Hundred",1948,DS4),("Toy Tinkers",1949,DS4),
             ("Lambert the Sheepish Lion",1952,DS5),("Rugged Bear",1953,DS5),("Ben and Me",1953,DS5),("Pigs Is Pigs",1954,DS5),("No Hunting",1955,DS5),("The Truth About Mother Goose",1957,DS5),("Paul Bunyan",1958,DS5),("Donald in Mathmagic Land",1959,DS5),("Noah's Ark",1959,DS5)):
    c(t,a,s,(P,"Nommé à l'Oscar du meilleur court métrage d'animation."))
json.dump(D,open('plugin.video.cacartoon/resources/data/anecdotes.json','w'),ensure_ascii=False,indent=1)
print(len(D),sum(len(d['anecdotes']) for d in D))
