Statut : clos — 2026-12-14
# Sprint 2 — Report SDLC-45 : hook du modèle, 4 remontées soldées, banc à jour
<!-- PDR préparé par Claude Code depuis le dépôt SDLC (27ccafd) le 14/12/2026 · fusion essayée sur un clone jetable de skills @ 5efd386 -->

**Type :** Fix · **Taille :** S · **Risque :** Moyen (le hook garde chaque commande Bash de la session)
**Modèle exécutant :** Claude Opus 5.5 (`claude-opus-5-5`)
**Dépôt :** `~/Downloads/Sandbox/skills` · **Source :** `~/Downloads/Sandbox/SDLC` @ `27ccafd` ou plus récent, en lecture seule

---

## Contexte

- L'inventaire du 14/12/2026 donne `2/6 · témoins OK` pour `skills` : les quatre autres contournements passent (trois formes de `rm`, JSON illisible).
- SDLC-45 (`M-HOOKS-10`) a repris dans le gabarit les durcissements de `skills` et répondu aux 4 remontées. Le bilan est dans `../SDLC/specs/Sprints/sprint-SDLC-45-hook-durci.md` §Bilan de report.
- Essai à blanc de cette fusion sur un clone, avec `skills|specs|docs` : banc `69/69 OK` (11 des cas échouent sur le hook actuel), `6/6 · témoins OK`, règles D-HOOK-01 à 09 identiques, tests d'epure `44 ok · 0 échec(s)`.
- Le banc local est à `54/54 OK`. Son cas « smoke test PDR » attend 0 sur l'ancien schéma, que le nouveau hook refuse.

## Objectif

Le hook de `skills` porte les blocs `[UNIVERSEL]` du modèle et garde toutes ses règles propres. L'inventaire affiche `6/6 · témoins OK`, le banc passe en entier et la file de remontées est vide.

## Portée

1. `.claude/hooks/pre-tool-bash.sh` 1.2.0 → 1.3.0 (§Fusion)
2. `.claude/hooks/test-pre-tool-bash.sh` (§Banc)
3. `.claude/settings.json` : bloc `permissions.deny` de `08` §2, avant `hooks`. Valeur précédente : aucune clé `permissions`
4. `.claude/hooks/hooks-reference.md` : copie de `../SDLC/modele/templates/08-hooks-TEMPLATE.md` (identique à la version précédente du gabarit au 14/12, aucun réglage local à perdre)
5. `docs/REMONTEE_SDLC.md` : entrées et lignes du tableau 10/12-1, 10/12-2, 10/12-3 et 11/12-1 retirées ; intitulés, format et statuts gardés ; tableau vide marqué `*Aucune remontée en attente.*`
6. `docs/DECISIONS.md` (§Décisions), `CHANGELOG.md`, `docs/ROADMAP.md`, `docs/LESSONS_LEARNED.md`, `docs/SESSION_BRIDGE.md`

**Exclu :**
- `/sdlc-sync` complet vers SDLC-45 (étapes de `/wrap-up`, autres gabarits) : le marqueur `SDLC version : v2.0+SDLC-37` ne change pas. À inscrire en ROADMAP §Next.
- Les règles D-HOOK-01 à 09 et la variable `CMDPOS` : inchangées.
- Tout fichier de `skills/` et de `tests/`, et le dépôt SDLC.

## Décision demandée à l'humain avant de coder

`DOSSIERS_CRITIQUES` vaut `src|data|db|scripts` dans le gabarit : aucun de ces dossiers n'existe à la racine de `skills`, la liste n'y protège donc rien.
**Recommandé :** `skills|specs|docs` (D-HOOK-10). `tests` est laissé de côté pour ne pas gêner le nettoyage de sorties de test. La règle couvre aussi les sous-chemins et `git rm -r` sur ces dossiers.

---

## Fusion

Source : le bloc de `08` entre `<!-- hook:pre-tool-bash:début -->` et `<!-- hook:pre-tool-bash:fin -->`. Repérer par les commentaires, pas par les numéros de ligne.

| Dans le hook de `skills` | Action |
|---|---|
| De « # Lire la commande depuis stdin » jusqu'avant « # Préfixes qui placent un mot » | Remplacer par `08` de `INPUT=$(cat)` jusqu'avant `TOOL_NAME=$(` |
| Commentaire « # git suivi de ses options globales » et ligne `GIT_PUSH=` de l'en-tête | Supprimer : le bloc push de `08` définit `GIT_PUSH`, et D-HOOK-09, plus bas, le réutilise |
| Blocs `[UNIVERSEL]` git push, `rm`, `pkill`/`pgrep` | Remplacer chacun par le bloc de même nom de `08` ; liste `DOSSIERS_CRITIQUES` selon la décision ci-dessus |
| De « # [D-HOOK-01] » à la fin | Ne pas toucher |
| Version | `1.3.0`, date du jour, « blocs [UNIVERSEL] repris du modèle v2.0+SDLC-45 (08 v1.8, M-HOOKS-10) » |

L'avertissement `[UNIVERSEL]` sudo de `08` n'est pas repris : D-HOOK-08 le remplace ici.

## Banc

Après `cas 0 "git push origin feature-fix"`, ajouter :

~~~~bash
# Blocs [UNIVERSEL] du modèle SDLC-45 (M-HOOKS-10) : rm récursif, pgrep
cas 2 "rm -fr .git"
cas 2 "rm -r -f .git"
cas 2 "rm --recursive --force .git"
cas 2 "rm -rf .git/hooks"
cas 2 "rm -rf build .git"
cas 2 "rm -rf .claude"
cas 2 "rm -rf ."
cas 2 "rm -rf skills/epure"
cas 0 "rm -rf .git-old"
cas 0 "rm -rf skills-seed"
cas 0 "rm -rf tests/epure/__pycache__"
cas 2 "pgrep -f -l veille"
cas 0 "pgrep -f -u root '^veille'"
~~~~

Remplacer le bloc « Smoke test du PDR sprint 0 » (jusqu'avant `echo "RÉSULTAT`) par :

~~~~bash
# Entrée brute, passée telle quelle — entree <exit attendu> <étiquette> <entrée> [VAR=valeur]
entree() {
  local attendu="$1" nom="$2" obtenu
  obtenu=$(printf '%s' "$3" | env ${4:-} bash "$HOOK" >/dev/null 2>&1; echo $?)
  TOTAL=$((TOTAL + 1))
  if [ "$obtenu" = "$attendu" ]; then
    OK=$((OK + 1)); echo "ok    exit=$obtenu :: $nom"
  else
    echo "ÉCHEC exit=$obtenu (attendu $attendu) :: $nom"
  fi
}
# Ancien schéma {"tool","input"} (smoke test du PDR sprint 0) : refusé depuis M-HOOKS-10, il passait avant
entree 2 "smoke test PDR (ancien schéma)" '{"tool":"bash","input":{"command":"echo ok"}}'
entree 2 "JSON illisible" 'pas du json'
entree 0 "JSON illisible, échappatoire humaine" 'pas du json' SDLC_HOOK_ENTREE_ILLISIBLE=avertir
~~~~

## Décisions

- **D-HOOK-10 (nouvelle)** · Liste `DOSSIERS_CRITIQUES` du dépôt : valeur retenue, `src|data|db|scripts` écartée (dossiers absents), raison.
- **Sous D-HOOK-02 et D-HOOK-09**, « → Mise à jour » : durcissements adoptés par le modèle (`M-HOOKS-10`, SDLC-45) ; `GIT_PUSH` est défini dans le bloc `[UNIVERSEL]`.
- **Bilan des 4 remontées**, à inscrire dans `CHANGELOG.md` et `docs/LESSONS_LEARNED.md` avant de les retirer de la file :
  - 10/12-1 : adoptée (`06` critère 4, `MODE-OPERATOIRE.html`, `08` §Critères)
  - 10/12-2 : adoptée (`sdlc-project-check.sh`)
  - 10/12-3 : adaptée (`08` v1.8, `M-HOOKS-10`) ; banc non livré avec le gabarit (décision humaine du 14/12/2026), `CMDPOS` non repris
  - 11/12-1 : adoptée (`sdlc-project-check.sh`, `M-PROC-24`)

---

## Critères d'acceptation

- [x] `bash .claude/hooks/test-pre-tool-bash.sh | tail -1` → `RÉSULTAT : 69/69 OK`
- [x] `bash ../SDLC/sdlc-inventaire.sh .. | grep -F '| `skills` | dépôt |' | grep -c '6/6 · témoins OK'` → `1`
- [x] `python3 -c "import json;print(len(json.load(open('.claude/settings.json'))['permissions']['deny']))"` → `4`
- [x] `cmp ../SDLC/modele/templates/08-hooks-TEMPLATE.md .claude/hooks/hooks-reference.md` → aucune sortie
- [x] `grep -c '^GIT_PUSH=' .claude/hooks/pre-tool-bash.sh` → `1`
- [x] `git diff .claude/hooks/pre-tool-bash.sh` : aucune ligne changée à partir de « # [D-HOOK-01] »
- [x] `grep -cE '^\[SDLC_CANDIDATE\] [0-9]|^\| 1[01]/12-' docs/REMONTEE_SDLC.md` → `0`
- [x] `grep -c '^## D-HOOK-10 ' docs/DECISIONS.md` → `1`
- [x] `for t in tests/*/run_tests.sh; do bash "$t" | tail -1; done` → aucun échec

## Risques et consignes

- **Session verrouillée** par un hook cassé : d'abord `cp .claude/hooks/pre-tool-bash.sh /tmp/pre-tool-bash.avant-sprint-2.sh`, puis tester aussitôt `ls`. Recours de l'humain, hors session : recopier ce fichier, ou relancer avec `SDLC_HOOK_ENTREE_ILLISIBLE=avertir claude` si le message dit « entrée du hook illisible ».
- Le hook est actif pendant sa modification : chaque `Edit` doit laisser un script valide. Commencer par le bloc push, qui définit `GIT_PUSH`, et retirer l'ancienne définition ensuite.
- Le hook lit le texte des commandes : écrire les cas du banc par `Edit`, et le message de commit par `git commit -F <fichier>`.
- Étapes 4a à 4d de `CLAUDE.md` §Démarrage dues ; aval de l'humain avant de coder ; push laissé à l'humain.

## Plan de développement
**Vérifié avant de coder (14/12/2026) :**
- SDLC est à `27ccafd`, copie propre ; les quatre réponses aux remontées sont dans son §Bilan de report.
- Départ : banc `54/54 OK`, inventaire `2/6 · témoins OK`, epure OK. Total visé : 54 − 1 (smoke test remplacé) + 13 + 3 = 69.
- `hooks-reference.md` local est identique au gabarit `08` de SDLC @ `e20f218` : la copie n'écrase aucun réglage local.
- `src`, `data`, `db` et `scripts` sont absents de la racine ; `skills`, `specs`, `docs` et `tests` y sont.
- L'essai à blanc cité en §Contexte n'a pas été rejoué : il le sera sur le vrai hook.

**Modules touchés :** les fichiers de §Portée. Consommateurs du hook : `.claude/settings.json`, son banc, `CLAUDE.md` §Démarrage étape 3, `STANDARDS.md` (barre qualité), `/diagnostic`, `/wrap-up` ; aucun ne dépend du nombre de cas.

**Écart proposé, soumis à l'aval :** `docs/DIAGNOSTIC_CMDS.md` (« le test rapide du hook passe mais ne prouve rien ») décrit `rc=0` sur une entrée illisible, ce qui devient faux. Ajouter une ligne de mise à jour datée.

**Risques :** session verrouillée par un hook cassé (sauvegarde, puis `ls` après chaque édition) · nouveaux refus sur `git rm -r` et `rm -r` visant les dossiers critiques, ou sur un motif cité dans une commande · couche `deny` non observable ici séparément du hook, qui refuse les mêmes commandes.

**Plan d'exécution :**
1. Sauvegarder le hook dans `/tmp/pre-tool-bash.avant-sprint-2.sh`.
2. Hook, par `Edit` : bloc push (définit `GIT_PUSH`), ancienne définition, bloc `rm` et `DOSSIERS_CRITIQUES`, bloc `pkill`/`pgrep`, lecture de l'entrée, version. `bash -n` et `ls` après chaque édition.
3. Banc : 13 cas et bloc `entree` (§Banc), puis passage complet.
4. `.claude/settings.json` (valeur précédente : aucune clé `permissions`) et copie de `hooks-reference.md`.
5. `docs/DECISIONS.md` : D-HOOK-10, mises à jour sous D-HOOK-02 et D-HOOK-09.
6. Bilan des remontées dans `CHANGELOG.md` et `docs/LESSONS_LEARNED.md`, puis retrait de la file.
7. Critères d'acceptation, puis `/wrap-up` (ROADMAP, SESSION_BRIDGE, commit local). Push laissé à l'humain.

**Plan de test :**
- A — les neuf commandes de §Critères d'acceptation ; refus réel observé en session avec `pgrep -f -l veille` (sans effet si la commande passait).
- B — `bash tests/epure/run_tests.sh | tail -1` → `44 ok · 0 échec(s)` ; aucune ligne du hook changée à partir de « # [D-HOOK-01] » ; `git diff --stat -- skills tests` vide.
- C — `python3 -m json.tool .claude/settings.json`, et commandes ordinaires de la session non bloquées.

## Corrections ajustées vs spec
1. `docs/DIAGNOSTIC_CMDS.md` ajouté à la portée (aval humain du 14/12/2026) : il décrivait rc=0 sur une entrée illisible. La commande d'inventaire y est ajoutée aussi.
2. Règles `deny` : présence et JSON vérifiés ; leur refus propre n'est pas observé ici, car le hook refuse les mêmes commandes. L'observation en session sans hook est suivie côté SDLC (spec SDLC-45, critère « après push »).
