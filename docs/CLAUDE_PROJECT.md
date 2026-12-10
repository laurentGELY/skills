# CLAUDE_PROJECT — skills
<!-- Versionné · Mis à jour au bootstrap et à chaque sdlc-sync -->
<!-- Source de vérité pour reconstruire le projet Claude.ai si supprimé -->

## Description du projet Claude.ai
Recueil de skills Claude Code autonomes, distribués par une marketplace Claude Code et par copie de
dossier ; premier skill : `epure` (retouches anti-« AI slop », FR/EN). Le projet Claude.ai sert à
rédiger les PDR de sprint et à arbitrer les décisions ; l'exécution se fait dans Claude Code.
*(Avis Claude du 10/12/2026 — à valider par l'humain.)*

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

## Fichiers exclus (et raison)
| Fichier | Raison d'exclusion |
|---------|-------------------|
| docs/SESSION_BRIDGE.md | Contenu éphémère — inutile dans Claude.ai |
| .claude/sprint-memory.md · .claude/reprise.md | Non versionnés, éphémères, propres à une session Claude Code |
| .claude/hooks/hooks-reference.md · specs/sprint-template.md | Gabarits du modèle SDLC — déjà dans le projet Claude.ai « Modèle SDLC » |
| .claude/skills/*/SKILL.md · .claude/hooks/*.sh | Procédures et gardes d'exécution Claude Code (gouvernance), pas du contexte de conception — décisions résumées dans docs/DECISIONS.md |
| specs/Sprints/*.md | Un fichier par sprint ; le PDR courant est fourni en conversation |
| docs/DIAGNOSTIC_CMDS.md | Archive opérationnelle, utile côté Claude Code seulement |

## Gaps (avis Claude, sprint 0)
- Emplacement des skills dans l'arborescence d'un plugin et schéma de `marketplace.json` : hypothèse à confirmer au sprint 1 (`specs/SPEC.md` §2).
- Colonne « Synchronisé » : ☐ partout tant que l'humain n'a pas fait « Sync now » dans le projet Claude.ai `skills`.

## Dernière vérification : 10/12/2026 · sdlc-project-check.sh
