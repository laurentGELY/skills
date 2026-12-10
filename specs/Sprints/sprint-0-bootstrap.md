Statut : clos — 2026-12-10

# Sprint 0 — Bootstrap SDLC dans un nouveau projet
<!-- Template SDLC v1.2 · Guide opérationnel pour Claude Code · Pas un template à adapter -->

**Type :** Doc
**Taille :** M
**Surface :** Tous les fichiers de gouvernance — zéro code métier
**Risque :** Faible

---

## Contexte

Nouveau projet Claude Code démarrant sans infrastructure SDLC.
Ce sprint installe la gouvernance complète (CLAUDE.md, STANDARDS, wrap-up, PDR template,
ROADMAP, DECISIONS, LESSONS_LEARNED) avant le premier sprint métier.

Objectif : Claude Code peut démarrer une session, lire `CLAUDE.md`,
et exécuter `/wrap-up` sans ambiguïté à la fin de ce sprint.

---

## Comportement actuel → cible

- **Actuel :** repo vide ou sans gouvernance formalisée
- **Cible :** 8 fichiers permanents + 3 fichiers de processus en place,
  tous adaptés au nouveau domaine

---

## Portée

**Inclus :** installation et adaptation des fichiers de gouvernance listés ci-dessous
**Exclu :** tout code métier, toute spec fonctionnelle du nouveau projet

---

## Sources disponibles

Les templates sont dans le Projet Claude.ai "Modèle SDLC" (fichiers 01 à 09).
Ils contiennent des placeholders `[entre crochets]` et des marqueurs « → ADAPTER » entre crochets.

---

## Fichiers à créer — carte complète

### Groupe 1 — Racine du repo

| Destination | Source template | Action |
|-------------|-----------------|--------|
| `CLAUDE.md` | `01-Claude-md-TEMPLATE.md` | **Adapter** : §Rôle · §Démarrage §2 · §Limites bash · §Fichier .env |
| `STANDARDS.md` | `02-STANDARDS-TEMPLATE.md` | **Adapter** : §Carte des étapes (vider) · §Modules partagés (vider) |
| `CHANGELOG.md` | *(créer from scratch)* | **Créer** : header + première entrée Sprint 0 uniquement |

### Groupe 2 — Dossier `docs/`

| Destination | Source template | Action |
|-------------|-----------------|--------|
| `docs/ROADMAP.md` | `05-ROADMAP-TEMPLATE.md` | **Adapter** : placer Sprint 1 en §Now, vider §Next et §Later |
| `docs/DECISIONS.md` | *(créer from scratch)* | **Créer** : header + conventions de préfixes, zéro entrée D-XX |
| `docs/LESSONS_LEARNED.md` | *(créer from scratch)* | **Créer** : §Index vide + format entrée sprint, zéro contenu |
| `docs/DIAGNOSTIC_CMDS.md` | *(créer from scratch)* | **Créer** : header + format, zéro entrée |
| `docs/REMONTEE_SDLC.md` | *(créé par `sdlc-init.sh`)* | **Créer** : 3 sections vides (Entrées · Remontées en attente · Décisions demandées au projet SDLC) — `M-PROC-61` |
| `docs/SESSION_BRIDGE.md` | `03-wrap-up-SKILL-TEMPLATE.md` §Étape 5 | **Créé automatiquement** au premier `/wrap-up` — format accumulatif, entrées en tête |
| `docs/CLAUDE_PROJECT.md` | `sdlc-project-check.sh` | **Généré** par le script — compléter l'avis Claude, valider, commiter |

### Groupe 3 — Dossier `.claude/skills/`

| Destination | Source template | Action |
|-------------|-----------------|--------|
| `.claude/skills/wrap-up/SKILL.md` | `03-wrap-up-SKILL-TEMPLATE.md` | **Adapter** : §Étape 0b (chemins git) · §Étape 6 (nom projet Claude.ai) · déclencheurs §Étape 3 conditionnels |
| `.claude/skills/retrospective/SKILL.md` | `09-retrospective-SKILL-TEMPLATE.md` | **Copier** tel quel — générique, zéro adaptation |
| `.claude/skills/diagnostic/SKILL.md` | *(créer from scratch)* | **Créer** : liste des commandes de diagnostic du nouveau système |
| `.claude/skills/help/SKILL.md` | `11-help-SKILL-TEMPLATE.md` | **Copier** tel quel — générique, zéro adaptation |
| `.claude/skills/reprise/SKILL.md` | `13-reprise-SKILL-TEMPLATE.md` | **Copier** (déposé par `sdlc-init.sh`) — adapter seulement les répertoires de sorties datées de `/reprise init` ; `.claude/reprise.md` au `.gitignore` |

### Groupe 4 — Dossier `specs/`

| Destination | Source template | Action |
|-------------|-----------------|--------|
| `specs/sprint-template.md` | `04-sprint-PDR-TEMPLATE.md` | **Copier** tel quel — générique, zéro adaptation |
| `specs/SPEC.md` | *(créer from scratch)* | **Créer** : structure vide du nouveau domaine (ne pas copier depuis un autre projet) |
| `specs/Sprints/` | — | **Créer** : dossier vide, accueillera les specs de sprints individuels |

### Groupe 5 — Dossier `scripts/` *(optionnel, si Python)*

| Destination | Source | Action |
|-------------|--------|--------|
| `scripts/gen_dependency_map.sh` | Projet A repo | **Copier** tel quel si Python · adapter le glob si autre langage |

### Groupe 6 — Dossier `.claude/hooks/` *(recommandé dès sprint 0)*

| Destination | Source template | Action |
|-------------|-----------------|--------|
| `.claude/hooks/pre-tool-bash.sh` | `08-hooks-TEMPLATE.md` §1 | **Adapter** : activer les sections `[ACTIVER si…]` pertinentes · chmod +x |
| `.claude/settings.json` | `08-hooks-TEMPLATE.md` §2 | **Copier** tel quel |
| `.claude/settings.local.json` | `08-hooks-TEMPLATE.md` §3 | **Créer** vide · ne pas versionner si chemins absolus personnels |
| `.claude/settings.json` (sandbox) | `08-hooks-TEMPLATE.md` §4 | **Optionnel** : si confinement filesystem strict requis · adapter chemins · vérifier prérequis Étape 0 |

**Règle :** chaque section activée dans `pre-tool-bash.sh` → entrée `docs/DECISIONS.md` §D-HOOK-XX dans le même commit.

---

## Plan d'exécution — 9 étapes

### Étape 0 — Prérequis machine sandbox *(optionnel, si confinement natif activé)*

```bash
which bwrap socat
sysctl kernel.apparmor_restrict_unprivileged_userns 2>/dev/null
```

Si le second renvoie `1` → appliquer le fix AppArmor avant de continuer.
Détail : `08-hooks-TEMPLATE.md §4`.

### Étape 1 — Cloner et préparer

```bash
git clone <sdlc-toolkit-repo> sdlc-toolkit
cd <nouveau-projet>
bash /chemin/vers/sdlc-toolkit/sdlc-init.sh "Nom du projet"
```

### Étape 1b — Générer docs/CLAUDE_PROJECT.md

```bash
bash /chemin/vers/sdlc-toolkit/sdlc-project-check.sh "Nom du projet Claude.ai"
# → affiche inventaire + avis Claude → compléter docs/CLAUDE_PROJECT.md avant de continuer
```

### Étape 2 — Vérifier les placeholders résiduels

```bash
grep "\[→ ADAPTER\]\|\[Nom du projet\]\|\[À REMPLIR\]" CLAUDE.md STANDARDS.md
# → zéro résultat attendu (mécaniques ET observabilité complétée)
```

### Étape 3 — Ouvrir Claude Code et compléter la gouvernance

Prompt à utiliser :

```
Le bootstrap mécanique est fait. Complète la gouvernance :
- §Rôle dans CLAUDE.md
- §Limites bash dans CLAUDE.md
- §Démarrage §2 : commandes d'état du système
- specs/SPEC.md : structure du domaine
- .claude/skills/diagnostic/SKILL.md : commandes de diagnostic
- Sections [ACTIVER si…] dans .claude/hooks/pre-tool-bash.sh
  → décider lesquelles activer
  → documenter chaque choix dans docs/DECISIONS.md §D-HOOK-XX

Grep de validation final :
grep "\[→ ADAPTER\]" CLAUDE.md STANDARDS.md .claude/hooks/pre-tool-bash.sh
→ zéro résultat attendu avant le commit.
```

### Étapes 4-9 — Validation et commit

Voir `docs/MODE-OPERATOIRE.html §Initialiser` pour le détail complet
(vérifications, smoke test du hook, commit final).

---

## Critères d'acceptation (9)

1. `grep "SDLC version" CLAUDE.md STANDARDS.md` → affiche vX.Y
2. `grep "\[→ ADAPTER\]" CLAUDE.md STANDARDS.md` → vide
3. `grep "\[À REMPLIR\]" STANDARDS.md` → vide (§Observabilité et §Barre qualité complétées)
4. `echo '{"tool":"bash","input":{"command":"echo ok"}}' | bash .claude/hooks/pre-tool-bash.sh` → exit 0
5. `CHANGELOG.md` contient une entrée Sprint 0
6. `docs/ROADMAP.md` contient Sprint 1 en §Now
7. `docs/DECISIONS.md` existe avec header
8. `.claude/skills/wrap-up/SKILL.md` existe
9. `specs/SPEC.md` existe (structure vide du domaine)
10. `grep "Description\|Fichiers synchronisés" docs/CLAUDE_PROJECT.md` → présent (complété après sdlc-project-check.sh)

---

## Handoff Claude Code

**Fichiers à lire en priorité :**
- Ce fichier (06-PDR-bootstrap.md) — guide complet
- `01-Claude-md-TEMPLATE.md` — source principale à adapter
- `02-STANDARDS-TEMPLATE.md` — source principale à adapter
- `03-wrap-up-SKILL-TEMPLATE.md` — source à copier + adapter §Étape 0b · §Étape 6

**Instructions spécifiques :**
- Exécuter le plan en ordre strict (étape 1 → 9)
- Grep de validation après chaque fichier adapté
- Ne pas créer `specs/SPEC.md` depuis un template — structure from scratch
- Un seul commit final après validation des 8 critères d'acceptation
- Reporter dans ce fichier tout écart au plan (§Corrections ajustées)

---

## §Plan de développement — sprint 0 du dépôt `skills` (2026-12-10)

**Domaine :** recueil de skills Claude Code autonomes, distribués par marketplace
(`.claude-plugin/marketplace.json`, créé au sprint 1) et par copie de dossier. Premier skill : `epure`.

**Modules touchés (gouvernance uniquement) :** `CLAUDE.md` · `STANDARDS.md` · `specs/SPEC.md` ·
`.claude/skills/diagnostic/SKILL.md` · `.claude/skills/wrap-up/SKILL.md` · `.claude/skills/reprise/SKILL.md` ·
`.claude/hooks/pre-tool-bash.sh` · `.claude/hooks/test-pre-tool-bash.sh` (nouveau) · `docs/DECISIONS.md` ·
`docs/ROADMAP.md` · `CHANGELOG.md` · `docs/CLAUDE_PROJECT.md` (généré par `sdlc-project-check.sh`).

**Risques :** regex du hook trop larges (faux blocages) ou trop étroites (contournement) → banc de test
versionné ; `hooks-reference.md` reste la référence du modèle et n'est pas modifié.

**Plan d'exécution :**
1. Hook : D-HOOK-01 tel quel · D-HOOK-02 réécrit (exemption `.venv/bin/`) · D-HOOK-03 élargi à npx ·
   D-HOOK-04/05/07 décidés non activés · D-HOOK-06 avertissement sur `marketplace.json` ·
   D-HOOK-08 sudo hors apt/apt-get/snap install bloqué · D-HOOK-09 suppression de ref distante bloquée.
2. `docs/DECISIONS.md` : une entrée par D-HOOK-01 à 09.
3. `CLAUDE.md` : en-tête, §Rôle, §Limites bash, `.env` N/A, §Démarrage étape 3.
4. `STANDARDS.md` : en-tête, worktree supprimé, règle fixtures, barre qualité, observabilité.
5. `specs/SPEC.md` §1-§5 · `diagnostic/SKILL.md` · `wrap-up` (déclencheurs, projet Claude.ai) · `reprise` (sorties).
6. `ROADMAP` Sprint 1 · `CHANGELOG` · `sdlc-project-check.sh "skills"` → `docs/CLAUDE_PROJECT.md`.
7. Tests A/B, puis commit local unique `chore: bootstrap SDLC v2.0+SDLC-36`.

**Plan de test :**
- A — `grep '\[→ ADAPTER\]\|\[Nom du projet\]\|\[ACTIVER\|\[À REMPLIR\]' CLAUDE.md STANDARDS.md .claude/hooks/pre-tool-bash.sh` → vide ·
  `bash -n .claude/hooks/pre-tool-bash.sh` · `bash .claude/hooks/test-pre-tool-bash.sh` → 0 échec ·
  smoke test du PDR → exit 0 · `grep "Description\|Fichiers synchronisés" docs/CLAUDE_PROJECT.md` → présent.
- B — les 4 blocages universels (push forcé, rm -rf, pkill/pgrep plein-texte) : même exit qu'avant (dans le banc de test).
- C — N/A (aucun code métier).

## §Corrections ajustées

1. Nombre de critères : en-tête « (9) », liste de 10, Handoff « 8 critères » → les 10 sont validés.
2. Smoke test du critère 4 : schéma `{"tool","input"}` ≠ schéma réel `{"tool_name","tool_input"}`
   (`pre-tool-bash.sh:14-15`) → commande lue vide, exit 0 trivial. Ajout du banc `test-pre-tool-bash.sh` au schéma réel.
3. Grep de validation : celui de `MODE-OPERATOIRE.html` (Opération 1), plus strict (`[ACTIVER`, `[Nom du projet]`, hook inclus), est retenu.
4. Groupe 5 `scripts/gen_dependency_map.sh` non copié : source « Projet A repo » non identifiée ; scripts en bibliothèque standard sans imports croisés.
5. Étape 0 (sandbox) non exécutée : optionnelle, non demandée.
6. Gabarit D-HOOK-02 : le test `$VIRTUAL_ENV` porte sur l'environnement du hook, pas de la commande → bloquait le venv légitime (banc d'essai, exit 2) ; réécrit.
7. Le hook analyse le texte brut de la commande : un heredoc qui *mentionne* `pkill -f` est bloqué (observé en session, sprint 0). Contournement : écrire la documentation avec les outils Edit/Write, pas en heredoc bash.
8. Wrap-up §Étape 0b : aucun chemin git propre au dépôt (la référence de session vient de la conversation ou de ROADMAP §Now) → rien à adapter.
9. `sdlc-project-check.sh:55` crée `doc/` au lieu de `docs/` (`mkdir -p doc`) : dossier vide supprimé après le run. Candidat remontée SDLC (avec le point 2), à verser dans `docs/REMONTEE_SDLC.md` au /wrap-up.
10. Wrap-up — revue adversariale (taille M) : 15 constats en couche 1 (sous-agent, diff seul), tous rejoués ; 7 contournements du hook fermés, banc porté de 34 à 54 cas (54/54 OK) ; règles universelles rm -rf / pgrep / entrée illisible et QB-3 différés (`docs/REMONTEE_SDLC.md` 10/12-3, ROADMAP §Next).
11. Wrap-up — décision humaine : `git pull`/`git push` sans force vers origin autorisés (CLAUDE.md §Limites bash), le §Démarrage lançant `git pull origin main`.
12. Remontées 10/12-1 à 3 versées en statut « report à confirmer » : rétrospective humaine RAS, mais ces constats sont la maison des dettes de la revue.

---

## Mise à jour sur projet existant — Sprint SDLC-Sync

> Ce guide est la référence du skill `/sdlc-sync` (`.claude/skills/sdlc-sync/SKILL.md`).
> Pour l'exécution interactive, lancer `/sdlc-sync` dans Claude Code depuis le projet cible.
> Pour le détail opérationnel humain, voir `docs/MODE-OPERATOIRE.html §Mettre à jour un projet existant`.

### Principe

Les projets antérieurs au modèle SDLC générique ont une gouvernance plus riche en tuning
local mais moins complète structurellement. Ce n'est pas une divergence intentionnelle —
le modèle n'existait pas encore. Le SDLC-Sync apporte les sections manquantes sans écraser
le tuning local. **Le tuning local prime toujours.**

### Détection de version

```bash
cat CLAUDE.md Claude.md STANDARDS.md 2>/dev/null | grep "SDLC version" || echo "ABSENT"
```

| Résultat | Situation | Approche |
|----------|-----------|----------|
| `<!-- SDLC version : vX.Y -->` | Projet versionné | Delta vX.Y → courant via tableau compatibilité `07-DECISIONS-SDLC.md` |
| `ABSENT` | Projet antérieur au modèle générique | Delta complet depuis zéro — même règle de tri |

### Règle de tri (étape B du skill)

| Situation | Action |
|-----------|--------|
| Section absente, universelle | Ajouter |
| Section absente, conditionnelle | Vérifier la contrainte, ajouter si pertinent |
| Section présente, formulée différemment | Comparer : migrer si bénéfice net, sinon laisser |
| Tuning local sans équivalent SDLC | Laisser intact — noter comme candidat remontée |

### Traçabilité obligatoire

Entrée `D-SYNC-XX` dans `docs/DECISIONS.md` du projet cible :

```markdown
## D-SYNC-01 · Alignement SDLC vX.Y (ou "antérieur") → vZ.W · [date]

Appliqués    : [liste des sections ajoutées/migrées]
Ignorés      : [liste + raison : contrainte absente / non pertinent]
Laissés      : [tuning local conservé + description]
Remontées ?  : [candidats SDLC_CANDIDATE si trouvés]
```

Puis apposer le marqueur dans `CLAUDE.md` et `STANDARDS.md` :
```
<!-- SDLC version : vZ.W · aligné le JJ/MM/AAAA -->
```
