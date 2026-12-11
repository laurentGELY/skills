<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# CHANGELOG

Toutes les modifications notables de ce projet sont documentées ici.
Format : Semantic Versioning adapté aux sprints.

---

## [1.1] — 2026-12-11 · Sprint 1 · Import d'epure 1.2.0, dépôt installable

- **`skills/epure/`** : epure 1.2.0 importé de `skills-seed.zip` sans modification, plus `CHANGELOG.md` du skill (1.0.0, 1.1.0, 1.2.0) · **`tests/epure/`** : `run_tests.sh` et 15 fixtures
- **`.claude-plugin/marketplace.json`** : marketplace `skills`, un plugin `epure` de source `./skills/epure` (format vérifié dans la documentation officielle, `claude plugin validate . --strict` → passé)
- **`README.md`** : nature du dépôt, catalogue, installation par marketplace (`/epure:epure`) et par copie (`/epure`), tests
- **`docs/DECISIONS.md`** : préfixe `D-EPURE`, D-ARCH-01 (organisation du dépôt, règle d'autonomie), D-EPURE-01 à 12 · **`specs/SPEC.md`** : §2 emplacement des skills vérifié, §3 chemin de `ui_probe.js`, §4 format du manifeste
- **`.gitignore`** : `skills-seed.zip`, `__pycache__/`
- **Wrap-up — `docs/ROADMAP.md`** : sprint 1 en historique, ligne §Next réécrite (réalignement de STANDARDS QB-1/QB-2) · **`docs/LESSONS_LEARNED.md`** : entrée sprint 1 · **`docs/DIAGNOSTIC_CMDS.md`** : validation et installation jetable de la marketplace · **`docs/CLAUDE_PROJECT.md`** : hypothèse du sprint 0 levée · **`docs/SESSION_BRIDGE.md`** : entrée sprint 1
- **Tests** : `run_tests.sh` → `Total : 44 ok · 0 échec(s) · 0 saut(s)` · `claude plugin validate . --strict` → passé · installation par marketplace dans un HOME jetable → `Skills (1) epure` · QB-1 OK · QB-3 → aucune ligne · QB-2 → 7 faux positifs (imports entre scripts voisins) · banc du hook → `RÉSULTAT : 54/54 OK`

**Corrections ajustées vs spec** — `specs/SPEC.md` corrigé hors surface du PDR (§2, §4 sur aval ; §3 chemin de `ui_probe.js`) · `__pycache__/` ajouté au `.gitignore` après sa recopie depuis l'extraction · pas de `version` dans l'entrée du manifeste (Claude Code affiche le SHA du commit) · dates de 1.0.0 et 1.1.0 absentes du `CHANGELOG.md` du skill (inconnues) · forme courte `/epure` après installation par plugin non vérifiée
  - Fichiers à relire dans Claude.ai : `specs/SPEC.md`, `docs/DECISIONS.md`, `docs/ROADMAP.md`, `docs/LESSONS_LEARNED.md`

## [1.0] — 2026-12-10 · Sprint 0 · Bootstrap SDLC

- **`CLAUDE.md` v1.0** : instructions permanentes Claude Code — §Rôle (recueil de skills autonomes, frontières autonomie et gouvernance), §Limites bash, `.env` N/A, §Démarrage étape 3 (état skills, catalogue, dépendances optionnelles, tests, banc du hook)
- **`STANDARDS.md` v1.0** : Definition of Done · types de sprint · niveaux de test (tests de skill, fixtures stables) · barre qualité QB-1 à QB-3 + banc du hook · observabilité par sortie de test (`PASS/FAIL/SKIP`, `RÉSULTAT : N/M OK`)
- **`specs/Sprints/sprint-0-bootstrap.md`** : PDR du sprint 0, §Plan de développement, §Corrections ajustées
- **`specs/sprint-template.md`** : template PDR générique
- **`.claude/skills/wrap-up/SKILL.md` v1.0** : procédure clôture sprint
- **`.claude/skills/sdlc-sync/SKILL.md` v1.0** : skill alignement modèle SDLC
- **`.claude/skills/retrospective/SKILL.md` v1.0** : procédure rétrospective
- **`.claude/skills/reprise/SKILL.md` v1.0** : reprise des sprints ouverts (`.claude/reprise.md`, non versionné)
- **`.claude/skills/help/SKILL.md` v1.0** : récapitulatif de l'état du projet, lecture seule
- **`.claude/hooks/pre-tool-bash.sh` v1.1.0** : hook PreToolUse Bash — D-HOOK-01/02 (pip hors `.venv/`), 03 (npm/npx/yarn), 06 (avertissement `marketplace.json`), 08 (sudo hors apt/snap install), 09 (suppression de référence distante) ; 04/05/07 non activés
- **`.claude/hooks/test-pre-tool-bash.sh`** : banc de test du hook au schéma JSON réel
- **`.claude/settings.json`** : configuration hooks Claude Code
- **`docs/ROADMAP.md` v1.0** : structure Now/Next/Later
- **`docs/DECISIONS.md` v1.0** : registre décisions architecturales — D-HOOK-01 à 09
- **`docs/LESSONS_LEARNED.md`** : registre apprentissages
- **`docs/DIAGNOSTIC_CMDS.md`** : archive commandes diagnostic
- **`docs/REMONTEE_SDLC.md`** : file des remontées vers le modèle SDLC
- **`docs/CLAUDE_PROJECT.md`** : inventaire du projet Claude.ai `skills` (`sdlc-project-check.sh`)
- **`specs/SPEC.md`** : structure du domaine §1-§5 (zones distribution/tests/gouvernance, module `epure`, interfaces, contraintes) — emplacement des skills dans le plugin à confirmer au sprint 1
- **`.claude/skills/diagnostic/SKILL.md`** : commandes d'état, de dépendances et de sorties · **`wrap-up`** : déclencheurs du projet · **`reprise`** : sorties de test
- **Wrap-up — `.claude/hooks/pre-tool-bash.sh` v1.2.0** : durci après revue adversariale (`git -C . push`, `-fu`/`-df` groupés, `--mirror`/`--prune`, `/usr/bin/pip`, `pip3.12`, `nohup|time sudo`, `FOO=1 npm`, `bash -c "npm"`, continuation `\`) ; banc étendu aux avertissements stderr
- **Wrap-up — `CLAUDE.md`** : `git pull`/`git push` sans force vers origin autorisés · piège `git commit -m` → `-F` · D-HOOK-09 couvre aussi les branches
- **Wrap-up — `docs/REMONTEE_SDLC.md`** : 3 remontées (smoke test au mauvais schéma, `mkdir -p doc`, gabarit du hook) · **`docs/LESSONS_LEARNED.md`** : entrée sprint 0 · **`docs/SESSION_BRIDGE.md`** : créé
- **Tests** : greps de placeholders → 0 · `bash -n` du hook → OK · banc du hook → `RÉSULTAT : 54/54 OK` · refus réel du hook observé en session · smoke test du PDR → exit 0

**Corrections ajustées vs spec** — critères comptés 9/10/8 selon les sections (10 validés) · smoke test du PDR au mauvais schéma (banc ajouté) · grep du mode opératoire retenu · `gen_dependency_map.sh` et étape 0 sandbox non faits · gabarit D-HOOK-02 réécrit · `doc/` parasite de `sdlc-project-check.sh` supprimé · revue adversariale : 7 contournements du hook fermés
  - Fichiers à relire dans Claude.ai : `CLAUDE.md`, `docs/DECISIONS.md`, `docs/REMONTEE_SDLC.md`, `docs/LESSONS_LEARNED.md`
