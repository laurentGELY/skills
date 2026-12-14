#!/bin/bash
# Hook pre-tool-bash — skills
# Version : 1.3.0 | 2026-12-14 | skills — blocs [UNIVERSEL] repris du modèle v2.0+SDLC-45 (08 v1.8, M-HOOKS-10)
# Banc de test : bash .claude/hooks/test-pre-tool-bash.sh (à relancer à chaque modification)
# Déclenché avant toute commande Bash par Claude Code.
# Bloque les commandes incompatibles avec les contraintes du projet.
# Émet des avertissements (non bloquants) sur les commandes à risque.
#
# Protocole Claude Code :
#   exit 0  = autoriser
#   exit 1  = NE bloque PAS — erreur non bloquante, la commande s'exécute
#             (doc Claude Code hooks, vérifié 23/09/2026) → toujours exit 2 pour bloquer
#   exit 2  = bloquer avec message d'erreur affiché dans Claude Code
#
# Le JSON d'entrée arrive sur stdin (schéma réel confirmé Sprint SDLC-18, M-HOOKS-05) :
#   {"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"..."}}
# Historique des règles : docs/DECISIONS.md §D-HOOK-XX

set -euo pipefail

INPUT=$(cat)

# [UNIVERSEL] Entrée illisible — refusée (M-HOOKS-10) : un hook qui ne lit pas son entrée ne protège
# rien (M-HOOKS-05). Illisible : pas du JSON, python3 absent, tool_name absent, ou Bash sans
# tool_input.command. Échappatoire réservée à l'humain : lancer Claude Code avec
# SDLC_HOOK_ENTREE_ILLISIBLE=avertir (le hook hérite de l'environnement de Claude Code).
ENTREE=$(echo "$INPUT" | python3 -c "
import sys, json
data = json.load(sys.stdin)
outil = data.get('tool_name')
lisible = isinstance(outil, str) and (outil != 'Bash' or isinstance(data.get('tool_input', {}).get('command'), str))
print('lisible' if lisible else 'illisible')
" 2>/dev/null || echo "illisible")
if [ "$ENTREE" != "lisible" ]; then
  if [ "${SDLC_HOOK_ENTREE_ILLISIBLE:-}" = "avertir" ]; then
    echo "AVERTISSEMENT : entrée du hook illisible, commande non vérifiée (SDLC_HOOK_ENTREE_ILLISIBLE=avertir)." >&2
    exit 0
  fi
  echo "BLOQUÉ : entrée du hook illisible (JSON invalide, schéma inattendu ou python3 absent) : aucune règle ne peut s'appliquer." >&2
  echo "Humain, hors session : corriger la cause, ou relancer Claude Code avec SDLC_HOOK_ENTREE_ILLISIBLE=avertir (08-hooks §1, M-HOOKS-10)." >&2
  exit 2
fi

# Lire la commande ; continuation « \ + retour ligne » recollée : grep lit ligne par ligne, une option
# passée à la ligne suivante échapperait à toutes les règles (remontée skills 10/12-3)
CMD=$(echo "$INPUT" | python3 -c "
import sys, json
data = json.load(sys.stdin)
cmd = data.get('tool_input', {}).get('command', '').replace(chr(92) + chr(10), ' ')
sys.stdout.buffer.write(cmd.encode('utf-8', 'replace'))  # jamais d'échec d'encodage : CMD vide = règles muettes
" 2>/dev/null || echo "")

# Préfixes qui placent un mot en position de commande (D-HOOK-03, D-HOOK-08) : début de ligne,
# séparateur, guillemet ouvrant (bash -c "…"), lanceur (env, nohup, time…) avec ses options, ou VAR=val.
CMDPOS="(^\s*|[;&|(\`\"']\s*|(env|time|nohup|exec|xargs|command|nice)\s+(-[^[:space:]]+\s+)*|[A-Z_][A-Z0-9_]*=[^[:space:]]*\s+)"
TOOL_NAME=$(echo "$INPUT" | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data.get('tool_name', ''))
" 2>/dev/null || echo "")

# ─── BLOCAGES STRICTS ────────────────────────────────────────────────────────
# Chaque blocage doit avoir une entrée dans docs/DECISIONS.md (préfixe D-HOOK-XX)

# [UNIVERSEL] git push --force — destructif sur l'historique partagé
# Option cherchée dans le seul segment du push (pas au-delà de ; & |) : bloque --force, -f même
# groupé (-fu), --force-with-lease et la forme +refspec, y compris après les options globales de git
# (git -C . push) ; laisse passer « git push … && git worktree remove --force … » et
# « git push …; rm -f … » (ELAG-1b, M-ARCH-10 ; durcissement repris du dépôt skills, M-HOOKS-10).
GIT_PUSH='git(\s+-[^[:space:]]+(\s+[^-[:space:]][^[:space:]]*)?)*\s+push\b'
if echo "$CMD" | grep -qE "${GIT_PUSH}[^;&|]*(\s(--force|-[a-zA-Z]*f[a-zA-Z]*)\b|\s\+[^[:space:]])"; then
  echo "BLOQUÉ : git push --force interdit." >&2
  echo "Utiliser git revert pour annuler un commit déjà poussé." >&2
  exit 2
fi

# [UNIVERSEL] rm récursif sur la racine, le dépôt, .claude ou un dossier critique (M-HOOKS-10)
# Options avant la cible, dans tout ordre (-rf, -fr, -r -f, -R, --recursive) ; cible avec ./ ou / devant,
# / final, guillemets ou redirection collée ; « src-old » n'est pas « src ». / ~ . * .git .claude restent toujours.
# Sous-chemins couverts pour .git et les dossiers critiques (.git/hooks, src/*), pas pour .claude.
DOSSIERS_CRITIQUES='skills|specs|docs'  # dossiers propres au projet — décision D-HOOK-10
RM_CIBLE="(/|/\*|~|\.|\*|\.claude|(\.git|${DOSSIERS_CRITIQUES})(/[^[:space:];&|)<>\`\"']*)?)"
if echo "$CMD" | grep -qE "(^|[;&|\\(\`\"'[:space:]/])rm\s+([^;&|]*\s)?(-[a-zA-Z]*[rR][a-zA-Z]*|--recursive)\s+([^;&|]*\s)?[\"']?(\./|/)?${RM_CIBLE}/?[\"']?([[:space:];&|)<>\`]|\$)"; then
  echo "BLOQUÉ : rm récursif sur la racine, le dépôt ou un dossier critique." >&2
  echo "Supprimer les fichiers individuellement ou demander confirmation." >&2
  exit 2
fi

# [UNIVERSEL] pkill -f / pgrep -f à motif non ancré — -f compare le motif à toute la ligne de
# commande : il attrape des processus étrangers, la session Claude Code comprise (M-HOOKS-09, S56-3)
# Une option placée entre -f et le motif (pgrep -f -l x) ne masque plus le motif ; la valeur d'une
# option courte (-u root, -P 123) n'est pas prise pour le motif (M-HOOKS-10).
PGREP_OPT='(-[a-zA-Z]*[uUPgGstdFOr]\s+[^[:space:]]+|-[a-zA-Z]*[^[:space:]uUPgGstdFOr]|--[^[:space:]]+)'
if echo "$CMD" | grep -qE '(^|[;&|[:space:](`/])pkill\b[^;&|]*\s(-[a-zA-Z0-9]*f[a-zA-Z0-9]*|--full)\b'; then
  echo "BLOQUÉ : pkill -f interdit (motif comparé à toute la ligne de commande)." >&2
  echo "Relever le PID avec un motif ancré (pgrep -f '^motif'), puis kill <PID>." >&2
  exit 2
fi
if echo "$CMD" | grep -qE "(^|[;&|[:space:](\`/])pgrep\b[^;&|]*\s(-[a-zA-Z0-9]*f[a-zA-Z0-9]*|--full)(\s+${PGREP_OPT})*\s+['\"]?[^'\"^[:space:]-]"; then
  echo "BLOQUÉ : pgrep -f avec un motif non ancré par ^." >&2
  echo "Ancrer le motif : pgrep -f '^python3 scripts/x.py'." >&2
  exit 2
fi

# [D-HOOK-01] pip install --break-system-packages — politique apt → snap → venv .venv/
if echo "$CMD" | grep -qE 'pip(3)?\s+install.*--break-system-packages'; then
  echo "BLOQUÉ : pip install --break-system-packages interdit dans ce projet." >&2
  echo "Ordre d'installation : apt → snap → venv .venv/ (jamais de pip système)." >&2
  exit 2
fi

# [D-HOOK-02] pip install hors du venv .venv/ — jamais de pip système
# Le gabarit testait $VIRTUAL_ENV : c'est l'environnement du hook, pas celui de la commande
# (chaque appel Bash part d'un shell neuf) → il bloquait aussi le venv légitime (banc sprint 0).
# On exige donc que la commande elle-même passe par .venv/bin/ (binaire pip/python ou activate).
# Couvre aussi « python3 -m pip install », « -r » et « --user », que le gabarit laissait passer.
# Revue sprint 0 : pip appelé par un chemin (/usr/bin/pip) ou avec version (pip3.12) est détecté.
# Limites connues : « .venv/bin/pip install a && pip install b » passe (exemption sur toute la
# commande) ; « uv pip install » et « cd .venv/bin && ./pip install » sont bloqués (prudence).
if echo "$CMD" | grep -qE '(^|[;&|(`"'"'"'[:space:]/])(pip[0-9.]*|python[0-9.]*\s+-m\s+pip)\s+install\b'; then
  if ! echo "$CMD" | grep -qE '(^|[;&|(`[:space:]])(\./)?\.venv/bin/(pip[0-9.]*|python[0-9.]*|activate)\b'; then
    echo "BLOQUÉ : pip install hors du venv .venv/." >&2
    echo "Passer par .venv/bin/pip (ou source .venv/bin/activate && pip …), après apt puis snap." >&2
    exit 2
  fi
fi

# [D-HOOK-03] npm / npx / yarn — Node n'est pas utilisé (ui_probe.js s'exécute dans un navigateur)
# Élargi par rapport au gabarit (install|add|ci) : toute sous-commande, et npx (l'installateur
# de « npx impeccable » propose de la télémétrie). Motif en position de commande seulement,
# pour ne pas bloquer « grep npm fichier » (position de commande : voir CMDPOS en tête).
if echo "$CMD" | grep -qE "${CMDPOS}(npm|npx|yarn)(\s|\$)"; then
  echo "BLOQUÉ : npm/npx/yarn ne sont pas utilisés dans ce dépôt (D-HOOK-03)." >&2
  exit 2
fi

# [D-HOOK-04] Non activé — aucune donnée écrite par un script ; les fixtures sont gardées par STANDARDS.md §Niveaux de test

# [D-HOOK-07] Non activé — aucun service planifié (ni cron ni timer) n'exécute ce dépôt

# [D-HOOK-08] sudo hors apt / apt-get / snap install — bloqué
# Remplace l'avertissement universel du gabarit (sudo hors apt/snap/systemctl) : la politique du
# dépôt interdit sudo hors apt, avec snap install toléré car c'est le repli prévu après apt.
# Chaque occurrence de sudo en position de commande est examinée, lanceurs compris (CMDPOS :
# « sudo apt update && sudo rm x », « nohup sudo rm x », « time sudo rm x » sont bloqués).
SUDO_USES=$(echo "$CMD" | grep -oE "${CMDPOS}sudo(\s+-[a-zA-Z]+)*\s+[^[:space:];&|]+(\s+[^[:space:];&|]+)?" || true)
if [ -n "$SUDO_USES" ] && \
   echo "$SUDO_USES" | grep -vqE 'sudo(\s+-[a-zA-Z]+)*\s+(apt|apt-get)(\s|$)|sudo(\s+-[a-zA-Z]+)*\s+snap\s+install$'; then
  echo "BLOQUÉ : sudo autorisé seulement pour apt, apt-get et snap install (D-HOOK-08)." >&2
  exit 2
fi

# [D-HOOK-09] Suppression d'une référence distante — un tag publié ne se supprime jamais
# « git push origin --delete v1.0 » ne dit pas si v1.0 est un tag ou une branche : toute
# suppression distante par git push est bloquée (--delete, -d même groupé, refspec « :ref »,
# --mirror et --prune qui suppriment les refs absentes en local), dans le seul segment du push.
# --dry-run n'est pas concerné (\s-…d exige un tiret simple).
if echo "$CMD" | grep -qE "${GIT_PUSH}[^;&|]*(\s(--delete|--mirror|--prune|-[a-zA-Z]*d[a-zA-Z]*)\b|\s:[^[:space:]])"; then
  echo "BLOQUÉ : suppression d'une référence distante (tag ou branche) interdite (D-HOOK-09)." >&2
  echo "Un tag publié ne se supprime pas : publier un nouveau tag." >&2
  exit 2
fi

# ─── AVERTISSEMENTS NON BLOQUANTS ────────────────────────────────────────────
# Ces règles émettent un rappel sans interrompre l'exécution.

# [D-HOOK-09] git tag -d en local — le hook ne peut pas savoir si le tag est déjà publié
if echo "$CMD" | grep -qE 'git\s+tag\b[^;&|]*\s(-d|--delete)\b'; then
  echo "AVERTISSEMENT : suppression de tag local. Vérifier qu'il n'est pas publié : git ls-remote --tags origin" >&2
fi

# [D-HOOK-05] Non activé — aucun secret, pas de .env dans ce dépôt

# [D-HOOK-06] Modification directe de la configuration principale (marketplace) — avertissement
# Ne voit que les commandes Bash : une modification par les outils Edit/Write n'y passe pas.
FICHIER_CONFIG='\.claude-plugin/marketplace\.json'
# Mots bornés (« used » ne contient plus « sed ») ; redirection > ou >> vers le fichier.
if echo "$CMD" | grep -qE "(\b(sed|echo|tee|mv|cp)\b.*|>>?\s*)${FICHIER_CONFIG}"; then
  echo "AVERTISSEMENT : modification directe de .claude-plugin/marketplace.json détectée." >&2
  echo "Règle CLAUDE.md : noter la valeur précédente avant modification, puis valider le JSON." >&2
fi

exit 0
