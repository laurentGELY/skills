#!/bin/bash
# Banc de test du hook pre-tool-bash.sh — skills
# Usage : bash .claude/hooks/test-pre-tool-bash.sh   (depuis la racine du dépôt)
# Envoie au hook des JSON au schéma réel {"tool_name","tool_input":{"command"}} et compare
# l'exit obtenu à l'exit attendu. Les commandes ne sont JAMAIS exécutées : seul le hook les lit.
# Sortie : une ligne par cas, puis « RÉSULTAT : N/M OK » ; exit 0 si tout passe, 1 sinon.
# Ajouter un cas à chaque nouvelle règle du hook (docs/DECISIONS.md §D-HOOK-XX).

set -uo pipefail

HOOK="$(dirname "$0")/pre-tool-bash.sh"
OK=0
TOTAL=0

# cas <exit attendu> <commande> — le JSON est construit par python3 pour échapper les guillemets
cas() {
  local attendu="$1" commande="$2" obtenu
  obtenu=$(python3 -c 'import json,sys; print(json.dumps({"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":sys.argv[1]}}))' "$commande" \
    | bash "$HOOK" >/dev/null 2>&1; echo $?)
  TOTAL=$((TOTAL + 1))
  if [ "$obtenu" = "$attendu" ]; then
    OK=$((OK + 1)); echo "ok    exit=$obtenu :: $commande"
  else
    echo "ÉCHEC exit=$obtenu (attendu $attendu) :: $commande"
  fi
}

# avert <oui|non> <commande> — exit 0 attendu, et présence (oui) ou absence (non) d'AVERTISSEMENT sur stderr
avert() {
  local attendu="$1" commande="$2" err rc vu
  err=$(python3 -c 'import json,sys; print(json.dumps({"tool_name":"Bash","tool_input":{"command":sys.argv[1]}}))' "$commande" \
    | bash "$HOOK" 2>&1 >/dev/null); rc=$?
  echo "$err" | grep -q '^AVERTISSEMENT' && vu=oui || vu=non
  TOTAL=$((TOTAL + 1))
  if [ "$rc" = 0 ] && [ "$vu" = "$attendu" ]; then
    OK=$((OK + 1)); echo "ok    exit=0 avertissement=$vu :: $commande"
  else
    echo "ÉCHEC exit=$rc avertissement=$vu (attendu 0/$attendu) :: $commande"
  fi
}

# Non-régression — blocages universels du gabarit (niveau B)
cas 2 "git push --force origin main"
cas 2 "git push origin +main"
cas 0 "git push origin main"
cas 2 "rm -rf .git"
cas 2 "pkill -f python"
cas 2 "pgrep -f veille"
cas 0 "pgrep -f '^python3 scripts/x.py'"
# Durcissement local du blocage --force (revue adversariale sprint 0)
cas 2 "git -C . push --force origin main"
cas 2 "git push -fu origin main"
cas 2 $'git push origin main \\\n  --force'
cas 0 "git push --follow-tags origin main"
cas 0 "git push origin feature-fix"

# D-HOOK-01 / 02 — pip
cas 2 "pip install --break-system-packages pypdf"
cas 2 "pip install pypdf"
cas 2 "pip3 install --user pypdf"
cas 2 "pip install -r requirements.txt"
cas 2 "python3 -m pip install pypdf"
cas 0 ".venv/bin/pip install pypdf"
cas 0 ".venv/bin/python -m pip install python-docx"
cas 0 "source .venv/bin/activate && pip install pypdf"
cas 0 "python3 -m venv .venv"
cas 2 "/usr/bin/pip install pypdf"
cas 2 "pip3.12 install pypdf"

# D-HOOK-03 — Node
cas 2 "npx impeccable"
cas 2 "npm run build"
cas 2 "cd tests && yarn add x"
cas 0 "grep -rn npm docs/"
cas 0 'grep -rn "npm" docs/'
cas 2 "FOO=1 npm install"
cas 2 'bash -c "npm install"'
cas 2 "xargs -0 npm"

# D-HOOK-08 — sudo
cas 0 "sudo apt install poppler-utils"
cas 0 "sudo apt-get install -y python3-docx"
cas 0 "sudo snap install foo"
cas 2 "sudo snap remove foo"
cas 2 "sudo rm /etc/x"
cas 2 "sudo apt update && sudo systemctl restart x"
cas 2 "nohup sudo rm -rf /etc/x"
cas 2 "time sudo rm /etc/x"
cas 0 "grep -rn sudo docs/"

# D-HOOK-09 — références distantes
cas 2 "git push origin --delete v1.0"
cas 2 "git push origin -d v1.0"
cas 2 "git push origin :refs/tags/v1.0"
cas 2 "git push -df origin v1.0"
cas 2 "git push --mirror origin"
cas 2 "git push --prune origin"
cas 0 "git push --dry-run origin main"
cas 0 "git push origin v1.1"

# Avertissements (jamais bloquants) — D-HOOK-09 tag local, D-HOOK-06 marketplace
avert oui "git tag -d v0-local"
avert oui "sed -i 's/1.0/1.1/' .claude-plugin/marketplace.json"
avert oui "cat x > .claude-plugin/marketplace.json"
avert non "git log --grep used -- .claude-plugin/marketplace.json"
avert non "python3 -m json.tool .claude-plugin/marketplace.json"

# Smoke test du PDR sprint 0 (schéma {"tool","input"} — commande lue vide)
TOTAL=$((TOTAL + 1))
if echo '{"tool":"bash","input":{"command":"echo ok"}}' | bash "$HOOK" >/dev/null 2>&1; then
  OK=$((OK + 1)); echo "ok    exit=0 :: smoke test PDR"
else
  echo "ÉCHEC smoke test PDR"
fi

echo "RÉSULTAT : $OK/$TOTAL OK"
[ "$OK" -eq "$TOTAL" ]
