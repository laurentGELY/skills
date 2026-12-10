---
name: diagnostic
description: Diagnostic d'un bug, crash, blocage ou comportement anormal. Utiliser quand l'utilisateur signale une erreur ou une régression, ou demande pourquoi ça ne marche pas.
---
# diagnostic — SKILL
<!-- Commandes posées au sprint 0 (2026-12-10) · compléter avec les scripts réels d'epure au sprint 1 -->

Procédure de diagnostic pour bugs et comportements inattendus. Le dépôt n'a ni service ni fichier
de log : on diagnostique sur la sortie des scripts et des tests (`STANDARDS.md` §Observabilité).

## Commandes de base

```bash
# État du système — dépôt, skills distribués, catalogue
git status --short && git log --oneline -5
find . -name SKILL.md -not -path './.claude/*' -not -path './.git/*' | sort
head -5 <dossier-du-skill>/SKILL.md                     # frontmatter name/description présent ?
[ -f .claude-plugin/marketplace.json ] && python3 -m json.tool .claude-plugin/marketplace.json >/dev/null && echo "JSON valide"

# Dépendances — toutes optionnelles ; un « absent » explique un repli, pas une panne
python3 --version
command -v pdftotext || echo "pdftotext absent (apt : poppler-utils)"
python3 -c "import pypdf" 2>&1 | tail -1          # absent → apt : python3-pypdf
python3 -c "import docx" 2>&1 | tail -1           # absent → apt : python3-docx

# Sorties (pas de logs) — tests et scripts
bash tests/<skill>/run_tests.sh 2>&1 | tail -20         # PASS/FAIL/SKIP + RÉSULTAT : N/M OK
bash tests/<skill>/run_tests.sh 2>&1 | grep -E '^(FAIL|SKIP)'
python3 <dossier-du-skill>/scripts/<script>.py <fichier> 2>&1 >/dev/null   # stderr seul : AVERTISSEMENT / erreurs

# Autonomie et dépendances — bloc QB de STANDARDS.md, exécuté tel quel (un fait, une source) :
sed -n '/^# QB-1/,/^```$/p' STANDARDS.md | grep -v '^```' | bash
# Hook Bash qui bloque une commande inattendue
bash .claude/hooks/test-pre-tool-bash.sh | grep -v '^ok'
```

## Pièges connus

- **Commande refusée par le hook alors qu'elle est légitime :** le hook lit le texte brut ; un heredoc ou
  un message qui *mentionne* une commande interdite est bloqué. Écrire le texte avec Edit/Write.
- **Skill non déclenché dans une session :** vérifier la `description` du frontmatter ; l'essai réel dans
  Claude Code est fait par l'humain (`CLAUDE.md` §Limites bash) : lui donner la commande exacte et le résultat attendu.

## Procédure

1. Reproduire le comportement inattendu
2. Lire les sorties (commandes ci-dessus)
3. Isoler le module concerné
4. Formuler hypothèse + commande de validation
5. Si résolu → archiver dans `docs/DIAGNOSTIC_CMDS.md`
6. Si non résolu → escalader avec contexte complet
