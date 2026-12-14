<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# DIAGNOSTIC_CMDS

Archive des commandes ayant localisé ou résolu un problème.
Alimenté à chaque /wrap-up (Étape 3 — obligatoire).

---

## Format

```
## Symptôme : <description>
Date : JJ/MM/AAAA
Commande : <commande exacte>
Résultat observé : <ce qu'on a vu>
Conclusion : <ce que ça a confirmé ou infirmé>
```

---

## Symptôme : une règle du hook bloque ou laisse passer une commande de façon inattendue
Date : 10/12/2026
Commande : écrire la commande à tester dans un fichier (outil Write — un texte interdit dans la ligne Bash serait bloqué par le hook lui-même), puis
`python3 -c 'import json,sys;print(json.dumps({"tool_name":"Bash","tool_input":{"command":sys.argv[1]}}))' "$(cat <fichier>)" | bash .claude/hooks/pre-tool-bash.sh; echo "rc=$?"`
Résultat observé : rc=0 pour `git -C . push --force`, `nohup sudo rm …`, `/usr/bin/pip install …` (avant durcissement)
Conclusion : contournements confirmés, corrigés et ajoutés au banc `.claude/hooks/test-pre-tool-bash.sh`.

## Symptôme : un bloc de règles du gabarit à tester avant de l'activer
Date : 10/12/2026
Commande : copie du hook dans le bac à sable, blocs décommentés par `awk` (seulement après la ligne « → Documenter »), puis le même envoi JSON que ci-dessus
Résultat observé : gabarit D-HOOK-02 → exit 2 sur `.venv/bin/pip install pypdf`
Conclusion : le test `$VIRTUAL_ENV` lit l'environnement du hook, pas celui de la commande (D-HOOK-02).

## Symptôme : le test rapide du hook passe mais ne prouve rien
Date : 10/12/2026
Commande : `printf 'pas du json' | bash .claude/hooks/pre-tool-bash.sh; echo "rc=$?"`
Résultat observé : rc=0, aucun message
Conclusion : une entrée illisible donne une commande vide et exit 0 ; un test rapide doit inclure un cas qui doit être bloqué (exit 2).
→ Mise à jour 14/12/2026 (sprint 2) : depuis le hook 1.3.0, la même commande donne rc=2 et « BLOQUÉ : entrée du hook illisible » (`M-HOOKS-10` du modèle SDLC).

## Symptôme : le hook est-il à niveau avec le modèle SDLC ?
Date : 14/12/2026
Commande : `bash ../SDLC/sdlc-inventaire.sh .. | grep -F '| `skills` | dépôt |'`
Résultat observé : `2/6 · témoins OK` avant le sprint 2, `6/6 · témoins OK` après
Conclusion : moins de 6/6 = un contournement connu du modèle passe encore ; comparer les blocs `[UNIVERSEL]` du hook à `.claude/hooks/hooks-reference.md` §1.

## Symptôme : le manifeste de marketplace est-il valide et installable ?
Date : 11/12/2026
Commande : `claude plugin validate . --strict; echo "exit=$?"` puis, dans un HOME jetable : `H=$(mktemp -d); (export HOME=$H; claude plugin marketplace add ./ && claude plugin install epure@skills && claude plugin details epure@skills); rm -rf $H`
Résultat observé : `✔ Validation passed`, exit 0 ; `Skills (1) epure`, cache = dossier `skills/epure/` seul ; une copie cassée (sans `owner`, source `../`) → 3 erreurs, exit 1
Conclusion : format du manifeste confirmé sans toucher à la configuration réelle de l'utilisateur ; la validation seule ne détecte pas un dossier source manquant (doc officielle), d'où l'installation jetable.
