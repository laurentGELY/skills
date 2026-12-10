<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# CHANGELOG

Toutes les modifications notables de ce projet sont documentées ici.
Format : Semantic Versioning adapté aux sprints.

---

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
- **Tests** : banc du hook (résultat dans le commit) · greps de placeholders · smoke test du PDR
