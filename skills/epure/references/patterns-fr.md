# Motifs propres au français

Catalogue pour la prose française. Force : **F** = agir dès la première
occurrence · **M** = agir quand le motif se répète ou s'accompagne d'autres
signaux · **f** = faible seul, n'a de sens qu'en grappe.

Les identifiants (FR-A1…) sont les `ref` affichées par `scripts/slop_scan.py`.
Les motifs structurels (familles A, B, G) sont les plus durables ; le lexique
(D) vieillit à chaque génération de modèles.

Sources principales : **samber/humaniseur-fr** (MIT, 38 motifs) et
**jurigis/avoid-ai-writing-fr** (MIT, 45 motifs, lexique sourcé par niveaux),
réorganisés et complétés (typographie, anglicismes, détection outillée).
Voir `sources.md`.

**Usage dans epure : on retouche, on ne réécrit pas.** Chaque motif ci-dessous
se corrige en changeant le plus petit passage possible (un mot, un tour, une
incise), sans toucher aux phrases voisines ni ajouter de fait. Les motifs
d'architecture (famille G) se **signalent** à l'auteur ; ils ne se corrigent
que sur demande explicite de restructuration.

---

## Contexte : formel n'est pas IA

Le français professionnel est plus soutenu que l'anglais. « Néanmoins »,
« toutefois », une subordonnée bien construite, une phrase périodique, le
plan thèse/antithèse appris à l'école : tout cela est du bon français, pas une
signature de machine.

- **Ne jamais abaisser le registre.** Un texte soutenu reste soutenu après
  réécriture. Passer en familier pour « faire humain » est une autre forme
  d'artifice.
- L'ennemi est le **formulaire**, pas le **formel** : ne retirer que ce qui
  est mécanique (inflation, copule évitée, synonymes tournants, remplissage).
- **Règle des trois signaux** : un marqueur isolé est du bruit (le français
  humain en contient) ; trois marqueurs différents dans le même passage
  justifient une réécriture. Le rapport du script les signale comme « points
  chauds ».
- **Une seule passe.** Repasser le même texte retire de la variance à chaque
  fois. Si le résultat sent encore la machine, il manque du contenu ancré (un
  fait, une date, un avis), pas un nettoyage de plus.

### FR-T1 · Ton d'origine

Une retouche garde le ton de l'auteur : registre, personne et forme
d'adresse (je, nous, on ; tu ou vous), types de phrases (questions,
exclamations), attitude (chaleur, ironie, colère, doute), vocabulaire du
métier. Elle ne rend le texte ni plus soutenu, ni plus familier, ni plus
poli, ni plus enthousiaste. Seul signal outillé : tutoiement et vouvoiement
mélangés dans un même texte, qui trahit souvent un assemblage ; garder la
forme dominante de l'auteur. `diff_spans.py` signale une retouche qui
introduit une personne ou une forme d'adresse absente de l'original, ou un
« ! » ou un « ? » de plus.

### Profils de contexte

Le contexte change ce qui est un tic. Sans indication, le déduire du texte.

| Contexte | Toléré | Strict |
|---|---|---|
| `technique` (doc, README, spec, template) | listes, titres, tableaux, passif dans les procédures, « robuste », « implémenter », « mettre en œuvre » | résidus, inflation, méta-discours, attributions vagues |
| `email` | formules d'appel et de politesse, « n'hésitez pas à » en clôture d'un vrai courriel | ouvertures de chatbot, flatterie |
| `linkedin` / `social` | phrases courtes, un ou deux émojis, un ou deux hashtags | hashtags en rafale, faux insight, « Et si… ? », langue de bois |
| `management` (mémo, note, rapport) | registre soutenu, nominalisations | langue de bois managériale, paires génériques, clôtures prospectives |
| `communiqué` / marketing | structure imposée du genre | vocabulaire promotionnel, preuves sociales non sourcées |
| `académique` | passif, nominalisation, connecteurs logiques, plan dialectique | sources vagues, inflation, résidus |

Les résidus de chatbot et les clôtures génériques ne sont tolérés nulle part.

## A. Résidus de conversation

**FR-A1 · Emballage de chatbot (F).** « Voici un aperçu… », « J'espère que
cela vous sera utile ! », « N'hésitez pas à… », « Souhaitez-vous que je… »,
« Excellente question ! », « Vous avez tout à fait raison », « Bien sûr ! »,
« Absolument ! ». Artefacts collés : `oaicite`, `:contentReference[…]`,
`turn0search0`, `utm_source=chatgpt.com`, `[Votre nom]`, Markdown non rendu
(`**mot**`, `##`) dans un courriel ou un document Word. Supprimer l'emballage,
garder le contenu.

**FR-A3 · Boucles de confirmation (F).** « Vous me demandez… », « Pour
répondre à votre question… », « C'est une question intéressante parce
que… ». Le texte reformule la demande avant d'y répondre. Retirer la boucle.

**FR-A2 · Limites de connaissance et refus (F).** « En tant qu'IA… »,
« Selon les informations disponibles… », « Bien que les détails spécifiques
soient limités… », « Je suis désolé, mais je ne peux pas… ». Dire ce que la
source ne montre pas, ou couper. Ne jamais combler le trou par une hypothèse
plausible.

## B. Mise en scène au lieu d'énoncer

**FR-B1 · Parallélisme négatif (F).** « Non seulement… mais aussi… »,
« Il ne s'agit pas seulement de X, il s'agit de Y », « Ce n'est pas un X,
c'est un Y », « Bien plus qu'un outil, un partenaire », « Pas un X. Pas un Y.
Un Z. ». La moitié négative répond à une affirmation que personne n'a faite.
Énoncer Y. Garder le contraste si le lecteur croit réellement X.
> Il ne s'agit pas seulement de suivre des indicateurs ; il s'agit de créer une culture.
> → Il s'agit de suivre des indicateurs et de créer une culture.

(Retouche : la tournure disparaît, les deux idées restent, rien n'est ajouté.)

**FR-B2 · Ouvertures formulaires (F).** « Dans un monde en constante
évolution », « Dans le paysage actuel/numérique », « À l'ère du… »,
« Plongeons dans… », « Dans cet article, nous allons voir », « Bienvenue dans
ce guide complet », « Que vous soyez débutant ou expert », « Découvrez
comment… », l'accroche « Et si… ? ». Commencer par le sujet.

**FR-B3 · Clôtures formulaires (M) et fin positive (F).** Paragraphe final
ouvert par « En conclusion », « En somme », « En définitive », « Au final »,
« Pour résumer » ; « L'avenir s'annonce prometteur », « un pas dans la bonne
direction », « continue de prospérer », « Seul l'avenir le dira ». Finir sur un
fait, une décision ou la prochaine étape réelle.

**FR-B4 · Pseudo-profondeur et faux insight (M/F).** « La vraie question
est… », « Ce qui compte vraiment », « Au fond, », « la pierre angulaire »,
« le fil rouge », « Ce que personne ne vous dit », « Ce que la plupart des gens
ignorent ». Remplacer par l'affirmation précise.

**FR-B5 · Méta-discours (M).** « Il est important de noter que », « Il
convient de souligner », « Il est à noter que », « Notons que », « Vous
l'aurez compris », « Comme nous l'avons vu ». Supprimer, commencer par le
fait.
> Il est important de noter que le comité se réunit le lundi.
> → Le comité se réunit le lundi.

**FR-B6 · Artefacts de raisonnement (M).** « Regardons cela étape par étape »,
« Laissez-moi décomposer », « Explorons ensemble », « Regardons de plus
près ». Traces du chatbot qui pense à voix haute. Supprimer ; la conclusion
vient d'abord.

**FR-B3 (complément) · Narration prospective.** « pourrait devenir l'un des
enjeux majeurs de la prochaine décennie », « une nouvelle ère s'ouvre ».
Supprimer la phrase, ou la garder si l'auteur fournit qui, quoi et quand.

## C. Inflation et autorité empruntée

**FR-C1 · Inflation de signification (M).** « témoigne de », « joue un rôle
crucial/clé/majeur », « marque un tournant », « ouvre la voie à »,
« s'inscrit dans une démarche/dynamique », « en constante évolution »,
« un enjeu majeur », « empreinte indélébile ». **Doublets** : « crucial et
essentiel », « robuste et fiable », « innovant et avant-gardiste », « simple et
intuitif ». Garder le fait, retirer l'importance proclamée.

**FR-C2 · Participe présent décoratif (M).** « …, renforçant ainsi… »,
« …, soulignant… », « …, reflétant une dynamique… », « …, contribuant à… ».
C'est l'équivalent du « -ing » anglais. Couper, ou dire ce qui suit et selon
qui.

**FR-C3 · Langage promotionnel (M).** niché, au cœur de, à couper le souffle,
incontournable, un véritable atout/levier/joyau, révolutionnaire, sans effort,
en toute simplicité, tout-en-un, libérez votre potentiel, boostez. Variante
d'édition : l'IA ajoute des adjectifs valorisants absents de la source
(« nos *vaillants* soldats ») ou des doublets inclusifs que l'auteur n'avait
pas écrits. Revenir au texte source.

**FR-C4 · Attributions vagues (M).** « Les experts s'accordent à dire »,
« De nombreuses études montrent », « Il est communément admis », « Les
observateurs soulignent ». Nommer la source ou couper.

**FR-C5 · Évitement de la copule (M).** « constitue », « représente », « se
positionne comme », « fait office de », « s'impose comme », « dispose de ».
Écrire « est », « a ».

**FR-C6 · Précautions empilées et esquives (f).** « pourrait
potentiellement », « il se pourrait éventuellement que », le conditionnel
d'esquive (« il serait intéressant de noter »), les formules impersonnelles
(« Il s'avère que », « Il apparaît que », « Il ressort de cette analyse »),
les adverbes d'esquive en tête (« Fondamentalement, », « En substance, »,
« Globalement, »). Une nuance, là où le doute est réel ; sinon la forme
directe. Désaccord entre sources : humaniseur-fr voit dans « Force est de
constater » une marque humaine, avoid-ai-writing-fr une esquive
impersonnelle. Juger au contexte ; aucune règle automatique.

**FR-C8 · Dithyrambe et effusion (f, M en grappe).** Superlatifs sans
fait (« exceptionnel », « remarquable », « incroyable », « extraordinaire »,
« sans précédent », « d'exception ») ; effusions (« Je suis tellement ravi
de », « un immense merci », « du fond du cœur », « une aventure humaine
incroyable »). Retouche : supprimer l'intensif, sans le remplacer par un
autre. « Une équipe remarquable qui a livré en six semaines » → « Une
équipe qui a livré en six semaines ». Garder l'enthousiasme que l'auteur
rattache à un fait, et les formules attendues d'un vrai courriel de
remerciement.

**FR-C7 · Fausse concession (M).** « Bien que X présente des limites, il
reste remarquable ». La concession est posée pour être aussitôt annulée.
Retouche minimale : garder la limite si elle est nommée, retirer
l'appréciation qui l'efface.

## D. Lexique

**FR-D1 · Vocabulaire IA (f, fort en grappe).**

| Mot ou tournure | Stratégie |
|---|---|
| crucial, essentiel, primordial | terme du domaine, ou rien |
| également (marqueur le plus fréquent selon Labbé et al.) | « aussi », ou rien ; un par paragraphe au plus |
| notamment (au-delà d'environ 1 pour 800 mots) | « en particulier », « entre autres », ou restructurer |
| défi | « problème », « difficulté », ou nommer l'obstacle |
| significatif, robuste, substantiel | un chiffre |
| levier, écosystème, synergie, paradigme, catalyseur | le mécanisme concret |
| le paysage actuel / numérique | supprimer |
| un véritable X, véritablement | supprimer l'intensif |
| holistique, disruptif | « global », « de rupture », ou décrire le changement |
| captivant, fascinant, passionnant | dire ce qui est intéressant |
| mettre en lumière | « montrer » |
| optimiser, favoriser, permettre de | verbe concret : dire ce qui se passe |
| naviguer dans, déverrouiller le potentiel | calques : décrire l'action |
| dispositif, acteurs, parties prenantes, mise en œuvre, dynamique territoriale | « jargon de ministre » : hors texte administratif, mot simple |
| innovant, harmonieux, verdoyant, dynamique (adjectif) | relevés comme surreprésentés (Blog du Modérateur, Startups Nation, via avoid-ai-writing-fr) : décrire ce qui est nouveau, accordé, vert |
| une multitude de, un large éventail de, une pléthore de | un nombre, ou la liste réelle |
| à la fois X et Y (répété) | une fois passe ; en série, c'est un gabarit |

**FR-D3 · Langue de bois managériale (M en grappe).** « dans une logique
de », « s'inscrire dans une démarche », « s'articuler autour de »,
« leviers de performance », « approche globale », « démarche qualité »,
« bonnes pratiques » (lesquelles ?), « transformation digitale » ; paires
génériques « enjeux et opportunités », « défis et perspectives » ; listes
à puces de substantifs abstraits sans verbe ni donnée (« • Vision globale
• Enjeux stratégiques »). Hors texte institutionnel, remplacer le tour par le
verbe concret qu'il cache, si la source le donne ; sinon signaler.

**FR-D4 · Verbiage (f).** Choisir la forme la plus courte :

| Long | Court |
|---|---|
| afin de pouvoir, dans le but de, en vue de permettre | pour |
| en raison du fait que, du fait que | parce que, car |
| en ce qui concerne, au niveau de | sur, pour, (rien) |
| être en mesure de | pouvoir |
| procéder à la mise en place de | mettre en place |
| effectuer une analyse, réaliser une vérification | analyser, vérifier |
| à l'heure actuelle | aujourd'hui |
| dans l'éventualité où | si |
| il y a lieu de | il faut |
| de manière significative, de manière efficace | un chiffre, ou rien |

Les nominalisations en chaîne (« la mise en œuvre de la sécurisation des
livrables ») se retouchent en rendant le verbe : « sécuriser les
livrables ».

**FR-D2 · Connecteurs mécaniques (f).** Phrases ouvertes par « Par
ailleurs, », « En outre, », « De plus, », « Ainsi, », « Dans ce contexte, »,
« Notamment, », « Enfin, ». Juxtaposer, ou choisir un connecteur qui porte du
sens. Les modèles emploient rarement « or », « reste que », « toujours
est-il que », « n'empêche que », « soit dit en passant » : ils signent plutôt
une main humaine, à condition de ne pas les plaquer.

## E. Anglicismes de modèle

**FR-E1 · Calques (M ; F quand ils s'accumulent).** Les modèles pensent
d'abord en anglais ; une part notable de leurs fautes en français vient de là.

| Calque | Français |
|---|---|
| faire (du) sens | avoir du sens, être logique |
| adresser un problème, un sujet | traiter, aborder, répondre à |
| impacter | toucher, affecter, avoir un effet sur |
| supporter (= soutenir) | prendre en charge, soutenir |
| définitivement (= assurément) | sans aucun doute, certainement |
| basiquement | en gros, au fond |
| être en charge de | être chargé de, responsable de |
| initier un projet | lancer, engager |
| délivrer de la valeur | apporter, produire |
| réaliser (= se rendre compte) | se rendre compte |
| opportunité (= occasion) | occasion, possibilité |
| consistant (= cohérent) | cohérent, constant |
| versatile (= polyvalent) | polyvalent |
| digital (hors doigts) | numérique |
| implémenter (hors informatique) | mettre en œuvre |
| compréhensif (= exhaustif) | complet, exhaustif |
| en termes de | côté, pour, ou reformuler |
| dans le futur | à l'avenir |
| challenger, game changer | remettre en cause ; décisif |

## F. Typographie et mise en forme

**FR-F1 · Typographie à l'anglaise (f seul, M en grappe).** Les signes les
plus fiables sont les **mélanges**, pas une variante isolée : un humain garde
ce que produit son clavier.

| Signe | Règle française |
|---|---|
| Guillemets « », “ ”, " " mélangés | un seul style ; « » avec espaces insécables en registre soigné, “ ” acceptables en registre courant |
| Apostrophes ' et ’ mélangées | uniformiser |
| Titres En Majuscules À L'Anglaise | majuscule au premier mot et aux noms propres seulement |
| « le 12 Mars », « chaque Lundi » | mois et jours en minuscules |
| Majuscule après deux-points | minuscule, sauf nom propre ou citation |
| 1,250.50 · 30% | 1 250,50 · 30 % (insécable) en registre soigné |
| « mot—mot » (cadratin collé) | en français l'incise prend des espaces ; souvent une virgule ou des parenthèses suffisent |
| Virgule avant « et » dans une énumération (virgule d'Oxford) | pas de virgule avant « et » |
| « ... » à trois points, « etc... » | « … », « etc. » |

Ne **jamais** supprimer les espaces insécables U+00A0 / U+202F : elles sont
correctes avant « ; : ! ? » et dans « 14 h 30 ». Supprimer en revanche les
caractères de largeur nulle (U+200B, U+200C, U+200D, U+FEFF). Absence
d'espace avant « ; : ! ? » : faible seule (beaucoup d'humains tapent ainsi),
mais signal anglais quand elle s'ajoute aux autres.

Les tirets cadratins en série restent un tic (moins fiable depuis que les
modèles obéissent à « pas de tiret ») : réduire l'abus, sans chasser le
détecteur.

**FR-F2 · Mise en forme par réflexe (M).** Gras mécanique ; listes à
étiquettes en gras suivies de deux-points ; émojis décoratifs en tête de
titre ou de puce (🚀 💡 ✅ 👉), en série et à position fixe ; tableaux pour des
contenus qui ne sont pas tabulaires. Garder un émoji qui remplace des mots ou
porte un ton, dans un média qui s'y prête ; retirer celui qui décore la
structure. En Markdown natif (README, doc technique), titres, listes et
tableaux sont la norme : le motif vise le Markdown collé là où il ne s'affiche
pas.

**FR-F3 · Hashtags en rafale (F en contexte social).** Quatre hashtags
génériques ou plus en fin de post (#Innovation #Leadership #Transformation…).
Garder un ou deux hashtags ciblés.

## G. Rythme et architecture

Dans epure, cette famille se **signale** dans le rapport (« Structure ») et
ne se corrige pas, sauf demande explicite de restructuration. Exception
retouchable : trois phrases de suite ouvertes par le même mot, quand changer
un seul mot suffit.

**FR-G1 · Triades et fausses gammes (f).** Trois adjectifs, trois
propositions, « de X à Y, de A à B » sans échelle réelle. Garder trois
éléments quand il y en a trois.

**FR-G2 · Dispersion des longueurs (M).** La moyenne trahit peu ; ce sont
les extrêmes qui manquent. Dans le corpus de Labbé et al. (vœux présidentiels,
donc un genre étroit), la longueur moyenne est presque identique entre
humains et ChatGPT, mais le modèle ne produit quasiment pas de phrases de
moins de 15 mots ni de plus de 39 (chiffres rapportés par humaniseur-fr).
Réintroduire des phrases courtes et quelques périodes longues. Varier
l'attaque : pas trois phrases de suite ouvertes par « Cela… », « Cette
approche… », « Ce système… ».

**FR-G3 · Style « LinkedIn » (M).** Paragraphes d'une phrase empilés pour
l'effet, points de suspension en pivot (« Et là… tout a changé »), « Spoiler : »,
« 👉 », ton uniformément enthousiaste. Fusionner en vrais paragraphes. Si la
consigne est explicitement un post LinkedIn, le format a ses codes : ne
traiter que le lexique, les anglicismes et les résidus.

**FR-G4 · Architecture de machine (M).** Les motifs les plus durables ; un
texte sans aucun mot signalé peut encore sentir la machine à cause d'eux.
- *Annonce, récapitulation, écho de la consigne* : l'intro annonce le plan,
  la conclusion le répète, la première phrase reformule la question.
  Commencer dans le vif, finir sur ce que l'intro ne laissait pas prévoir.
- *Catalogue sans angle* : sections permutables, tout traité à égale
  profondeur (définition, avantages, inconvénients, bonnes pratiques).
  Choisir un angle ; rendre l'ordre nécessaire.
- *Moule de paragraphe* : idée + deux appuis + mini-conclusion, partout ;
  « D'abord… Ensuite… De plus… Enfin… ». Laisser une idée enjamber deux
  paragraphes ; retirer l'échafaudage.
- *Faux équilibre* : chaque affirmation aussitôt nuancée, « d'une part /
  d'autre part », conclusion « tout dépend du contexte ». Test : supprimer le
  paragraphe d'objection ; si la conclusion ne bouge pas, l'objection était
  décorative. Prendre position ; dire de quoi « ça dépend ». (Au Québec, les
  normes de langage clair des institutions produisent ce même aplat : ne pas
  y voir seul une signature IA.)
- *Granularité constante* : pas une date, un nom, un prix, un message
  d'erreur sur 1 500 mots. Au moins un détail vérifiable par section, fourni
  par la source ou l'auteur.
- *Absence de trous* : tout ce qui est soulevé est résolu. Nommer la limite
  réelle (« je n'ai pas testé au-delà de… »).
- *Liste comme évitement* : une liste à puces pile là où il fallait trancher.
  Remplacer par une phrase qui choisit.
- *Absence d'occasion* : rien ne dit pourquoi ce texte existe, maintenant,
  pour qui. L'ancrer dans son occasion, ou la demander à l'auteur.

**FR-G5 · Sur-sectionnement SEO, question fantôme, inflation de liste (M).**
Un intertitre tous les deux paragraphes, sommaire sur un texte court, bloc
FAQ ou « Points clés à retenir » non demandé, autoquestion (« Pourquoi est-ce
important ? Parce que… »), « Voici 7 raisons de… ». Un titre couvre au moins quatre ou cinq
paragraphes ; transformer les autoquestions en affirmations.

## H. Registre narratif

**FR-H1 · Lyrisme de pacotille (M).** « un instant suspendu », « une promesse
murmurée », « un silence vibrant », « comme si le temps s'était figé » ;
mots fétiches : promesse, suspendu, vibrant, secret, brûlant, murmuré.
humaniseur-fr rapporte aussi un aplatissement des temps et des personnes
(passé simple, imparfait, conditionnel, « on », « il faut » sous-représentés ;
devoir, continuer, tenir, ensemble surreprésentés). Ces écarts sont à
vérifier sur le genre traité : le corpus d'origine n'est pas narratif.
Réintroduire les temps que le genre appelle ; préférer « on » à un « nous »
raide quand le registre le permet.

## I. Ce qui signe une main humaine : à préserver, jamais à ajouter

Une retouche ne doit pas effacer ce qui fait la voix de l'auteur. Laisser
intacts :

- un avis assumé, une ignorance avouée (« je ne sais pas », « pas vérifié ») ;
- l'ironie, l'understatement, l'autodérision ;
- une parenthèse ou une incise qui digresse vraiment ;
- un mot rare, soutenu ou familier ;
- en registre courant : « on », la négation sans « ne », les abréviations
  d'usage (cf., NB, p. ex., 14h30, RDV, CR) ;
- les régionalismes (septante, à tantôt, magasiner…) ;
- les irrégularités de rythme et les répétitions voulues.

epure n'en ajoute aucun : pas d'avis, d'anecdote, de mot d'argot, de
régionalisme, de faute ou d'hésitation que l'auteur n'a pas écrits.

## Quand ne pas agir

- Citations, titres d'œuvres, noms propres, texte qui commente une
  expression au lieu de l'employer.
- Texte informel déjà humain (messagerie, commentaire, coup de gueule) :
  un seul signal ne suffit pas, sauf résidu de chatbot.
- Texte écrit avant le 30 novembre 2022.
- Format qui impose ses codes (communiqué de presse, post LinkedIn, README) :
  le format parle, pas la machine. Ne traiter que ce qu'il laisse libre.
