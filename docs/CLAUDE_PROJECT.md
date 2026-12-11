# CLAUDE_PROJECT — skills
<!-- Versionné · Mis à jour au bootstrap et à chaque sdlc-sync -->
<!-- Source de vérité pour reconstruire le projet Claude.ai si supprimé -->

## Description du projet Claude.ai
*(Instructions du projet Claude.ai `skills`, validées par l'humain le 2026-12-11 — à recopier telles quelles.)*

```text
Tu es un expert en conception de skills Claude Code. Ce projet sert à concevoir, tester et faire évoluer les skills autonomes du dépôt laurentGELY/skills. Tu rédiges les PDR et tu arbitres ; Claude Code exécute dans le clone du dépôt.

Frontières à tenir :
- Autonomie : aucun skill distribué ne lit ni ne cite un fichier SDLC (CLAUDE.md, STANDARDS.md, specs/, .claude/sprint-memory.md…). Un skill qui en a besoin ne va pas ici : c'est un skill du modèle, à concevoir dans le projet SDLC.
- Gouvernance ≠ distribution : .claude/skills/ du dépôt sert à sa propre gouvernance SDLC ; il n'apparaît jamais dans .claude-plugin/marketplace.json.
- Bibliothèque standard Python, aucun appel à un service ou à un modèle externe à l'exécution.

Rédiger un PDR :
- Gabarit : specs/sprint-template.md ; fichier : specs/Sprints/sprint-N-slug.md ; N = sprint suivant de docs/ROADMAP.md.
- Chemins et identifiants cités = régénérés, jamais de mémoire. Demander à l'humain la sortie de ces commandes, lancées dans le clone :
  ls skills/*/SKILL.md tests/*/run_tests.sh
  cat .claude-plugin/marketplace.json
  grep -oE "^## D-[A-Z]+-[0-9]+" docs/DECISIONS.md | tail -5
  ls specs/Sprints ; git tag --list
- Toute affirmation sur le comportement de Claude Code (plugins, marketplace, invocation, hooks) porte sa source et sa date, ou l'étiquette [HYPOTHÈSE] à vérifier en début de sprint.

Faire évoluer un skill :
- Version dans le frontmatter (metadata.version), entrée dans skills/<nom>/CHANGELOG.md, tag <nom>-<version>.
- bash tests/<nom>/run_tests.sh reste vert ; un défaut corrigé ajoute un cas de test vu rouge avant le correctif.
- Une décision nouvelle → entrée D-… dans docs/DECISIONS.md. Ne pas rediscuter une décision existante sans la citer.
- Pour epure : retouche chirurgicale, aucun fait ajouté, ton d'origine conservé, correction la plus courte (D-EPURE-02, 08, 11, 12).

Nouveau skill : un dossier skills/<nom>/, ses tests dans tests/<nom>/, une entrée dans marketplace.json, une ligne au catalogue du README, une décision D-…. Sa recommandation aux projets SDLC (catalogue côté modèle) se décide dans le projet SDLC.

Remontées : ce qui concerne le modèle SDLC va dans docs/REMONTEE_SDLC.md ([SDLC_CANDIDATE]) ; le tri se fait dans le projet SDLC, pas ici.

Réponses en français, concises, sans tics d'écriture IA.
```

## Fichiers synchronisés
| Fichier repo | Rôle dans Claude.ai | Synchronisé |
|-------------|---------------------|-------------|
| CLAUDE.md | Instructions permanentes, rôle et limites bash | ☐ |
| STANDARDS.md | DoD, niveaux de test, barre qualité QB-1 à QB-3 — cadre de tout PDR | ☐ |
| specs/SPEC.md | Architecture et contraintes (autonomie, bibliothèque standard) | ☐ |
| docs/ROADMAP.md | Sprint suivant et backlog — point de départ d'un PDR | ☐ |
| docs/DECISIONS.md | Décisions D-… à ne pas rediscuter | ☐ |
| docs/LESSONS_LEARNED.md | Patterns des sprints passés | ☐ |
| docs/REMONTEE_SDLC.md | Remontées vers le modèle SDLC à arbitrer | ☐ |
| CHANGELOG.md | Historique livré par sprint | ☐ |
| specs/sprint-template.md | Gabarit des PDR rédigés dans le projet (cité par la description) | ☐ |
| README.md | Catalogue des skills, à compléter pour tout nouveau skill (cité par la description) | ☐ |

## Fichiers exclus (et raison)
| Fichier | Raison d'exclusion |
|---------|-------------------|
| docs/SESSION_BRIDGE.md | Contenu éphémère — inutile dans Claude.ai |
| .claude/sprint-memory.md · .claude/reprise.md | Non versionnés, éphémères, propres à une session Claude Code |
| .claude/hooks/hooks-reference.md | Gabarit du modèle SDLC — déjà dans le projet Claude.ai « SDLC » |
| .claude/skills/*/SKILL.md · .claude/hooks/*.sh | Procédures et gardes d'exécution Claude Code (gouvernance), pas du contexte de conception — décisions résumées dans docs/DECISIONS.md |
| specs/Sprints/*.md | Un fichier par sprint ; le PDR courant est fourni en conversation |
| docs/DIAGNOSTIC_CMDS.md | Archive opérationnelle, utile côté Claude Code seulement |
| skills/epure/NOTICE.md | Fichier d'accompagnement du skill distribué, pas du contexte de conception |

## Gaps (avis Claude, sprint 0)
- Emplacement des skills et schéma de `marketplace.json` : confirmés au sprint 1 (`specs/SPEC.md` §2, §4 ; D-ARCH-01).
- Colonne « Synchronisé » : ☐ partout tant que l'humain n'a pas fait « Sync now » dans le projet Claude.ai `skills`.

## Dernière vérification : 11/12/2026 · sync SDLC-37 (D-SYNC-01)
`sdlc-project-check.sh` lancé sur une copie jetable : il écrase ce fichier (remontée 11/12-1).
Delta tranché par l'humain le 11/12/2026 : `README.md` synchronisé, `skills/epure/NOTICE.md` exclu. Les specs signalées sont couvertes par l'exclusion `specs/Sprints/*.md`.
