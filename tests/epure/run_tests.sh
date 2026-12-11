#!/bin/bash
# Tests de non-régression du skill epure.
# Usage (depuis la racine du dépôt skills) : bash tests/epure/run_tests.sh [chemin/du/skill]
# Défaut : skills/epure. Sortie : une ligne par cas, puis un total ; exit 1 si un cas échoue.
# Les seuils viennent des mesures de la v1.2.0 (indices : brouillons IA 140-243, textes humains 0).

set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
SKILL="${1:-skills/epure}"
S="$(cd "$SKILL" && pwd)/scripts"
F="$HERE/fixtures"
PY="python3 -I"
pass=0; fail=0; skip=0

ok()   { echo "  ok    $1"; pass=$((pass+1)); }
ko()   { echo "  ÉCHEC $1"; fail=$((fail+1)); }
sk()   { echo "  saut  $1"; skip=$((skip+1)); }

index_of() { $PY "$S/slop_scan.py" "$1" --format json | $PY -c "import json,sys; print(json.load(sys.stdin)['index'])"; }
gt() { $PY -c "import sys; sys.exit(0 if float('$1') > float('$2') else 1)"; }
lt() { $PY -c "import sys; sys.exit(0 if float('$1') < float('$2') else 1)"; }
expect_exit() { # attendu commande...
  local want="$1"; shift
  "$@" >/dev/null 2>&1; local got=$?
  [ "$got" = "$want" ]
}

echo "epure — tests ($SKILL)"

echo "slop_scan"
for f in fr_slop.md en_slop.md fr_slop.docx; do
  i=$(index_of "$F/$f"); gt "$i" 100 && ok "$f indice $i > 100" || ko "$f indice $i (attendu > 100)"
done
if command -v pdftotext >/dev/null 2>&1 || $PY -c "import pypdf" 2>/dev/null; then
  i=$(index_of "$F/fr_slop.pdf"); gt "$i" 100 && ok "fr_slop.pdf indice $i > 100" || ko "fr_slop.pdf indice $i (attendu > 100)"
else
  sk "fr_slop.pdf (ni pdftotext ni pypdf)"
fi
for f in fr_human.md en_human.md fr_mixed.epure.md; do
  i=$(index_of "$F/$f"); lt "$i" 6 && ok "$f indice $i < 6" || ko "$f indice $i (attendu < 6)"
done
expect_exit 2 $PY "$S/slop_scan.py" "$F/fr_slop.md" --fail-above 15 && ok "--fail-above 15 → exit 2" || ko "--fail-above 15 (attendu exit 2)"
rules_of() { $PY "$S/slop_scan.py" "$1" --format json | $PY -c "import json,sys; print(' '.join(sorted({f['rule'] for f in json.load(sys.stdin)['findings'] if f['weight'] > 0})))"; }
got=" $(rules_of "$F/fr_slop.md") "
for r in fr-residu-aide fr-residu-hesitez fr-ouverture fr-non-seulement fr-il-ne-sagit-pas fr-anglicisme-sens fr-anglicisme-adresser fr-mois-majuscule fr-participe fr-copule; do
  case "$got" in *" $r "*) ok "fr_slop.md : $r";; *) ko "fr_slop.md : $r absent";; esac
done
got=" $(rules_of "$F/en_slop.md") "
for r in en-residue-praise en-residue-offer en-its-not-x-its-y en-generic-ending en-ing-tail en-copula; do
  case "$got" in *" $r "*) ok "en_slop.md : $r";; *) ko "en_slop.md : $r absent";; esac
done

echo "diff_spans"
expect_exit 0 $PY "$S/diff_spans.py" "$F/fr_mixed.md" "$F/fr_mixed.epure.md" --strict && ok "retouche chirurgicale acceptée" || ko "retouche chirurgicale refusée"
expect_exit 1 $PY "$S/diff_spans.py" "$F/fr_slop.md" "$F/fr_slop.humanized.md" --strict && ok "réécriture signalée" || ko "réécriture non signalée"
warn=$($PY "$S/diff_spans.py" "$F/tone_orig.md" "$F/tone_bad.md" --format json | $PY -c "import json,sys; print(' | '.join(json.load(sys.stdin)['warnings']))")
for w in "brings nous" "brings vous" "adds '!'" "words longer than the span"; do
  case "$warn" in *"$w"*) ok "tone_bad : alerte « $w »";; *) ko "tone_bad : alerte « $w » absente";; esac
done
expect_exit 0 $PY "$S/diff_spans.py" "$F/tone_orig.md" "$F/tone_ok.md" --strict && ok "retouche sans changement de ton acceptée" || ko "retouche sans changement de ton refusée"

echo "preservation_check"
expect_exit 0 $PY "$S/preservation_check.py" "$F/fr_mixed.md" "$F/fr_mixed.epure.md" --strict && ok "aucun fait perdu ni ajouté" || ko "faux positif de préservation"
expect_exit 1 $PY "$S/preservation_check.py" "$F/fr_slop.md" "$F/fr_rewrite.md" --strict && ok "chiffres inventés détectés" || ko "chiffres inventés non détectés"

echo "ui_scan"
rules=$($PY "$S/ui_scan.py" "$F/ui_slop.tsx" --format json | $PY -c "import json,sys; r=json.load(sys.stdin); print(len(r['findings']), ' '.join(sorted({f['rule'] for f in r['findings']})))")
n=${rules%% *}
gt "$n" 19 && ok "ui_slop.tsx : $n constats" || ko "ui_slop.tsx : $n constats (attendu ≥ 20)"
for r in gradient-text tw-ai-gradient ui-placeholder overused-font; do
  case " $rules " in *" $r "*) ok "ui_slop.tsx : $r";; *) ko "ui_slop.tsx : $r absent";; esac
done
rules=$($PY "$S/ui_scan.py" "$F/ui_slop.html" --format json | $PY -c "import json,sys; r=json.load(sys.stdin); print(' '.join(sorted({f['rule'] for f in r['findings']})))")
for r in css-ai-gradient coloured-glow bounce; do
  case " $rules " in *" $r "*) ok "ui_slop.html : $r";; *) ko "ui_slop.html : $r absent";; esac
done

echo "hook_post_edit"
hook() { echo "{\"cwd\":\"$F\",\"hook_event_name\":\"PostToolUse\",\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$F/$1\"}}" | $PY "$S/hook_post_edit.py" >/dev/null 2>&1; echo $?; }
[ "$(hook fr_slop.md)" = 2 ] && ok "texte sloppy → exit 2" || ko "texte sloppy (attendu exit 2)"
msg=$(echo "{\"cwd\":\"$F\",\"tool_input\":{\"file_path\":\"$F/fr_slop.md\"}}" | $PY "$S/hook_post_edit.py" 2>&1)
case "$msg" in *"Clôture de chatbot"*) ok "message du hook cite le motif";; *) ko "message du hook sans le motif attendu";; esac
[ "$(hook fr_human.md)" = 0 ] && ok "texte humain → exit 0" || ko "texte humain (attendu exit 0)"

echo "Total : $pass ok · $fail échec(s) · $skip saut(s)"
[ "$fail" -eq 0 ]
