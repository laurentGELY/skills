# SESSION_BRIDGE — Contexte inter-session
<!-- §Actif : ≤ 3 entrées récentes — chargé automatiquement au §Démarrage -->
<!-- §Archive : entrées plus anciennes — chargé sur demande explicite uniquement -->

## §Actif

### Sprint 2 — report-sdlc-45 · 2026-12-14
**Commit :** commit `fix(hooks)` de wrap-up (`git log --oneline -1 --grep 'fix(hooks)'`)
**Bloquants en suspens :** aucun
**Fil fonctionnel :** le hook Bash 1.3.0 porte les blocs `[UNIVERSEL]` du modèle SDLC-45 et garde D-HOOK-01 à 10 ; son banc doit rester à `N/N OK` et l'inventaire SDLC à `6/6 · témoins OK`. Si toute commande est refusée avec « entrée du hook illisible », l'humain relance `SDLC_HOOK_ENTREE_ILLISIBLE=avertir claude` ; le reste du modèle est encore à SDLC-37 (ROADMAP §Next).

### Sprint 1 — import-epure · 2026-12-11
**Commit :** commit `feat(epure)` de wrap-up, tagué `epure-1.2.0` (`git log --oneline -1 epure-1.2.0`)
**Bloquants en suspens :** aucun
**Fil fonctionnel :** epure 1.2.0 est distribué depuis `skills/epure/` (identique à `skills-seed.zip` + `CHANGELOG.md`), installable par la marketplace `skills` (`/plugin install epure@skills`, appel `/epure:epure`) ou par copie (`/epure`) ; `bash tests/epure/run_tests.sh` doit rester à `Total : 44 ok · 0 échec(s) · 0 saut(s)`. Écarts connus de STANDARDS (QB-2 faux positifs, format de sortie de QB-1) suivis en ROADMAP §Next ; forme courte `/epure` par plugin à vérifier (`.claude/reprise.md` §Échéances).

### Sprint 0 — bootstrap · 2026-12-10
**Commit :** 8fc286a (bootstrap) + commit de wrap-up qui suit (`git log --oneline -2`)
**Bloquants en suspens :** aucun
**Fil fonctionnel :** gouvernance SDLC v2.0+SDLC-36 complète pour le recueil de skills autonomes ; aucun skill distribué ni `marketplace.json` encore (sprint 1 : `epure`). Le hook Bash garde la politique d'installation (apt → snap → `.venv/`), Node, sudo, push forcé et suppression de références distantes ; son banc `.claude/hooks/test-pre-tool-bash.sh` doit rester à `N/N OK`.

## §Archive
