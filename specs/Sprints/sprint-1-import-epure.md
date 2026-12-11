Statut : clos — 2026-12-11
# Sprint 1 — Importer epure 1.2.0 et rendre le dépôt installable
<!-- PDR rédigé dans le projet Claude.ai « SDLC » le 10/12/2026 · gabarit 04-sprint-PDR-TEMPLATE v2.8 · dépôt cible : laurentGELY/skills -->

**Type :** Feature
**Taille :** S
**Surface :** `skills/epure/`, `tests/epure/`, `.claude-plugin/marketplace.json`, `README.md`, `docs/DECISIONS.md`, `CHANGELOG.md`
**Risque :** Faible — contenu déjà testé (44 tests verts sur epure 1.2.0) ; seule inconnue : le format exact du manifeste de marketplace
**Modèle exécutant :** claude-opus-5-5 (session d'exécution du 2026-12-10 ; rédaction : claude-opus-5-5)

---

## Contexte

Le dépôt `skills` accueille les skills autonomes : des outils utilisables dans n'importe quel dépôt, sans structure SDLC. Décision côté modèle : M-ARCH-12 (proposée, à inscrire par le sprint SDLC-37). Le premier skill, `epure` (retouches chirurgicales anti-« AI slop » en français et en anglais, documents et revue UI), existe en version 1.2.0 dans `skills-seed.zip`, avec sa suite de tests et ses 12 décisions de conception. Le dépôt sort du Sprint 0 (bootstrap SDLC standard) sans aucun skill à distribuer.

---

## Objectif

`bash tests/epure/run_tests.sh` affiche « 44 ok · 0 échec(s) », et le dépôt s'installe de deux façons documentées : par la marketplace Claude Code et par copie de `skills/epure/`.

---

## Comportement actuel → cible

| # | Actuel | Cible |
|---|---|---|
| a | Dépôt bootstrappé (Sprint 0), aucun skill distribué | `skills/epure/` = contenu de `skills-seed.zip`, inchangé |
| b | Aucun test | `tests/epure/run_tests.sh` + 15 fichiers de `tests/epure/fixtures/` ; 44 cas verts |
| c | Aucun moyen d'installation | `.claude-plugin/marketplace.json` liste un seul plugin, `epure`, pointant `skills/epure` ; README avec les deux modes d'installation |
| d | `docs/DECISIONS.md` vide | `D-ARCH-01` (organisation du dépôt) + `D-EPURE-01` à `D-EPURE-12` (reprises de `seed/decisions-epure.md`) ; préfixe `D-EPURE` ajouté au tableau des conventions |
| e | Aucune version publiée | Tag git `epure-1.2.0` sur le commit de fin de sprint |

---

## Portée

**Inclus :**
- a à e ci-dessus.
- `skills/epure/CHANGELOG.md` avec trois entrées : 1.0.0 (« humanizer » : texte FR/EN, documents, revue UI, 7 scripts), 1.1.0 (renommage en epure, retouche chirurgicale, `diff_spans.py`, motifs avoid-ai-writing et avoid-ai-writing-fr), 1.2.0 (ton d'origine, correction la plus courte, dithyrambe et verbiage, apports de devswha/patina).
- Une ligne `CHANGELOG.md` du dépôt pour le sprint.

**Exclu (explicitement) :**
- Toute modification du contenu de `skills/epure/` autre que l'ajout de son `CHANGELOG.md` : un défaut trouvé devient une entrée `docs/REMONTEE_SDLC.md` ou un sprint suivant, pas un correctif dans ce sprint.
- Le skill `test-hook` (candidat, sprint suivant).
- Le catalogue des skills autonomes côté SDLC (`modele/catalogue-skills.md`, sprint SDLC-38).
- La publication sur un registre public (skills.sh, MCP Market).
- Le hook PostToolUse d'epure dans ce dépôt : il reste désactivé (D-EPURE-07).

---

## Option retenue — alternatives écartées

**Retenue :** un dossier par skill sous `skills/`, distribué par une marketplace Claude Code à la racine (`.claude-plugin/marketplace.json`) dont chaque plugin pointe son dossier ; installation alternative par copie du dossier dans `~/.claude/skills/` ou `.claude/skills/`. `.claude/skills/` du dépôt reste réservé à sa propre gouvernance SDLC (wrap-up, retrospective…) et n'apparaît jamais dans le manifeste.

**Écartées :**
- Un dossier `plugins/epure/` avec son propre `plugin.json` — double l'arborescence pour un seul skill ; à reconsidérer si un plugin doit regrouper plusieurs skills.
- Tests dans `skills/epure/tests/` — ils seraient copiés chez chaque utilisateur avec le skill ; ils restent à la racine (`tests/epure/`).

**Sacrifices délibérés :** pas de version dans le nom du dossier ; la version vit dans le frontmatter (`metadata.version`), le CHANGELOG du skill et le tag git.

---

## Contraintes techniques / produit

- Python 3 standard pour les tests ; `pdftotext` ou `pypdf` facultatifs (le cas PDF est sauté sinon, signalé « saut »).
- Le contenu de `skills/epure/` doit être octet pour octet celui de l'archive : vérification par `diff -r`.
- Règle d'autonomie : aucun fichier de `skills/epure/scripts/` ni `skills/epure/SKILL.md` ne cite un fichier SDLC.

**Interdit :**
- Modifier un fichier de `skills/epure/` hors ajout de `CHANGELOG.md`.
- Lister `.claude/skills/*` dans `marketplace.json`.
- Écrire le manifeste de marketplace de mémoire : son format est vérifié d'abord (voir Handoff, Données à collecter).

---

## Dépendances

**Inputs requis :**
- [x] Dépôt `laurentGELY/skills` créé sur GitHub, cloné localement, Sprint 0 clos (bootstrap par `sdlc-init.sh` selon `06-PDR-bootstrap.md` du dépôt SDLC : `CLAUDE.md`, `STANDARDS.md`, `docs/`, `.claude/` présents)
- [x] `skills-seed.zip` (fourni le 10/12/2026) déposé à la racine du clone, non versionné
- [x] Python 3 disponible (`python3 --version`)

**Outputs produits :**
- [x] `skills/epure/` 1.2.0 et tag `epure-1.2.0` — référencés par le catalogue SDLC (sprint SDLC-38)
- [x] `tests/epure/run_tests.sh` — test de non-régression de toute version future d'epure
- [x] `D-ARCH-01` : organisation du dépôt et règle d'autonomie

**Règle :** avant de démarrer, vérifier que tous les inputs requis cochés existent et sont dans l'état attendu.
Si un input manque ou a changé → signaler comme BLOQUANT avant toute analyse.

---

## Critères d'acceptation

- [x] `bash tests/epure/run_tests.sh` → dernière ligne `Total : 44 ok · 0 échec(s) · 0 saut(s)` (ou `43 ok · 0 échec(s) · 1 saut(s)` si ni `pdftotext` ni `pypdf`), exit 0
- [x] `diff -r <(dossier epure extrait de l'archive) skills/epure` → seule différence : `Only in skills/epure: CHANGELOG.md`
- [x] `grep -rIl -E "ROADMAP\.md|STANDARDS\.md|sprint-memory|REMONTEE_SDLC|LESSONS_LEARNED|CLAUDE_PROJECT" skills/epure/scripts skills/epure/SKILL.md` → aucune sortie
- [x] `python3 -c "import json; m=json.load(open('.claude-plugin/marketplace.json')); p=m['plugins']; assert len(p)==1 and p[0]['name']=='epure', p; print('ok')"` → `ok`
- [x] `grep -c "\.claude/skills" .claude-plugin/marketplace.json` → `0`
- [x] Installation par copie vérifiée dans un HOME jetable : `H=$(mktemp -d) && mkdir -p $H/.claude/skills && cp -r skills/epure $H/.claude/skills/ && head -3 $H/.claude/skills/epure/SKILL.md` → ligne `name: epure` ; `rm -rf $H`
- [x] Installation par marketplace vérifiée selon la commande de validation trouvée en « Données à collecter » ; résultat collé dans le spec ; si aucune commande de validation n'existe, le constater et noter l'installation manuelle à faire par l'humain
- [x] `README.md` contient : une phrase sur la nature du dépôt (skills autonomes, aucun ne lit de fichier SDLC), le catalogue (une ligne par skill : nom, rôle, version), les deux modes d'installation avec les commandes exactes, la commande d'invocation réelle après installation par plugin (résultat de la vérification `[HYPOTHÈSE]` ci-dessous), le lancement des tests
- [x] `grep -c "^## D-EPURE-" docs/DECISIONS.md` → `12` ; `grep -c "^## D-ARCH-01" docs/DECISIONS.md` → `1`
- [x] `git tag --list epure-1.2.0` → `epure-1.2.0` (posé sur le commit de wrap-up, vérifié juste après)
- [x] Tests niveau A : `bash tests/epure/run_tests.sh`
- [x] CHANGELOG mis à jour

---

## Pas de placeholders

`grep -En "TBD|à implémenter plus tard|gestion d'erreur appropriée|cas limites appropriés|similaire à la tâche" specs/Sprints/sprint-1-import-epure.md` → seule la ligne de ce paragraphe correspond.

---

## Risques

- **Format du manifeste de marketplace** : probabilité moyenne · le vérifier dans la documentation officielle Claude Code avant d'écrire (Données à collecter) ; ne rien inventer.
- **Nom d'invocation après installation par plugin** : probabilité moyenne qu'il soit préfixé (`/epure:epure` au lieu de `/epure`) · le vérifier ; le README donne la forme réelle et recommande la copie pour l'appel court si besoin.
- **`npx skills add` liste aussi `.claude/skills/` (gouvernance du dépôt)** : probabilité faible à moyenne · le README désigne la marketplace et la copie comme modes officiels ; le comportement de `npx skills` est noté `[HYPOTHÈSE]` non vérifiée si l'outil n'est pas disponible.

---
<!-- FIN PRD — La section Handoff est complétée par Claude Code en début de session -->

## Handoff Claude Code

> Ce PDR ne remplace pas `CLAUDE.md §Démarrage` — les 4 étapes (4a créer le
> fichier spec · 4b initialiser la mémoire sprint · 4c charger les fichiers ·
> 4d écrire le §Plan de développement) restent dues même si ce Handoff n'en
> détaille qu'une partie ci-dessous.

**Fichiers — chargement immédiat :**
- `CLAUDE.md`, `STANDARDS.md`, `docs/DECISIONS.md`, `README.md`
- `seed/decisions-epure.md` et `tests/epure/run_tests.sh` (après extraction de l'archive dans un répertoire temporaire)

**Fichiers — chargement différé :**
- `skills/epure/SKILL.md` : lire seulement l'en-tête (frontmatter, section « Calling it ») pour le README ; le reste du skill n'est pas modifié

**Données à collecter avant de coder :**
- `[HYPOTHÈSE]` Format de `.claude-plugin/marketplace.json` : champs obligatoires (`name`, `owner`, `plugins`), et forme d'un plugin qui pointe un dossier de skill sans `plugin.json` propre (champs `source`, `strict`, `skills` ?). Source : documentation officielle Claude Code (plugins, marketplaces) ; citer l'URL et la date dans le spec. Si la forme « dossier de skill sans plugin.json » n'est pas prévue, HALT et proposer l'alternative écartée (`plugins/epure/`).
- `[HYPOTHÈSE]` Existence d'une commande de validation de marketplace (ex. `claude plugin validate`) ; sinon, procédure d'installation locale (`/plugin marketplace add ./`) à faire par l'humain.
- `[HYPOTHÈSE]` Nom d'invocation d'un skill installé par plugin (avec ou sans préfixe du plugin).

**Instructions spécifiques :**
- Extraction : `T=$(mktemp -d) && unzip -q skills-seed.zip -d $T && ls $T` → `skills/ tests/ seed/`. Copier `$T/skills/epure` vers `skills/epure`, `$T/tests/epure` vers `tests/epure`. `seed/decisions-epure.md` sert de source aux entrées `D-EPURE-*` et n'est pas versionné tel quel.
- Ajouter `skills-seed.zip` au `.gitignore` le temps du sprint, ou le supprimer après extraction.
- `D-ARCH-01` reprend l'option retenue ci-dessus : un dossier par skill sous `skills/`, distribution par marketplace + copie, `.claude/skills/` réservé à la gouvernance, règle d'autonomie (un skill qui se met à lire un fichier SDLC sort de ce dépôt et devient un skill du modèle dans SDLC).
- Toute anomalie trouvée dans epure : entrée dans `docs/REMONTEE_SDLC.md` (nature « skill autonome »), pas de correctif.
- *Sous-agent* (`M-PROC-33`) : modèle choisi selon la nature de la tâche déléguée, pas sa taille — mécanique → modèle réduit ; jugement → modèle standard ; jamais un modèle plus capable que celui de la session courante sans aval explicite.

**Grep de vérification préalable :**
```bash
ls CLAUDE.md STANDARDS.md docs/DECISIONS.md docs/REMONTEE_SDLC.md .claude/skills/wrap-up/SKILL.md
ls -l skills-seed.zip
unzip -l skills-seed.zip | tail -1
python3 --version
command -v pdftotext; python3 -c "import pypdf" && echo pypdf
```

**Init mémoire sprint :**
```bash
echo "# Sprint 1 — import-epure · $(date +%Y-%m-%d)" > .claude/sprint-memory.md
echo "# Spec : specs/Sprints/sprint-1-import-epure.md" >> .claude/sprint-memory.md
```
*(Exécuter en étape 4b du démarrage, après création du fichier spec.)*

---

## Plan de développement
*(produit par Claude Code le 2026-12-10, étape 4d, avant tout code)*

**Dépendances vérifiées :**
- [x] Sprint 0 clos — état : présent (`git log` : `f410e3e docs(sprint-0): wrap-up bootstrap SDLC` ; `CLAUDE.md`, `STANDARDS.md`, `docs/DECISIONS.md`, `docs/REMONTEE_SDLC.md`, `.claude/skills/wrap-up/SKILL.md` présents)
- [x] `skills-seed.zip` — état : présent, 131 449 octets, 41 entrées (`unzip -l | tail -1`), non versionné (`git status` : `??`)
- [x] Python 3 — état : présent, 3.14.4 · `pdftotext` présent (`/usr/bin/pdftotext`) · `pypdf` et `docx` absents
- [x] `README.md` — état : absent à la racine (lecture en 4c : `No such file or directory`) → créé par ce sprint
- [x] Contenu de l'archive conforme au Handoff : `seed/ skills/ tests/` ; 15 fichiers dans `tests/epure/fixtures/` (`ls | wc -l`)
- [x] Baseline sur la copie extraite : `bash tests/epure/run_tests.sh skills/epure` → `Total : 44 ok · 0 échec(s) · 0 saut(s)`, exit 0
- [x] Autonomie sur la copie extraite : grep du critère 3 → aucune sortie (rc=1)

**Données collectées (documentation officielle, consultée le 2026-12-10) :**
- Format du manifeste — <https://code.claude.com/docs/en/plugins/marketplace-reference> et <https://code.claude.com/docs/en/plugin-marketplaces> : champs obligatoires `name`, `owner` (objet, `name` obligatoire, `email`/`url` facultatifs), `plugins` ; entrée de plugin : `name` et `source` obligatoires, `description`, `version`… facultatifs ; source relative « must start with `./` », résolue depuis le dossier qui contient `.claude-plugin/`.
- Dossier de skill sans `plugin.json` — <https://code.claude.com/docs/en/plugins-reference> : manifeste facultatif ; « No `plugin.json`: the entry is the manifest, regardless of the `strict` field » ; « A plugin with `SKILL.md` at its root, no `skills/`, and no `skills` key loads as a single skill. » → forme prévue, pas de HALT ; `strict` et `skills` inutiles.
- Validation — même page et <https://code.claude.com/docs/en/plugins/cli-reference> : `claude plugin validate <path> [--strict] [--json]`, exit 0 succès / 1 échec ; vérifie syntaxe, champs obligatoires, règles de nommage, `..` dans les sources. Limite citée : un dossier source manquant passe la validation et n'échoue qu'à l'installation. CLI présente en local : `claude` 2.1.341, `claude plugin validate --help` répond.
- Invocation — <https://code.claude.com/docs/en/skills> : skill de plugin « as `/plugin-name:skill-name` » → `/epure:epure`. La page indique aussi (passage résumé, non lu mot à mot) que `/epure` seul marche si aucune autre commande ne porte ce nom : **hypothèse**, à confirmer par l'humain après installation.
- Noms — marketplace-reference : préfixes réservés `claude-`, `anthropic-`… ; noms réservés dont `skills-dir`, `agent-skills` (pas `skills`). Le nom retenu est confirmé par `claude plugin validate`.
- `npx skills add` : non vérifiable (Node interdit, D-HOOK-03 bloque npm/npx/yarn) → reste `[HYPOTHÈSE]` dans le README.

**Modules touchés :**
- Créés : `skills/epure/` (copie de l'archive + `CHANGELOG.md`), `tests/epure/` (copie), `.claude-plugin/marketplace.json`, `README.md`
- Modifiés : `docs/DECISIONS.md` (convention `D-EPURE` + `D-ARCH-01` + `D-EPURE-01..12`), `CHANGELOG.md`, `.gitignore` (ajout `skills-seed.zip` ; valeur précédente : 5 lignes `.env`, `.claude/sprint-memory.md`, `.claude/reprise.md`, `.claude/settings.local.json`)
- Hors surface du PDR, soumis à aval : `specs/SPEC.md` §2/§4 (l'hypothèse « emplacement des skills » et « schéma à confirmer » est levée ; `CLAUDE.md` impose la correction de la SPEC dans le même commit)
- Aucun module partagé (§Modules partagés de STANDARDS vide).

**Risques identifiés :**
- Format de sortie de `run_tests.sh` (`ok`/`ÉCHEC`/`saut`, `Total : …`) différent de celui de STANDARDS §Observabilité (`SKIP <cas> — …`, `RÉSULTAT : N/M OK`). Le test ne peut pas changer dans ce sprint (critère 1 attend `Total :`) → écart noté ici, alignement de STANDARDS proposé au wrap-up.
- `skills/epure/references/documents.md` cite « SDLC templates » et des identifiants (`M-PROC-12`, `D-HOOK-03`) comme exemples de motifs : hors périmètre du grep d'autonomie (scripts + SKILL.md), et ce n'est pas une lecture de fichier SDLC → pas de remontée.
- D-HOOK-06 avertit sur l'écriture Bash de `marketplace.json` → fichier écrit avec l'outil Write.
- Dates des versions 1.0.0 et 1.1.0 inconnues → le `CHANGELOG.md` du skill ne date que ce qui est sourcé (pas de date inventée).

**Plan d'exécution :**
1. `.gitignore` : ajouter `skills-seed.zip` (suppression de l'archive au wrap-up, une fois le `diff -r` final passé).
2. Copier `$T/skills/epure` → `skills/epure` et `$T/tests/epure` → `tests/epure` (`cp -a`) ; `diff -r` immédiat.
3. Écrire `skills/epure/CHANGELOG.md` (1.0.0, 1.1.0, 1.2.0, contenu du §Portée).
4. Écrire `.claude-plugin/marketplace.json` : `name: "skills"`, `owner: {"name": "laurentGELY"}`, `description`, un plugin `{"name": "epure", "source": "./skills/epure", "description": …}` ; `claude plugin validate . --strict`.
5. Vérifier l'installation par marketplace dans un HOME jetable (`HOME=$H claude plugin marketplace add ./ && HOME=$H claude plugin install epure@skills && HOME=$H claude plugin list`), source locale uniquement ; coller la sortie ici. Si la CLI exige une authentification ou un accès réseau → arrêt, installation laissée à l'humain.
6. `docs/DECISIONS.md` : ligne `D-EPURE` au tableau, section `D-ARCH-01`, puis `D-EPURE-01..12` repris de `seed/decisions-epure.md`.
7. `README.md` : nature du dépôt, catalogue, deux installations (commandes exactes), invocation `/epure:epure` (et `/epure` après copie), tests.
8. `specs/SPEC.md` §2/§4 corrigés (si aval).
9. `CHANGELOG.md` du dépôt : entrée Sprint 1.
10. Tests A/B, puis `/wrap-up` (commit, tag local `epure-1.2.0`).

**Plan de test :**
- A — Ciblé : `bash tests/epure/run_tests.sh` → `Total : 44 ok · 0 échec(s) · 0 saut(s)`, exit 0 (pdftotext présent)
- A — Manifeste : `claude plugin validate . --strict` → `Validation passed`, exit 0 ; `python3 -c` du critère 4 → `ok` ; `grep -c "\.claude/skills" .claude-plugin/marketplace.json` → `0`
- A — Copie : commande du critère 6 → `name: epure`
- B — Non-régression : `diff -r $T/skills/epure skills/epure` → seule ligne `Only in skills/epure: CHANGELOG.md` ; `diff -r $T/tests/epure tests/epure` → rien ; grep d'autonomie → aucune sortie ; banc du hook → `RÉSULTAT : 54/54 OK` inchangé
- C — Intégration : installation marketplace en HOME jetable (étape 5)
- Comptages : `grep -c "^## D-EPURE-" docs/DECISIONS.md` → `12` ; `grep -c "^## D-ARCH-01" docs/DECISIONS.md` → `1` ; grep de placeholders → seule la ligne du §Pas de placeholders

---

## Corrections ajustées vs spec
*(complété au wrap-up le 2026-12-11)*

**Résultat de l'installation par marketplace (critère 7)** — commande de validation trouvée : `claude plugin validate`.
```
$ claude plugin validate . --strict
✔ Validation passed                                   (exit 0)
# HOME jetable, source locale :
$ claude plugin marketplace add ./      → ✔ Successfully added marketplace: skills
$ claude plugin install epure@skills    → ✔ Successfully installed plugin: epure@skills (scope: user)
$ claude plugin details epure@skills    → Component inventory · Skills (1) epure
# cache : CHANGELOG.md NOTICE.md SKILL.md references/ scripts/ (dossier skills/epure seul)
```
Refus observé : copie du manifeste sans `owner` et de source `../escape` → 3 erreurs, `✘ Validation failed`, exit 1. Configuration réelle de l'utilisateur inchangée (`~/.claude/settings.json` sans `extraKnownMarketplaces`).

**Écarts :**
1. `specs/SPEC.md` corrigé hors surface du PDR : §2 et §4 sur aval humain (CLAUDE.md impose la correction de la SPEC dans le même commit) ; §3 en plus, chemin réel `epure/scripts/ui_probe.js`.
2. `__pycache__/` ajouté au `.gitignore` : le test de référence lancé dans la copie extraite y avait créé `scripts/__pycache__`, recopié par `cp -a` ; retiré, puis `diff -r` refait sur une extraction neuve → seule ligne `Only in skills/epure: CHANGELOG.md`.
3. Entrée du manifeste sans `version` : la version reste au frontmatter, au `CHANGELOG.md` du skill et au tag ; Claude Code affiche alors le SHA du commit (`Version: f410e3e9b6c5` à l'installation jetable).
4. `skills/epure/CHANGELOG.md` en anglais (langue des fichiers distribués, D-EPURE-05) et sans date pour 1.0.0 et 1.1.0 (dates inconnues, rien d'inventé).
5. Invocation : `/epure:epure` après installation par plugin (doc officielle). La forme courte `/epure` n'est pas vérifiée (passage de la doc lu en résumé) → action pour l'humain dans `.claude/reprise.md` §Échéances.
   → Vérifié le 2026-12-11 par l'humain (`/plugin marketplace add laurentGELY/skills`, `/plugin install epure@skills` → « Installed epure ») : seul `/epure:epure` apparaît, pas `/epure`. README corrigé (commit `docs(readme)`), échéance retirée de la reprise.
6. QB-2 de STANDARDS signale 7 faux positifs (imports entre scripts voisins d'epure) et QB-1/§Observabilité attendent un format de sortie que `run_tests.sh` n'a pas → ROADMAP §Next, sans retouche d'epure ni du test.
