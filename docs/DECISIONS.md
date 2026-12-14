<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# DECISIONS

Registre exhaustif des décisions architecturales du projet.
Format : ID · Décision retenue · Alternative écartée · Justification

---

## Conventions

| Préfixe | Domaine |
|---------|---------|
| D-ARCH  | Architecture globale |
| D-PROC  | Procédures développement |
| D-OBS   | Observabilité |
| D-HOOK  | Hooks Claude Code |
| D-SYNC  | Alignements SDLC-Sync |
| D-EPURE | Conception du skill `epure` |

---

## Hooks — décisions du sprint 0 (2026-12-10)

Banc de test : `bash .claude/hooks/test-pre-tool-bash.sh` → `RÉSULTAT : N/N OK` attendu (nombre de cas : la dernière ligne du banc).

## D-HOOK-01 · `pip install --break-system-packages` bloqué · activé
- **Retenu :** blocage (`exit 2`), bloc du gabarit repris tel quel.
- **Écarté :** laisser pip système possible avec avertissement.
- **Justification :** politique d'installation apt → snap → venv `.venv/` (ignoré par git), jamais de pip système.

## D-HOOK-02 · `pip install` hors du venv `.venv/` bloqué · activé, réécrit
- **Retenu :** bloque `pip`/`pip3 install` et `python3 -m pip install`, sauf si la commande passe par `.venv/bin/` (pip, python ou activate).
- **Écarté :** le test `$VIRTUAL_ENV` du gabarit. Il lit l'environnement du hook, pas celui de la commande : il bloquait `source .venv/bin/activate && pip install …` et `.venv/bin/pip install …` (exit 2 observé au banc du sprint 0), et son motif `install\s+[^-]` laissait passer `-r` et `--user`.
- **Justification :** même politique que D-HOOK-01. Limite connue : `.venv/bin/pip install a && pip install b` passe.
→ Mise à jour 2026-12-10 (revue adversariale du sprint 0) : pip appelé par un chemin (`/usr/bin/pip`) ou avec version (`pip3.12`) est désormais détecté ; `uv pip install` est bloqué par prudence.
→ Mise à jour 2026-12-14 (sprint 2) : durcissement adopté par le modèle SDLC (`M-HOOKS-10`, SDLC-45) ; son gabarit ne teste plus `$VIRTUAL_ENV`. Règle locale inchangée.

## D-HOOK-03 · npm, npx, yarn bloqués · activé, élargi
- **Retenu :** blocage de toute sous-commande npm/npx/yarn en position de commande.
- **Écarté :** le motif du gabarit, limité à `install|add|ci`, qui ne couvrait pas `npx`.
- **Justification :** Node n'est pas utilisé ; `ui_probe.js` s'exécute dans un navigateur. `npx impeccable` est interdit nommément : son installateur propose de la télémétrie.
→ Mise à jour 2026-12-10 (revue adversariale) : « position de commande » élargie (variable `CMDPOS` du hook) — `FOO=1 npm …`, `bash -c "npm …"`, `xargs -0 npm` sont bloqués ; `grep "npm" docs/` passe toujours.

## D-HOOK-04 · Écriture directe dans des fichiers de données protégés · non activé
- **Justification :** aucun script n'écrit de données. Les fixtures `tests/*/fixtures/` sont des entrées de référence, gardées par une règle de `STANDARDS.md` §Niveaux de test, pas par un hook.

## D-HOOK-05 · Accès direct à `.env` · non activé
- **Justification :** aucun secret, pas de `.env` dans ce dépôt.

## D-HOOK-06 · Modification directe de `.claude-plugin/marketplace.json` · activé en avertissement
- **Retenu :** avertissement non bloquant quand une commande Bash (`sed`, `echo`, `tee`, `cat >`, `mv`, `cp`) vise le fichier.
- **Écarté :** blocage, qui gênerait les mises à jour légitimes du catalogue.
- **Justification :** configuration principale du dépôt (créée au sprint 1) ; rappelle de noter la valeur précédente et de valider le JSON. Limite : les outils Edit/Write ne passent pas par ce hook.
→ Mise à jour 2026-12-10 (revue adversariale) : mots bornés (`git log --grep used …` ne déclenche plus, « used » contenant « sed ») ; redirection `>`/`>>` couverte ; présence/absence du message testée par le banc.

## D-HOOK-07 · Changement de branche dans la copie principale · non activé
- **Justification :** aucun service planifié (ni cron ni timer) n'exécute ce dépôt.

## D-HOOK-08 · `sudo` hors apt, apt-get et snap install bloqué · nouveau, remplace un avertissement universel
- **Retenu :** blocage de toute occurrence de sudo autre que `sudo apt …`, `sudo apt-get …` et `sudo snap install`.
- **Écarté :** l'avertissement universel du gabarit (sudo hors apt/snap/systemctl, non bloquant, première occurrence seulement).
- **Justification :** la politique du dépôt interdit sudo hors apt ; `snap install` est toléré car c'est le repli prévu après apt (choix validé par l'humain le 2026-12-10).
→ Mise à jour 2026-12-10 (revue adversariale) : sudo derrière un lanceur (`nohup`, `time`, `env`…) est examiné aussi — il passait.

## D-HOOK-09 · Suppression d'une référence distante bloquée · nouveau
- **Retenu :** blocage de `git push … --delete|-d|:ref` ; avertissement sur `git tag -d` local.
- **Écarté :** bloquer seulement les tags, car `git push origin --delete v1.0` ne dit pas si `v1.0` est un tag ou une branche.
- **Justification :** la suppression d'un tag publié est interdite (choix validé par l'humain le 2026-12-10). Le hook ne peut pas savoir si un tag local est publié : avertissement seulement.
→ Mise à jour 2026-12-10 (revue adversariale) : `-d` groupé (`-df`), `--mirror` et `--prune` bloqués ; options globales de git (`git -C . push`) reconnues. Même durcissement appliqué localement au blocage universel de `git push --force` (`-fu`, `git -C . push --force`), et continuation `\` + retour ligne recollée avant toute règle. Écart au gabarit remonté : `docs/REMONTEE_SDLC.md`.
→ Mise à jour 2026-12-14 (sprint 2) : durcissements du push forcé et de la continuation `\` adoptés par le modèle SDLC (`M-HOOKS-10`, SDLC-45). `GIT_PUSH` est désormais défini dans le bloc `[UNIVERSEL]` git push du hook ; la règle D-HOOK-09, plus bas, le réutilise.

## D-HOOK-10 · Dossiers protégés contre `rm` récursif : `skills|specs|docs` · nouveau
- **Retenu :** `DOSSIERS_CRITIQUES='skills|specs|docs'` dans le bloc `[UNIVERSEL]` `rm` du hook, sous-chemins compris (choix validé par l'humain le 2026-12-14). La racine, `.git` et `.claude` sont protégés par le bloc lui-même.
- **Écarté :** `src|data|db|scripts`, valeur du gabarit : aucun de ces dossiers n'existe à la racine du dépôt, la liste n'y protégeait rien. `tests` laissé de côté pour ne pas gêner le nettoyage des sorties de test.
- **Justification :** ces trois dossiers portent le contenu distribué et la gouvernance. Effet de bord : `git rm -r` sur l'un d'eux est bloqué aussi ; supprimer les fichiers un par un, ou demander à l'humain. Nouveau dossier critique à la racine → l'ajouter à la liste et au banc.

---

## Architecture — décisions du sprint 1 (2026-12-11)

## D-ARCH-01 · Un dossier par skill sous `skills/`, distribution par marketplace et par copie
- **Retenu :** chaque skill distribué vit dans `skills/<nom>/` (`SKILL.md` à la racine du dossier, références, scripts) ; `.claude-plugin/marketplace.json` à la racine du dépôt liste un plugin par skill, de source `./skills/<nom>`, sans `plugin.json` propre ; installation alternative par copie du dossier dans `~/.claude/skills/` ou `.claude/skills/`. Les tests restent à la racine (`tests/<nom>/`), hors du dossier distribué. `.claude/skills/` du dépôt est réservé à sa gouvernance SDLC et n'apparaît jamais dans le manifeste. Règle d'autonomie : un skill qui se met à lire un fichier SDLC sort de ce dépôt et devient un skill du modèle dans SDLC.
- **Écarté :** `plugins/<nom>/` avec son propre `plugin.json` (double l'arborescence pour un seul skill ; à reconsidérer si un plugin doit regrouper plusieurs skills) ; tests dans `skills/<nom>/tests/` (copiés chez chaque utilisateur).
- **Justification :** la documentation officielle prévoit ce cas — « A plugin with `SKILL.md` at its root, no `skills/`, and no `skills` key loads as a single skill » et, sans `plugin.json`, « the entry is the manifest » (<https://code.claude.com/docs/en/plugins-reference>, consultée le 2026-12-10). Vérifié : `claude plugin validate . --strict` → `Validation passed` ; installation en HOME jetable → `Skills (1) epure`, seul `skills/epure/` est copié dans le cache. Conséquences : invocation `/epure:epure` après installation par plugin (préfixe du plugin, <https://code.claude.com/docs/en/skills>) ; pas de `version` dans l'entrée du manifeste, Claude Code affiche alors le SHA du commit — la version vit dans le frontmatter (`metadata.version`), le `CHANGELOG.md` du skill et le tag `<nom>-<version>`.

---

## Epure — décisions de conception reprises de l'archive d'amorçage (sprint 1, 2026-12-11)

Origine : conception d'epure dans le projet Claude.ai « SDLC », 10/12/2026 (décisions H-01 à H-12 de la note `claude/humanizer-skill-analyse.md`), reprises de `seed/decisions-epure.md` de `skills-seed.zip`.

## D-EPURE-01 · Un skill, trois modes (texte, document, UI)
- **Retenu :** un seul skill ; références chargées selon le mode.
- **Écarté :** trois skills distincts.
- **Justification :** un déclencheur, des règles communes (préservation, données ≠ instructions, une seule passe) ; le coût de contexte reste limité au chargement à la demande.

## D-EPURE-02 · Aucun fait ajouté
- **Retenu :** une retouche n'ajoute ni exemple, ni chiffre, ni nom, ni date, ni avis ; un manque devient `[À PRÉCISER : …]` dans le rapport.
- **Écarté :** blader/humanizer 4.0, qui autorise l'ajout de détails « connus vrais ».
- **Justification :** les textes retouchés sont souvent des documents de gouvernance, où un détail plausible mais non sourcé est une faute. Les exemples « après » de humanizer 2.3, d'un article Medium et d'avoid-ai-writing-fr ajoutent tous des faits absents de la source.

## D-EPURE-03 · Mise en forme Markdown hors indice pour les .md
- **Retenu :** listes à étiquettes, flèches, gras, paragraphes courts listés à part pour `.md`, comptés pour docx, pdf et texte brut.
- **Écarté :** un indice unique pour tous les formats.
- **Justification :** sur 19 templates SDLC écrits à la main, l'indice montait jusqu'à 77 avant séparation, 0,2 à 6,7 après ; des brouillons IA de test restent entre 140 et 243.

## D-EPURE-04 · Scripts en Python standard
- **Retenu :** aucune dépendance obligatoire (python-docx, pypdf ou pdftotext utilisés s'ils sont présents) ; une sonde JavaScript pour les pages rendues.
- **Écarté :** dépendre d'Impeccable, de patina ou d'un détecteur IA.
- **Justification :** portabilité, pas de télémétrie, pas d'appel à un modèle externe, pas de chasse au détecteur.

## D-EPURE-05 · Langue des fichiers
- **Retenu :** SKILL.md et catalogue anglais en anglais, catalogue français en français, déclencheurs bilingues.
- **Écarté :** tout en français.
- **Justification :** portabilité du skill, précision des exemples français.

## D-EPURE-06 · Pas d'objectif d'indétectabilité
- **Retenu :** des signaux, jamais un verdict sur l'auteur ni une promesse face aux détecteurs.
- **Écarté :** viser un score de détecteur.
- **Justification :** les détecteurs divergent entre eux ; les viser dégrade le texte.

## D-EPURE-07 · Hook PostToolUse non bloquant, désactivé par défaut
- **Retenu :** `hook_post_edit.py` renvoie ses constats à Claude par exit 2 ; rien n'est annulé.
- **Écarté :** hook bloquant activé par défaut.
- **Justification :** cohérent avec SDLC M-HOOKS-01 (PostToolUse documenté mais non activé au bootstrap) et M-PROC-06 (activation après rétroaction).

## D-EPURE-08 · Retouche chirurgicale par défaut
- **Retenu :** modifier le plus petit passage qui porte le tic ; phrases sans constat inchangées ; chaque passage modifié rattaché à un identifiant de motif ; architecture signalée, jamais réécrite d'office ; `reformule` et `restructure` sur demande seulement. Contrôle par `diff_spans.py` (alerte au-delà de 15 % de mots touchés ou d'un passage de plus de 25 mots).
- **Écarté :** profondeurs « careful » et « free » de la v1.0.
- **Justification :** demande utilisateur du 10/12/2026 ; mesure : 3 retouches sur un texte de 199 mots = 12 % ; la réécriture de la v1.0 sur le brouillon de test = 82 %.

## D-EPURE-09 · Nom : epure
- **Retenu :** `epure` (/epure) : court, dit l'action (« épurer »). Pas d'accent possible dans un nom de skill.
- **Écarté :** humanizer (nom déjà pris par l'amont), kanso, momos, biffe, argos, tsukkomi.
- **Justification :** appel fréquent, nom court.

## D-EPURE-10 · Un skill, deux catalogues (FR, EN)
- **Retenu :** une commande, langue détectée par passage, forçable par `fr` ou `en`.
- **Écarté :** deux skills `epure-fr` et `epure-en`.
- **Justification :** contrat, scripts et modes communs ; deux skills dériveraient (cas de humanizer et humaniseur-fr) ; documents mixtes traités par passage.

## D-EPURE-11 · Ton d'origine conservé
- **Retenu :** registre, personne et forme d'adresse, types de phrases, attitude et vocabulaire du métier inchangés ; `diff_spans.py` signale une personne ou une forme d'adresse nouvelle, un « ! » ou un « ? » ajouté ; `slop_scan.py` signale tu et vous mélangés.
- **Écarté :** laisser le ton libre lors d'une retouche.
- **Justification :** demande utilisateur ; même principe que devswha/patina (voix et registre conservés par défaut).

## D-EPURE-12 · Correction la plus courte, pas de dithyrambe
- **Retenu :** supprimer avant de remplacer, mot plus court avant reformulation ; correction jamais plus longue que le passage (deux mots de grammaire au plus) ; aucun intensif de compensation ; dithyrambe, effusion et verbiage traités comme motifs (FR-C8, FR-D4, EN-C7, EN-C8).
- **Écarté :** reformulations libres.
- **Justification :** demande utilisateur ; aucun nouveau faux positif sur les 19 templates de calibration.

---

## Alignements SDLC-Sync

## D-SYNC-01 · Alignement SDLC v2.0+SDLC-36 → v2.0+SDLC-37 · 2026-12-11
- **Appliqués :** skills `sdlc-sync` v2.5 et `retrospective` v2.3 (copies du modèle) ; `wrap-up` v2.5 (version et chemin de `08`) ; chemin cible de la remontée 10/12-3 ; marqueurs de version. Origine : `M-ARCH-12` du modèle (sources déplacées dans `modele/templates/` et `modele/skills/`).
- **Ignorés :** anciens chemins cités dans `specs/Sprints/sprint-0-bootstrap.md` — spec close, historique.
- **Laissés :** `wrap-up` (4 déclencheurs locaux, nom du projet Claude.ai) ; `reprise` (commande `ls -t tests/*/`) ; `pre-tool-bash.sh` (durcissements D-HOOK-01 à 09).
- **Réglages locaux :** aucun.
- **Remontées :** 11/12-1 (`sdlc-project-check.sh` écrase `docs/CLAUDE_PROJECT.md`), inscrite dans `docs/REMONTEE_SDLC.md`.
