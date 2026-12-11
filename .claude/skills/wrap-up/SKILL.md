---
name: wrap-up
description: Clôture de sprint. Utiliser quand l'utilisateur dit « clôture », « wrap-up », « fin de sprint », ou quand les tests A et B du sprint sont verts.
---
# wrap-up — SKILL
<!-- Template SDLC v2.5 · Destination : .claude/skills/wrap-up/SKILL.md dans le repo cible -->
<!-- Adapter uniquement les sections marquées [→ ADAPTER] -->

Procédure de clôture de sprint. Exécuter dans l'ordre strict.
Ne pas sauter d'étape, même pour un sprint Doc ou Spike.

**Principe d'exécution** : Claude fait le travail et rapporte ce qu'il a fait.
Ne pas poser de questions quand l'information est accessible dans la conversation
ou les fichiers. La seule vraie question utilisateur est la rétrospective (Étape 1).
Toutes les autres étapes sont auto-exécutées avec rapport de résultat.

---

## Étape 0 — Bilan de session

### 0a. Lire la mémoire sprint
```bash
cat .claude/sprint-memory.md 2>/dev/null || echo "— aucun fichier mémoire"
```
Si le fichier existe → source de vérité prioritaire `[✓ mémoire]` pour reconstruire le bilan.
Les entrées `EN ATTENTE [humain]` (QUESTION et BLOQUANT) deviennent des action items prioritaires.

**Second output — Synthèse signaux rétrospectifs** (si sprint-memory non vide) :
Extraire et résumer en 3 bullets maximum les entrées pertinentes :
- `PIVOT` — tout changement de plan survenu dans le sprint
- `BLOQUANT EN ATTENTE [humain]` — tout bloquant non résolu en fin de sprint
- `HOOK_CANDIDATE` / `[CONF: FAIBLE]` — action risquée non bloquée ou analyse à faible confiance
Afficher ce bloc avant les questions de §Étape 1 comme contexte — pas comme réponses suggérées.
Si aucun signal pertinent → confirmer "✅ Aucun signal rétrospectif notable".

### 0b. Identifier la référence de session
Chercher dans la conversation le document de référence initial (PRD uploadé,
objectifs énoncés, liste de tâches du sprint). Si absent, utiliser `docs/ROADMAP.md §Now`.

### 0c. Ancrer sur git
Exécuter directement (pas de copier-coller demandé à l'utilisateur) :
```bash
git diff --stat HEAD
git status
```
Si la commande réussit → source de vérité primaire `[✓ git]`.
Si elle échoue (repo non-git, environnement restreint) → fallback : demander
à l'utilisateur de coller le résultat manuellement ; si toujours absent →
inférer depuis la conversation `[~ chat]` avec avertissement explicite.
Ne jamais bloquer le wrap-up sur cette étape.

**Garde-fou traçabilité (`M-PROC-44`, `LL-T08`) :** comparer l'ampleur du
diff au contenu de `.claude/sprint-memory.md` :
```bash
wc -l .claude/sprint-memory.md 2>/dev/null  # 2 = en-tête seul, aucune entrée
git diff --stat HEAD | tail -1
```
Si `sprint-memory.md` ne contient que son en-tête (2 lignes) **et** que le
diff touche ≥ 3 fichiers ou ≥ 50 lignes → signaler explicitement dans
`DETTE / EFFETS DE BORD` du bilan §0d : `⚠️ sprint-memory.md réduit à son
en-tête malgré un diff de N fichiers/M lignes — décisions probablement non
tracées en session (LL-T08)`. Non bloquant — un rappel, pas un HALT.

### 0d. Produire le bilan structuré

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 BILAN SESSION — [date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Référence : [doc ou objectifs du sprint]

FAIT
✅ [item] [✓ git / ~ chat]

PARTIEL
🔶 [item] — ce qui manque

NON FAIT / REPORTÉ
❌ [item] — raison si connue
📌 [item] — à planifier prochain sprint

BLOQUANTS
🔴 [décision attendue] — de qui

HORS SCOPE (fait mais non prévu)
➕ [item] — impact éventuel

DETTE / EFFETS DE BORD
⚠️  [modification non prévue avec impact potentiel] → maison : [garde <test|hook> | reprise.md <action datée> | ROADMAP <ligne> · observé par : <qui>]

Objectifs réalisés : X / Y
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Maison des dettes** (`M-PROC-56`) — chaque ligne `⚠️` cite sa maison, par ordre de préférence :
(1) garde automatique (test, hook) qui échoue quand le risque se matérialise ; (2) action de
`.claude/reprise.md` avec déclencheur daté et vérifiable (R4 de `/reprise`) ; (3) ligne ROADMAP avec
déclencheur observable **et** observateur nommé (`observé par :`). Une dette sans maison, ou observée
par « personne », bloque la clôture comme une entrée LESSONS manquante. Une surveillance s'écrit dans
sa seule maison, ailleurs un renvoi ; avant de la clore ou de la reconduire : `grep -rn "<libellé>" .`
de toutes ses mentions. Un déclencheur qui cite une ligne de log la relève d'abord dans le code
(`fichier:ligne`).

### 0e. Revue objectif sprint

À partir de la spec sprint (§Objectif ou §Critères d'acceptation) et du git diff (`[✓ git]` ou `[~ chat]`) :

```
OBJECTIF PDR    : [objectif énoncé dans la spec sprint]
RÉSULTAT CONSTATÉ : [état livré — croisé avec le bilan §0d et le diff git]
VERDICT         : ATTEINT / PARTIEL / NON ATTEINT
Justification   : [citer ≥ 1 critère d'acceptation de la spec + son état observé dans le diff git]
```

Règle : un "fait à 90%" sans critère d'acceptation coché n'est pas ATTEINT.
Le verdict est ancré sur la spec et le diff git — pas sur une impression de session.

**Reste pour clore (`.claude/reprise.md`, M-PROC-55) :** si le bloc du sprint dans la reprise a encore
une case `[ ]` dans « Reste pour clore » autre que `wrap-up` (statut *clôturable* de `/reprise`) → refuser la clôture, citer les cases ouvertes, et ne
continuer que sur confirmation explicite de l'humain.

---

### 0f. Adversarial Review *(conditionnel — Taille M/L uniquement)*

**Déclenchement :** vérifier la Taille du sprint dans l'en-tête du PDR
(`specs/Sprints/sprint-N-slug.md`). Si XS ou S → confirmer explicitement
"✅ Adversarial Review — Taille XS/S, non applicable" et passer à §Étape 1.

**Si Taille M ou L → exécuter les 2-3 couches suivantes :**

**Couche 1 — Blind Hunter (toujours)**
Relire uniquement `git diff` du sprint, sans rouvrir le fil de conversation
ni présumer du contexte déjà discuté. Chercher : bugs évidents, incohérences,
code mort, edge cases visibles dans le diff seul.
- Si le mode Agent (sous-agent Claude Code) est disponible → déléguer cette
  passe à un sous-agent qui ne reçoit que `git diff` en entrée (vraie cécité,
  cohérent avec le seuil de délégation `CLAUDE.md §Tokens`).
- Sinon → discipline simulée : déclarer explicitement
  "Relecture en cécité simulée — fil de conversation ignoré pour cette passe."

**Couche 2 — Edge Case Hunter (toujours)**
Relecture du même diff avec accès complet au projet (specs, code existant,
conventions `STANDARDS.md`). Chercher : edge cases liés au contexte projet,
régressions potentielles sur modules existants, divergence avec les
conventions établies.

**Couche 3 — Acceptance Auditor (conditionnel — module partagé touché)**
Même déclencheur que le niveau de test B (`STANDARDS.md §Modules partagés`).
Si applicable : relire le diff contre la spec complète du PDR sprint —
vérifier que chaque critère d'acceptation est *réellement* satisfait, pas
seulement vraisemblable.

**Triage — pour chaque finding des couches exécutées :**
```
🔴 décision_requise — ambigu, nécessite arbitrage humain avant de continuer
🟡 patch          — fix trivial, applicable immédiatement avant commit
🔵 différé        — valide mais hors scope de ce sprint → docs/ROADMAP §Later
                     ou docs/LESSONS_LEARNED
⚪ écarté         — faux positif ou non pertinent — noter pourquoi
```

**Format de sortie :**
```
🔍 ADVERSARIAL REVIEW — Sprint [N] · Taille [M/L]
Couche 1 : [N findings]
Couche 2 : [N findings]
Couche 3 : [N findings / N/A — module partagé non touché]

🔴 [finding] → bloquant avant commit
🟡 [finding] → appliqué : [description du patch]
🔵 [finding] → ajouté à [docs/ROADMAP §Later / docs/LESSONS_LEARNED]
⚪ [finding] → raison : [...]
```

**Règle :** si ≥ 1 finding `🔴 décision_requise` → ne pas committer avant
résolution ou aval explicite de l'humain sur ce point précis.
Si zéro finding sur toutes les couches exécutées → confirmer explicitement
"✅ Adversarial Review — RAS, [N] couches passées."

---

## Étape 1 — Question rétrospective

*Contexte : utiliser la synthèse des signaux produite en §0a (PIVOT · BLOQUANT · HOOK_CANDIDATE / CONF FAIBLE) pour formuler l'avis éclairé ci-dessous.*

Lire l'index `docs/LESSONS_LEARNED.md` §Index des patterns.
Formuler un avis éclairé : ce sprint confirme-t-il un pattern connu ?

Poser les trois questions en un seul bloc — attendre la réponse humaine avant de continuer :

**"Qu'est-ce qui s'est bien ou mal passé dans ce sprint ?"**

**"Y a-t-il eu une action risquée, une hésitation sur une commande, ou une règle
appliquée manuellement que Claude Code aurait dû bloquer automatiquement ?"**
*(Si oui → sera capturé comme `[HOOK_CANDIDATE]` à l'étape 2)*

**"Y a-t-il quelque chose dans ce sprint qui devrait changer le modèle SDLC lui-même —
un template, une procédure, un invariant ?"**
*(Si oui → sera capturé comme `[SDLC_CANDIDATE]` dans la file `docs/REMONTEE_SDLC.md` à l'étape 2 — `M-PROC-61`)*

---

## Étape 2 — Entrée Lessons Learned

Ajouter une entrée dans `docs/LESSONS_LEARNED.md` §Entrées par sprint.

Format obligatoire (5 lignes max) :
```
### Sprint N — JJ/MM/AAAA — [Titre]
**Code :** [observations techniques — ou "RAS"]
**Processus :** [observations de processus — ou "RAS"]
**Lien pattern :** [confirme P-XX / infirme P-XX / aucun]
**Action proposée :** [action + destination (ex: CLAUDE.md §X)] → décision : [en attente]
**Hook candidat :** [HOOK_CANDIDATE] [description action risquée] → ligne bash : `[commande grep/pattern]` — décision : [en attente]
**SDLC candidat :** → docs/REMONTEE_SDLC.md [SDLC_CANDIDATE] JJ/MM-N — [titre]
```

Le champ `**Hook candidat :**` est optionnel — n'inclure que si l'Étape 1 a produit une réponse positive sur la 2e question.
Le champ `**SDLC candidat :**` est optionnel — n'inclure que si l'Étape 1 a produit une réponse positive sur la 3e question.
Il ne garde qu'un renvoi (`→ docs/REMONTEE_SDLC.md [SDLC_CANDIDATE] JJ/MM-N`) : le contenu va dans la file.

**File de remontées `docs/REMONTEE_SDLC.md`** (`M-PROC-61` · variante locale `doc/`) — chaque nouveau
candidat y ajoute une entrée `[SDLC_CANDIDATE] JJ/MM-N — titre`, puis 2 à 4 lignes : constat (avec
preuve : commit, fichier, incident) · fichier cible du modèle · nature (règle, contrôle, procédure) ·
proposition ; et une ligne au tableau « Remontées en attente » (statut : à reporter). La file a
3 sections : entrées · « Remontées en attente » (à reporter · report à confirmer · non tranché
localement) · « Décisions demandées au projet SDLC ». Absente → la créer avec ces 3 sections.
Omettre les lignes entières si RAS.

---

## Étape 2b — Corrections ajustées vs spec

Si ≥ 1 correction ajustée par rapport à la spec initiale :
Ajouter un bloc dans l'entrée CHANGELOG du sprint :

```
**Corrections ajustées vs spec** — [description de la divergence et raison]
  - Fichiers à relire dans Claude.ai : [si applicable]
```

---

## Étape 3 — Mise à jour documentation

### Obligatoire à chaque sprint

**`CHANGELOG.md`** — nouvelle entrée :
```
## [X.Y] — AAAA-MM-JJ · Sprint N · [Titre]
- **`fichier.py` vX.Y** : [description modification]
- **Tests** : [résultat]
```
Règles format : zéro `###` dans les entrées · bullets plats · **bold** pour noms de fichiers.

**`docs/ROADMAP.md`** — mettre à jour :
- Sprint complété → déplacer en §Historique
- §Now → prochain sprint ou "— En attente"
- §Next / §Later → ajuster si nécessaire

**`docs/DIAGNOSTIC_CMDS.md`** — obligatoire, auto-exécuté :
Relire la conversation. Extraire toute commande utilisée ou affinée ce sprint.
Ajouter si nouvelle. Si aucune commande nouvelle : confirmer explicitement "✅ DIAGNOSTIC_CMDS — RAS".

**`specs/Sprints/sprint-N-slug.md`** — obligatoire, auto-exécuté :
Vérifier que le fichier existe (créé en étape 4a du démarrage).
Si absent : signaler l'anomalie explicitement — `⚠️ specs/Sprints/sprint-N-slug.md absent`.
Si présent : compléter la section §Corrections ajustées vs spec si ≥ 1 divergence par rapport à la spec initiale.
Si aucune divergence : confirmer explicitement "✅ spec sprint — aucune correction ajustée".
Enforcement placeholders résiduels :
```bash
grep -En "\[À REMPLIR\]|\[ \]|\[→ ADAPTER\]|TBD|à implémenter plus tard|gestion d'erreur appropriée|cas limites appropriés|similaire à la tâche" specs/Sprints/sprint-N-slug.md \
  && echo "⚠️ placeholders résiduels — corriger avant commit" \
  || echo "✅ spec propre"
```
Résultat attendu : `✅ spec propre`. Une ligne `⚠️` est une erreur bloquante.

### Nettoyage artefacts — auto-exécuté, rapporter le résultat

**Artefacts périmés (Q1) :**
Lire `git diff --name-only HEAD` pour obtenir les fichiers touchés ce sprint.
Dans chacun de ces fichiers, chercher les marqueurs `[ ]`, `[À FAIRE]`, `[sprint dédié]`.
Si le sprint résout l'item → cocher/nettoyer dans le fichier source.
Rapporter :
```
🧹 NETTOYAGE ARTEFACTS
✅ [fichier] ligne [N] — [marqueur] coché
— aucun marqueur périmé trouvé dans les fichiers touchés
```

**Marqueur de spec et purge de la reprise (M-PROC-55) :**
```bash
SPEC=specs/Sprints/sprint-<N>-<slug>.md
sed -i "1s/^Statut : ouvert\$/Statut : clos — $(date +%Y-%m-%d)/" "$SPEC" && head -1 "$SPEC"
REPRISE="$(git worktree list --porcelain | sed -n '1s/^worktree //p')/.claude/reprise.md"
# <ID> = identifiant du sprint tel qu'écrit dans le bloc (ex. S12, SDLC-33)
grep -n "^### <ID> " "$REPRISE" 2>/dev/null || echo "— aucun bloc de reprise pour ce sprint"
```
Attendu : `Statut : clos — AAAA-MM-JJ` (date du commit de wrap-up). Supprimer le bloc du sprint dans
`$REPRISE` (règle R3 de `/reprise`) après avoir versé dans la spec ce qui n'y figure pas encore.

**Décisions évoluées (Q2) :**
Lire `docs/DECISIONS.md`. Identifier les entrées existantes liées au travail de ce sprint.
Si une décision existante a évolué → ajouter un sous-bloc sous l'entrée originale :
`→ Mise à jour [date] : [description de l'évolution]`
Ne jamais réécrire l'entrée source — préserver l'historique.
Rapporter :
```
📋 DECISIONS.md
✅ §[titre décision] — sous-bloc "→ Mise à jour" ajouté
— aucune décision existante impactée
```

**Règle de doc mécanisable** (`M-PROC-57`) — une règle « si X change, mettre à jour Y » dont X est
détectable (fichier ajouté, clé modifiée) s'applique par un test pre-commit (`hooks-reference.md`
§pre-commit git, squelette d'inventaire), pas seulement ici. Une telle règle appliquée à la main pendant
ce wrap-up → `[HOOK_CANDIDATE]`.

### Conditionnels (déclencher si applicable)

| Condition | Action |
|-----------|--------|
| Nouvelle décision architecturale | Nouvelle entrée dans `docs/DECISIONS.md` |
| Comportement système modifié | Mettre à jour `specs/SPEC.md` |
| Module partagé ajouté/supprimé/renommé | Mettre à jour `STANDARDS.md` §Modules partagés — même commit |
| Entrée `[CLOS]` dans `docs/SESSION_BRIDGE.md`, ou > 5 entrées sans nettoyage | Nettoyer `docs/SESSION_BRIDGE.md` — supprimer les entrées `[CLOS]` · avertir si > 5 sans nettoyage |
| Nouveau fichier de gouvernance créé ce sprint (`.claude/`, `docs/`, `specs/`) | Vérifier `docs/CLAUDE_PROJECT.md` — noter les fichiers manquants → §Étape 6 |
| Template de skill modifié ce sprint (`03-wrap-up`, `09-retrospective`, etc.) | Répercuter les mêmes changements dans `.claude/skills/<skill>/SKILL.md` — même commit |
| Skill distribué ajouté, renommé ou supprimé | Mettre à jour `.claude-plugin/marketplace.json` et `specs/SPEC.md` §1/§3 — même commit · donner à l'humain la commande `/plugin` de vérification et son résultat attendu |
| Fichier d'un skill distribué modifié | Commandes QB-1, QB-2, QB-3 de `STANDARDS.md` §Barre qualité → vertes avant le commit |
| Fixture modifiée (`tests/*/fixtures/`) | Décision `D-…` dans `docs/DECISIONS.md` + seuils du test mis à jour — même commit |
| `.claude/hooks/pre-tool-bash.sh` modifié | `bash .claude/hooks/test-pre-tool-bash.sh` → `RÉSULTAT : N/N OK` · cas ajouté pour la nouvelle règle · entrée `D-HOOK-XX` |

---

## Étape 3.5 — Vérification pré-commit

```bash
git diff --stat          # uniquement les fichiers attendus
git status               # rien d'oublié, rien d'en trop
```

Si `sdlc-validate.sh` existe à la racine du repo (présent uniquement dans le
repo modèle SDLC — un projet cible n'a ni le script ni les fichiers `0X-*`
qu'il vérifie) : l'exécuter. Son résultat (N/M, code de sortie) remplace la
ligne `**Tests**` du `CHANGELOG.md` — `N/A (gouvernance uniquement)` n'est
plus une réponse valide pour un sprint touchant les fichiers du modèle.
Si `tests/sdlc-validate-test.sh` existe aussi (même condition — repo modèle
uniquement) : `bash tests/sdlc-validate-test.sh`, à chaque wrap-up, résultat
(N/N cas) dans la même ligne `**Tests**`. Idem pour `tests/sdlc-init-test.sh`
(bootstrap jetable : le projet reçoit les mécanismes promis — `M-ARCH-10`).
Absents dans un projet cible : ne pas bloquer, passer à la checklist.

Checklist :
- [ ] CHANGELOG : version +0.1 cohérente avec la précédente
- [ ] Chaque total cité dans l'entrée CHANGELOG et dans SESSION_BRIDGE relancé par sa commande (`LL-T14`)
- [ ] ROADMAP : aucun sprint futur écrasé
- [ ] Tests : niveau A passé (obligatoire), B si module partagé touché
- [ ] DoD : `STANDARDS.md §Definition of Done` vérifiée (en plus des critères
      d'acceptation du sprint, jamais à leur place)
- [ ] Zéro fichier hors portée dans le diff
- [ ] Bilan session (Étape 0) cohérent avec le diff git

---

## Étape 4 — Commit

Format : `type(module): résumé court`

Types valides : `feat` · `fix` · `refactor` · `tuning` · `docs` · `chore` · `test`

Corps du commit :
```
- [changement 1]
- [changement 2]
- Tests : [résultat niveau A] · [résultat niveau B si applicable]
```

**Après confirmation du commit — supprimer la mémoire sprint :**
```bash
rm -f .claude/sprint-memory.md && echo "✅ sprint-memory.md supprimé"
```
Supprimer *après* le commit — jamais avant. Si le commit échoue, conserver le fichier.

**Sprint mené dans un worktree — avant `git worktree remove` :**
```bash
git -C <worktree> status --ignored --porcelain
```
Tout fichier listé `!!` (ignoré par git : banc, sortie de mesure) est versé dans la spec ou déplacé
avant la suppression — `git worktree remove` le détruirait sans trace.

---

## Étape 5 — Amorce session suivante

Générer le bloc contexte session suivante et l'afficher dans le chat :

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚀 CONTEXTE SESSION SUIVANTE — [date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Sprint complété : [titre]
Commit : [hash court]

BLOQUANTS EN SUSPENS
🔴 [décision attendue — de qui] *(vide si aucun)*

DETTES OUVERTES
⚠️  [dette] → maison : [garde | reprise.md | ROADMAP · observé par] *(vide si aucune — sans maison : clôture bloquée, §0d)*

FIL FONCTIONNEL
[2 phrases max : état du système livrable après ce sprint — ce qui est opérationnel]

Référence : docs/ROADMAP.md §Now
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Écriture dans `docs/SESSION_BRIDGE.md` :**

Structure cible du fichier (créer si absent, sinon respecter les sections existantes) :

```markdown
# SESSION_BRIDGE — Contexte inter-session
<!-- §Actif : ≤ 3 entrées récentes — chargé automatiquement au §Démarrage -->
<!-- §Archive : entrées plus anciennes — chargé sur demande explicite uniquement -->

## §Actif

## §Archive
```

Vérification rétrocompat avant écriture :
```bash
grep -q "## §Actif" docs/SESSION_BRIDGE.md 2>/dev/null \
  || [créer le fichier avec la structure §Actif / §Archive ci-dessus]
```

**Écriture de la nouvelle entrée :**
Insérer en tête de `## §Actif` (entrée la plus récente en premier) :

```markdown
### [Sprint N — slug] · [AAAA-MM-JJ]
**Commit :** [hash court]
**Bloquants en suspens :** [liste ou "aucun"]
**Fil fonctionnel :** [2 phrases max — état du livrable après ce sprint]
```

**Extension hypothesis tracking (conditionnel) :**
Si le sprint était de type Diagnostic, BUG, ou BLOQUANT non résolu → ajouter
après le bloc standard de l'entrée §Actif :

```markdown
**§Hypothèses :**
| Hypothèse | Probabilité | Test | Statut |
|-----------|-------------|------|--------|
| [hypothèse] | Haute / Moyenne / Basse | [commande ou observation] | CONFIRMÉE / REJETÉE / EN ATTENTE |
```

Ne pas inclure la table si le sprint n'est pas de type diagnostic — overhead inutile.

**Archivage conditionnel :**
Compter les entrées `### ` dans `## §Actif` après l'ajout.
Si > 3 entrées → déplacer la plus ancienne (dernière entrée `###` de §Actif)
dans `## §Archive` (en tête de §Archive, même format).

**Critère de qualité — test STATELESS :**
Avant de valider l'entrée SESSION_BRIDGE, vérifier mentalement :
"La session suivante peut-elle reprendre uniquement depuis ce fichier,
sans accès à la conversation précédente ?"
Si non → enrichir les champs "bloquants" ou "fil fonctionnel" jusqu'à ce que la réponse soit oui.

**Ne pas inclure dans SESSION_BRIDGE :** liste de tâches ou next actions (rôle de `.claude/reprise.md`, et de `docs/ROADMAP.md §Now` pour le sprint en exécution).

Le contenu est versionné dans le même commit que le wrap-up du sprint.

---

## Étape 6 — Sync fichiers projet Claude.ai

<!-- Projet Claude.ai cible : skills (choix validé au sprint 0, 2026-12-10) -->

**Si `docs/CLAUDE_PROJECT.md` existe :**
Comparer les fichiers de gouvernance présents dans le repo (`.claude/`, `docs/`, `specs/`)
avec la liste dans `docs/CLAUDE_PROJECT.md`.
Si delta (fichier présent dans le repo mais absent de CLAUDE_PROJECT.md) :
```
⚠️  SYNC CLAUDE_PROJECT requis — fichiers à ajouter dans le projet Claude.ai `skills` :
  - [fichier 1]
  - [fichier 2]
→ Ouvrir les Project Files → "Sync now".
```

**Si `docs/CLAUDE_PROJECT.md` absent (sprint SDLC-05b non exécuté) :**
Reminder : "Sync now" dans les Project Files du projet Claude.ai `skills`.
Si des fichiers ont été modifiés dans `.claude/` ou les templates de gouvernance :
les fichiers projet Claude.ai sont **hors repo git** — mise à jour manuelle requise.

---

## Référence rapide — Déclencheurs étape 3

```
Nouvelle feature ou fix         → CHANGELOG + SPEC si comportement change
Tuning seuils/prompts           → CHANGELOG + DECISIONS (mesure avant/après)
Module partagé ±                → STANDARDS §Modules (même commit)
Spike                           → DECISIONS uniquement (pas de code)
Sprint Doc                      → CHANGELOG uniquement (zéro code)
Incident / rollback             → LESSONS_LEARNED §Action proposée prioritaire
[HOOK_CANDIDATE] en Étape 1     → LESSONS_LEARNED champ Hook candidat → décision différée à /retrospective
[SDLC_CANDIDATE] en Étape 1     → docs/REMONTEE_SDLC.md (entrée + « Remontées en attente ») · LESSONS : renvoi
Sprint Fix hook                 → modele/templates/08-hooks-TEMPLATE.md §1 à synchroniser (schéma, extractions, smoke test)
```
