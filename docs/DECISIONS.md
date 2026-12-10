<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# DECISIONS

Registre exhaustif des décisions architecturales du projet.
Format : ID · Décision retenue · Alternative écartée · Justification

---

## Conventions

| Préfixe | Domaine |
|---------|---------|
| D-ARCH  | Architecture globale |
| D-PROC  | Procédures développement |
| D-OBS   | Observabilité |
| D-HOOK  | Hooks Claude Code |
| D-SYNC  | Alignements SDLC-Sync |

---

## Hooks — décisions du sprint 0 (2026-12-10)

Banc de test : `bash .claude/hooks/test-pre-tool-bash.sh` → 34/34 OK au sprint 0.

## D-HOOK-01 · `pip install --break-system-packages` bloqué · activé
- **Retenu :** blocage (`exit 2`), bloc du gabarit repris tel quel.
- **Écarté :** laisser pip système possible avec avertissement.
- **Justification :** politique d'installation apt → snap → venv `.venv/` (ignoré par git), jamais de pip système.

## D-HOOK-02 · `pip install` hors du venv `.venv/` bloqué · activé, réécrit
- **Retenu :** bloque `pip`/`pip3 install` et `python3 -m pip install`, sauf si la commande passe par `.venv/bin/` (pip, python ou activate).
- **Écarté :** le test `$VIRTUAL_ENV` du gabarit. Il lit l'environnement du hook, pas celui de la commande : il bloquait `source .venv/bin/activate && pip install …` et `.venv/bin/pip install …` (exit 2 observé au banc du sprint 0), et son motif `install\s+[^-]` laissait passer `-r` et `--user`.
- **Justification :** même politique que D-HOOK-01. Limite connue : `.venv/bin/pip install a && pip install b` passe.

## D-HOOK-03 · npm, npx, yarn bloqués · activé, élargi
- **Retenu :** blocage de toute sous-commande npm/npx/yarn en position de commande.
- **Écarté :** le motif du gabarit, limité à `install|add|ci`, qui ne couvrait pas `npx`.
- **Justification :** Node n'est pas utilisé ; `ui_probe.js` s'exécute dans un navigateur. `npx impeccable` est interdit nommément : son installateur propose de la télémétrie.

## D-HOOK-04 · Écriture directe dans des fichiers de données protégés · non activé
- **Justification :** aucun script n'écrit de données. Les fixtures `tests/*/fixtures/` sont des entrées de référence, gardées par une règle de `STANDARDS.md` §Niveaux de test, pas par un hook.

## D-HOOK-05 · Accès direct à `.env` · non activé
- **Justification :** aucun secret, pas de `.env` dans ce dépôt.

## D-HOOK-06 · Modification directe de `.claude-plugin/marketplace.json` · activé en avertissement
- **Retenu :** avertissement non bloquant quand une commande Bash (`sed`, `echo`, `tee`, `cat >`, `mv`, `cp`) vise le fichier.
- **Écarté :** blocage, qui gênerait les mises à jour légitimes du catalogue.
- **Justification :** configuration principale du dépôt (créée au sprint 1) ; rappelle de noter la valeur précédente et de valider le JSON. Limite : les outils Edit/Write ne passent pas par ce hook.

## D-HOOK-07 · Changement de branche dans la copie principale · non activé
- **Justification :** aucun service planifié (ni cron ni timer) n'exécute ce dépôt.

## D-HOOK-08 · `sudo` hors apt, apt-get et snap install bloqué · nouveau, remplace un avertissement universel
- **Retenu :** blocage de toute occurrence de sudo autre que `sudo apt …`, `sudo apt-get …` et `sudo snap install`.
- **Écarté :** l'avertissement universel du gabarit (sudo hors apt/snap/systemctl, non bloquant, première occurrence seulement).
- **Justification :** la politique du dépôt interdit sudo hors apt ; `snap install` est toléré car c'est le repli prévu après apt (choix validé par l'humain le 2026-12-10).

## D-HOOK-09 · Suppression d'une référence distante bloquée · nouveau
- **Retenu :** blocage de `git push … --delete|-d|:ref` ; avertissement sur `git tag -d` local.
- **Écarté :** bloquer seulement les tags, car `git push origin --delete v1.0` ne dit pas si `v1.0` est un tag ou une branche.
- **Justification :** la suppression d'un tag publié est interdite (choix validé par l'humain le 2026-12-10). Le hook ne peut pas savoir si un tag local est publié : avertissement seulement.
