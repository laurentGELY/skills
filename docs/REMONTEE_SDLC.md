<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# REMONTEE_SDLC — remontées vers le modèle SDLC

File unique des `[SDLC_CANDIDATE]` (M-PROC-61). Alimentée par /wrap-up (Étape 2), traitée par
/retrospective (Étape 4). L'entrée LESSONS_LEARNED n'en garde qu'un renvoi.

---

## Entrées

Format : `[SDLC_CANDIDATE] JJ/MM-N — titre`, puis 2 à 4 lignes : constat (avec preuve : commit,
fichier, incident) · fichier cible du modèle · nature (règle, contrôle, procédure) · proposition.

[SDLC_CANDIDATE] 10/12-1 — Smoke test du hook au mauvais schéma JSON
Constat : critère 4 de `06-PDR-bootstrap.md` et Étape 3 de `MODE-OPERATOIRE.html` envoient `{"tool","input"}` ;
le hook lit `tool_name`/`tool_input` → commande vide, exit 0 trivial (spec sprint 0, §Corrections ajustées 2).
Cible : `06-PDR-bootstrap.md`, `docs/MODE-OPERATOIRE.html` · nature : contrôle · proposition : schéma réel +
un cas qui doit être bloqué (exit 2), sinon le test ne prouve rien.

[SDLC_CANDIDATE] 10/12-2 — `sdlc-project-check.sh` crée `doc/` au lieu de `docs/`
Constat : `sdlc-project-check.sh:55` fait `mkdir -p doc` puis écrit `docs/CLAUDE_PROJECT.md` → dossier `doc/`
vide parasite (observé au sprint 0, supprimé). Cible : `sdlc-project-check.sh` · nature : procédure ·
proposition : `mkdir -p docs`.

[SDLC_CANDIDATE] 10/12-3 — Gabarit du hook : test venv inopérant, règles universelles contournables, entrée illisible laissée passer
Constat (banc du sprint 0, commit du wrap-up) : bloc venv sur `$VIRTUAL_ENV` = environnement du hook → venv légitime
bloqué ; contournements observés exit 0 : `git -C . push --force`, `git push -fu`, continuation `\`, `rm -fr .git`,
`rm -r -f .git`, `rm -rf .claude`, `pgrep -f -l x` ; faux blocage `rm -rf src-old` ; JSON illisible → exit 0 silencieux.
Cible : `modele/templates/08-hooks-TEMPLATE.md` §1 · nature : contrôle · proposition : reprendre les durcissements locaux
(`GIT_PUSH`, `CMDPOS`, recollage `\`) et livrer un banc de test au schéma réel avec le gabarit.

[SDLC_CANDIDATE] 11/12-1 — `sdlc-project-check.sh` écrase un `docs/CLAUDE_PROJECT.md` existant
Constat : `sdlc-project-check.sh:56` (`cat > "$TARGET"`) réécrit le fichier sans condition après avoir affiché le
delta → description validée et tables perdues si on suit l'étape D4 de `/sdlc-sync` (lu au sync SDLC-37, script lancé
sur une copie jetable). Cible : `sdlc-project-check.sh` · nature : procédure · proposition : ne générer le fichier que
s'il est absent ; sinon, afficher le delta seulement.

## Remontées en attente

| ID | Titre | Fichier cible | Depuis (sprint) | Statut |
|----|-------|---------------|-----------------|--------|
| 10/12-1 | Smoke test du hook au mauvais schéma | `06-PDR-bootstrap.md`, `MODE-OPERATOIRE.html` | 0 | report à confirmer |
| 10/12-2 | `mkdir -p doc` dans sdlc-project-check | `sdlc-project-check.sh` | 0 | report à confirmer |
| 10/12-3 | Gabarit hook : venv, contournements, entrée illisible | `modele/templates/08-hooks-TEMPLATE.md` | 0 | report à confirmer |
| 11/12-1 | `sdlc-project-check.sh` écrase CLAUDE_PROJECT existant | `sdlc-project-check.sh` | hors sprint (sync SDLC-37) | à reporter |

Statuts : à reporter · report à confirmer · non tranché localement. Une remontée traitée (bilan de
report reçu : adoptée, adaptée, rejetée) est retirée de ce tableau à la rétro.

## Décisions demandées au projet SDLC

*Vide au bootstrap.*
