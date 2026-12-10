# SESSION_BRIDGE — Contexte inter-session
<!-- §Actif : ≤ 3 entrées récentes — chargé automatiquement au §Démarrage -->
<!-- §Archive : entrées plus anciennes — chargé sur demande explicite uniquement -->

## §Actif

### Sprint 0 — bootstrap · 2026-12-10
**Commit :** 8fc286a (bootstrap) + commit de wrap-up qui suit (`git log --oneline -2`)
**Bloquants en suspens :** aucun
**Fil fonctionnel :** gouvernance SDLC v2.0+SDLC-36 complète pour le recueil de skills autonomes ; aucun skill distribué ni `marketplace.json` encore (sprint 1 : `epure`). Le hook Bash garde la politique d'installation (apt → snap → `.venv/`), Node, sudo, push forcé et suppression de références distantes ; son banc `.claude/hooks/test-pre-tool-bash.sh` doit rester à `N/N OK`.

## §Archive
