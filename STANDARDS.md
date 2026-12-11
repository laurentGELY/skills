# STANDARDS.md — skills · v1.0
<!-- Template SDLC v2.5 · adapté au dépôt skills au sprint 0 (2026-12-10) -->
<!-- SDLC version : v2.0+SDLC-37 · aligné le 11/12/2026 -->
<!-- Absence de ce marqueur = projet antérieur au modèle SDLC générique · voir sdlc-init.sh et docs/MODE-OPERATOIRE.html -->

> Référence technique permanente du dépôt.
> Complémentaire à `CLAUDE.md` — ne contient pas de workflow de sprint.
> Mettre à jour dans le même commit que tout changement architectural.

---

## Definition of Done

### Livrable
- Critères d'acceptation de la spec : passés ou N/A justifié
- Aucun fichier hors portée dans le diff (`git diff --stat`)
- Tests exécutés et passés, ou N/A justifié (niveau A systématique, B si module partagé touché, C si risque élevé)
- CHANGELOG, DECISIONS.md, STANDARDS.md mis à jour si impactés
- Tout filet de sécurité ajouté ou modifié (hook, garde, test bloquant) a été déclenché pour de vrai et son refus observé (forme DoD de `M-ARCH-10` du modèle SDLC)

### Clôture
- `/wrap-up` terminé (Lessons Learned + CHANGELOG + ROADMAP + commit)
- Commit conforme : `type(module): résumé court` + liste de changements + résultat tests
- Reminder sync fichiers projet Claude.ai déclenché

---

## Types de sprint

| Type | Description | Output attendu |
|------|-------------|----------------|
| **Feature** | Nouvelle fonctionnalité | Code + tests + doc |
| **Fix** | Correction de bug ou régression | Code corrigé + test non-régression |
| **Tuning** | Seuils, prompts, paramètres | Mesure avant/après + décision DECISIONS.md |
| **Doc** | Documentation, process, SDLC | Fichiers doc mis à jour, zéro code |
| **Revue** | Audit, backlog — lecture et recommandations sans modification du livrable audité | Recommandations étiquetées (ex: IMPORTER/REJETER) + `/wrap-up`, zéro fichier de gouvernance modifié |
| **Spike** | Investigation bornée dans le temps | Décision dans DECISIONS.md (pas du code) |
| **Dette** | Remboursement dette technique | Code nettoyé + test de non-régression |
| **SDLC-Sync** | Alignement sur une version plus récente du modèle SDLC | Marqueur de version à jour + D-SYNC-XX dans DECISIONS.md |

**Revue vs Spike :** une Revue audite un livrable existant et produit des recommandations
sur celui-ci (le livrable audité n'est jamais modifié dans le même sprint) ; un Spike
investigue une question ouverte et produit une décision sur la suite à donner (rien
n'est audité, aucun livrable n'existe encore sur le sujet investigué).

**Spike :** output = décision documentée, jamais du code partiel. Durée bornée définie dans la spec.

**SDLC-Sync :** output = gouvernance alignée sur la version SDLC courante. Tests : N/A (zéro code métier). Exécuter via le skill `/sdlc-sync` dans Claude Code. Voir `docs/MODE-OPERATOIRE.html` §Mettre à jour un projet existant.

---

## Niveaux de test

| Niveau | Quand obligatoire | Forme | Critère OK |
|--------|------------------|-------|------------|
| **A — Ciblé** | Systématique | Commande exacte sur le module modifié | Résultat attendu, zéro erreur |
| **B — Non-régression** | Module partagé touché | Vérification des consommateurs | Comportement identique à avant |
| **C — Intégration** | Risque élevé, changement architectural | Run complet du système | Output valide de bout en bout, et preuve qu'il n'écrit ni ne consomme rien à l'extérieur (messagerie, API, état distant) — sinon passer par un harnais qui remplace la collecte |

**Anti-faux-positif niveau A sur pipeline :** un test A est invalide si le corpus d'entrée contient zéro items traités — vérifier le compteur de sortie, pas seulement exit 0. Définir la condition dans `**Volumétrie minimum :**` du PDR sprint si applicable.

**Tests d'un skill :** `bash tests/<skill>/run_tests.sh`, un par skill distribué, en bash, sans
dépendance optionnelle obligatoire (un cas qui exige pdftotext, pypdf ou python-docx se déclare
`SKIP <cas> — <dépendance> absente` et ne compte pas comme réussi).

**Fixtures — entrées de référence :** `tests/*/fixtures/` ne change qu'avec une décision `D-…` dans
`docs/DECISIONS.md` **et** la mise à jour, dans le même commit, des seuils du test correspondant.
Modifier une fixture pour faire passer un test est interdit (règle de STANDARDS, pas un hook — D-HOOK-04).

---

## Modules partagés

<!-- [→ REMPLIR au fur et à mesure — vide au bootstrap] -->
> Lister ici tout module importé par ≥ 2 autres modules.
> Mettre à jour dans le même commit qu'un ajout/suppression/renommage de module.

| Module | Rôle | Importé par |
|--------|------|-------------|
| — | — | — |

**Règle :** toute modification d'un module partagé → niveau B obligatoire + mise à jour de cette table dans le même commit.

---

## Barre qualité

**Règle :** une dimension avec un chiffre et sans commande dans la colonne « Vérifié
par » est une aspiration, pas une contrainte (`INV-1`). Affaiblir un seuil ou le
plancher ci-dessous (seuil baissé, suppression ajoutée, test retiré) pour faire passer
un changement passe par la table d'exceptions,
jamais par une modification silencieuse de cette section.

### Seuils — à compléter au bootstrap · zéro placeholder avant le commit initial

| Dimension | Règle | Vérifié par | S'exécute à |
|-----------|-------|-------------|-------------|
| Tests des skills | Chaque skill distribué a un `tests/<skill>/run_tests.sh` qui sort en 0 avec `RÉSULTAT : N/N OK` | commande **QB-1** | avant chaque commit qui touche un skill · `/wrap-up` |
| Dépendances | Scripts Python en bibliothèque standard ; seuls `pypdf` et `docx` sont tolérés, importés sous `try/except` avec repli | commande **QB-2** → aucune ligne | avant chaque commit qui touche un `.py` |
| Autonomie | Aucun fichier d'un skill distribué ne cite de fichier SDLC | commande **QB-3** → aucune ligne | avant chaque commit qui touche un skill · `/wrap-up` |
| Hook Bash | Le banc du hook passe en entier | `bash .claude/hooks/test-pre-tool-bash.sh` → `RÉSULTAT : N/N OK` | à chaque modification de `.claude/hooks/pre-tool-bash.sh` |

```bash
# QB-1 — tests de chaque skill
for t in tests/*/run_tests.sh; do [ -f "$t" ] && { bash "$t" >/dev/null 2>&1 && echo "OK   $t" || echo "FAIL $t"; }; done
# QB-2 — imports hors bibliothèque standard (hors .claude/, .venv/, .git/)
python3 -c "import ast,sys,pathlib;ok=sys.stdlib_module_names|{'pypdf','docx'};[print(f'{p}:{n.lineno}:{m}') for p in pathlib.Path('.').rglob('*.py') if not {'.claude','.venv','.git'}&set(p.parts) for n in ast.walk(ast.parse(p.read_text())) if isinstance(n,(ast.Import,ast.ImportFrom)) and not getattr(n,'level',0) for m in ([a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or '']) if m.split('.')[0] not in ok]"
# QB-3 — références SDLC dans les skills distribués (tout dossier skills/ hors .claude/)
find . \( -path ./.claude -o -path ./.git \) -prune -o -type f -path '*/skills/*' -print | xargs -r grep -nE 'sprint-memory|STANDARDS\.md|SPEC\.md|SESSION_BRIDGE|REMONTEE_SDLC|DECISIONS\.md|CLAUDE\.md'
```

### Plancher — non négociable, sans configuration

- Aucun commentaire de suppression nouveau (`@ts-ignore`, `eslint-disable`, `# noqa`)
- Aucun stub non implémenté livré comme fini
- Aucun test sauté ou supprimé sans raison explicite dans le message de commit
- Aucun secret en source

### Cliquet — mesuré, pas encore imposé

Valeur du jour + direction (« ne doit pas baisser », « ne doit pas grossir ») pour
toute dimension sans seuil a priori évident — mesurer l'existant et tenir la ligne.

| Dimension | Valeur mesurée | Direction | Date de mesure |
|-----------|----------------|-----------|-----------------|
| Contexte permanent (M1 — `wc -w CLAUDE.md STANDARDS.md`) | 4584 mots (2837 + 1747, mesuré avant saisie de cette ligne) | ne croît pas de plus de 10 % entre deux `/retrospective` (le gabarit d'origine a son plafond absolu, tenu par le modèle SDLC) | 2026-12-10 |
| Mots par `SKILL.md` distribué (`wc -w`, contexte chargé à chaque invocation) | aucun skill au sprint 0 — première mesure au sprint 1 | ne croît pas de plus de 10 % sans décision `D-…` | 2026-12-10 |

### Exceptions — une dérogation datée, pas un `# noqa` anonyme

| ID | Règle | Chemin | Raison | Propriétaire | Expire le |
|----|-------|--------|--------|--------------|-----------|
| — | — | — | — | — | — |

---

## Observabilité

**Règle :** le dépôt n'a ni service ni log de production : l'observable, c'est la sortie des scripts
d'un skill et de `tests/<skill>/run_tests.sh`. Tout script émet ses diagnostics sur stderr et son
résultat sur stdout ; tout repli (dépendance optionnelle absente) est annoncé, jamais silencieux.

### Checklist Q/R — conventions imposées aux scripts et aux tests

Q: Quel marqueur indique qu'un test a démarré ?
→ R: Aucun marqueur de début : chaque cas émet une seule ligne de fin (`PASS`, `FAIL` ou `SKIP`) ; un cas sans ligne est un cas perdu, détecté par le compteur `N/M`.

Q: Quel marqueur indique qu'il est terminé avec succès ?
→ R: `PASS <cas>` par cas, puis `RÉSULTAT : N/M OK` en dernière ligne de `run_tests.sh`, exit 0 seulement si N = M.

Q: Quel marqueur indique une erreur non fatale (avertissement) ?
→ R: Script : `AVERTISSEMENT : <description>` sur stderr (ex. repli quand pdftotext, pypdf ou python-docx manque) · test : `SKIP <cas> — <dépendance> absente`.

Q: Quelle commande affiche les dernières lignes utiles ?
→ R: `bash tests/<skill>/run_tests.sh 2>&1 | tail -20` (pas de fichier de log).

Q: Comment vérifier qu'aucun cas n'a été silencieusement ignoré ?
→ R: Le `M` de `RÉSULTAT : N/M OK` est égal au nombre de cas déclarés (fixtures comprises : `ls tests/<skill>/fixtures | wc -l` si un cas = une fixture), et `grep -c '^SKIP' ` est justifié par une dépendance absente.

### Distinction déterministe / LLM (si applicable)

| Tâche | Responsable |
|-------|-------------|
| Compter, filtrer, corréler, classer | Déterministe uniquement |
| Synthétiser, expliquer, prioriser | LLM |
| Contradiction entre les deux | Déterministe gagne |

---

## Carte des étapes système

<!-- [→ REMPLIR dès sprint 1 — vide au bootstrap] -->
> Carte validée sur code réel. Mettre à jour à chaque changement de marqueur de log.

```
# Format : ("marqueur log", "checkpoint_id", "fichier_source")
[À compléter après le premier sprint fonctionnel]
```

---

## Règles d'archivage

### Un fait, une source
Un fait d'exploitation (horaire, matériel, modèle, chemin) ou un inventaire s'écrit à un seul endroit ;
ailleurs, un renvoi. Un inventaire qu'un script peut produire est généré, jamais recopié
(`M-PROC-58` du modèle SDLC).

### docs/DIAGNOSTIC_CMDS.md
Toute commande `grep / tail / python3 / etc.` ayant localisé ou résolu un problème
→ archivée avant le wrap-up.

Format :
```
## Symptôme : <description>
Date : 10/12/2026
Commande : <commande exacte>
Résultat observé : <ce qu'on a vu>
Conclusion : <ce que ça a confirmé ou infirmé>
```

### Fichiers de configuration
Toute modification d'un fichier de config :
- Valeur précédente notée dans le commit
- Entrée dans `docs/DECISIONS.md` si décision non triviale
