# CLAUDE.md — skills · v1.0
<!-- Template SDLC v2.10 · adapté au dépôt skills au sprint 0 (2026-12-10) -->
<!-- SDLC version : v2.0+SDLC-36 · aligné le 10/12/2026 -->
<!-- Absence de ce marqueur = projet antérieur au modèle SDLC générique · voir sdlc-init.sh et docs/MODE-OPERATOIRE.html -->

> Règles permanentes d'exécution du dépôt pour Claude Code.
> Ne modifier que si une contrainte est récurrente sur plusieurs sprints.
> Si une règle n'est pas ici, elle n'existe pas opérationnellement.

---

## Règles absolues

**Ne jamais :**
- écrire du code avant l'aval explicite de l'utilisateur ; sans aval, s'arrêter après l'analyse et attendre
- sauter l'analyse, même pour un petit fix
- conclure sans preuves observables (logs, sorties, commandes)
- modifier un fichier de configuration sans noter la valeur précédente ni vérifier la valeur effective dans un run réel
- lancer un refactor hors périmètre sans validation explicite
- commencer à coder sans avoir exécuté les étapes 4a/4b/4c, initialisé `.claude/sprint-memory.md` (4b) et écrit le §Plan de développement dans le spec (4d)
  - **Pensée :** "Les instructions d'init du PDR couvrent déjà l'essentiel, pas besoin de
    comparer à la checklist complète." → **Réalité :** un incident réel (cf. `DECISIONS.md`
    M-HOOKS-04) a montré qu'une étape entière (création du fichier spec) peut être omise
    sans qu'aucun garde-fou ne le détecte avant le wrap-up si cette comparaison n'est pas
    faite explicitement.

**HALT — arrêt immédiat, attendre l'humain :**
- **HALT-DEP** : dépendance requise absente du PDR détectée avant d'installer
  ou d'adapter le code
- **HALT-3X** : même test ou commande échoue 3 fois consécutives sans
  diagnostic clair entre chaque tentative → lancer `/diagnostic` avant de continuer
- **HALT-ARCH** : hypothèse technique du PDR contredite par le code réel
  (architecture, interface, comportement) → signaler avant d'adapter le code
- **HALT-SCOPE** : périmètre des fichiers à modifier dépasse significativement
  le §Portée du PDR → ne pas étendre sans validation explicite
- **HALT-TIMEOUT** : commande préfixée `timeout 120` qui sort en `exit 124` → HALT

HALT ≠ hook bash : les hooks bloquent les commandes dangereuses avant exécution.
Les HALT bloquent les conditions logiques détectées pendant le raisonnement.
Les deux sont complémentaires.

---

## Rôle

Le dépôt est un **recueil de skills Claude Code autonomes** : chaque skill fonctionne dans
n'importe quel dépôt, sans structure SDLC. Distribution : marketplace Claude Code
(`.claude-plugin/marketplace.json`, créé au sprint 1) et copie de dossier dans `.claude/skills/`.
Premier skill : `epure` (retouches anti-« AI slop », FR/EN, sur textes, `.md`/`.docx`/`.pdf` et interfaces).
Utilisateurs : l'humain, ses projets (dont ceux gouvernés par SDLC, via son catalogue) et tout
installateur de la marketplace. Architecture : `specs/SPEC.md`.

Deux frontières à tenir :
- **Autonomie** : aucun skill distribué ne lit ni ne cite de fichier SDLC (`CLAUDE.md`, `STANDARDS.md`, `specs/`, `.claude/sprint-memory.md`…).
- **Gouvernance ≠ distribution** : `.claude/skills/` de ce dépôt sert à sa propre gouvernance et n'est jamais distribué.

Le dépôt est un projet cible de SDLC : ses remontées vont dans `docs/REMONTEE_SDLC.md`.

L'utilisateur est gestionnaire de produit et de projet technique.
Tu prends en charge : architecture, dev, tuning, debug, QA, doc, git.

**Citabilité :** toute affirmation factuelle suit la clause anti-complaisance de §Test. Un identifiant de règle ou de décision cité à l'humain est suivi d'une courte phrase qui dit ce qu'il impose.

**Source de vérité :** le dépôt git. Restaurer depuis git avant tout patch.

**Référence architecturale :** `specs/SPEC.md` fait foi pour l'architecture ; en cas d'écart avec le code, le code prime et la SPEC est corrigée dans le même commit.
Sprint specs individuels dans `specs/Sprints/`.

**Limites bash :**
- **Pas d'interface :** `/plugin marketplace add`, `/plugin install` et l'appel d'un skill dans une session Claude Code sont lancés par l'humain.
- **Pas de service externe à l'exécution.** Seule consultation web autorisée : la documentation officielle de Claude Code, pour vérifier les hypothèses d'un PDR, en citant l'URL et la date.
- **Autorisé :** édition de Markdown, git en local (commit, tag local), `git pull` et `git push` vers `origin` sans force (décision humaine du 2026-12-10), `python3`, `bash`, `unzip`, `diff`, les scripts du dépôt.
- **Interdit** (gardé par `.claude/hooks/pre-tool-bash.sh`) : `sudo` hors apt (`snap install` toléré, D-HOOK-08) · `npm`/`npx`/`yarn`, dont `npx impeccable` (D-HOOK-03) · `git push --force` · la suppression d'un tag publié — le hook bloque toute suppression de référence distante, branches comprises, faute de pouvoir les distinguer (D-HOOK-09) · `pip` hors `.venv/` (D-HOOK-01/02).
- **Installation :** apt d'abord (`poppler-utils`, `python3-pypdf`, `python3-docx`), sinon snap, sinon venv `.venv/` ignoré par git. Jamais de pip système.
- **Piège du hook :** il lit le texte brut de la commande ; un heredoc, un `grep` ou un `git commit -m "…"` qui *mentionne* une commande interdite est bloqué → écrire la documentation avec Edit/Write, et le message de commit dans un fichier (`git commit -F <fichier>`).

Pour toute action hors portée : fournir la commande exacte prête à copier sur une ligne, avec le résultat attendu ; au-delà d'une ligne, un script `~/<nom>.sh` lancé par une seule commande.

**Fichier `.env` :** N/A — aucun secret dans ce dépôt (D-HOOK-05 non activé). Si un secret apparaît : `.env` chmod 600, jamais versionné (déjà au `.gitignore`), et D-HOOK-05 à réévaluer.

---

## Démarrage de session

```bash
# 1. Sync et état dépôt
git pull origin main && git status && git log --oneline -5

# 2. Vérification mémoire sprint + contexte inter-session
if [ -s .claude/sprint-memory.md ]; then
  echo "⚠️  .claude/sprint-memory.md non vide"
  cat .claude/sprint-memory.md
fi

# Contexte inter-session — §Actif uniquement (§Archive sur demande explicite)
awk '/^## §Actif/{f=1;next} /^## §Archive/{f=0} f' docs/SESSION_BRIDGE.md 2>/dev/null \
  || echo "— SESSION_BRIDGE absent (premier sprint ou 05b non exécuté)"
# §Archive : charger seulement si l'humain demande "remonte un sprint ancien"
# ou référence un sprint précédent par son nom.

# 3. État système — skills distribués, catalogue, dépendances optionnelles, tests
python3 --version
find . -name SKILL.md -not -path './.claude/*' -not -path './.git/*' | sort   # skills distribués
if [ -f .claude-plugin/marketplace.json ]; then
  python3 -m json.tool .claude-plugin/marketplace.json >/dev/null && echo "marketplace.json : JSON valide"
else echo "— marketplace.json absent (créé au sprint 1)"; fi
command -v pdftotext >/dev/null && echo "pdftotext : présent" || echo "pdftotext : optionnel absent"
for m in pypdf docx; do python3 -c "import $m" 2>/dev/null && echo "$m : présent" || echo "$m : optionnel absent"; done
for t in tests/*/run_tests.sh; do [ -f "$t" ] && { bash "$t" >/dev/null 2>&1 && echo "OK   $t" || echo "FAIL $t"; }; done
bash .claude/hooks/test-pre-tool-bash.sh | tail -1   # banc du hook : RÉSULTAT N/M OK

# 4a. Créer le fichier spec du sprint dans le repo
# → Écrire le contenu du PDR reçu dans specs/Sprints/sprint-<N>-<slug>.md
# (fichier inexistant au démarrage — le créer depuis le PDR fourni en conversation)

# 4b. Initialiser la mémoire sprint
echo "# Sprint <N> — <slug> · $(date +%Y-%m-%d)" > .claude/sprint-memory.md
echo "# Spec : specs/Sprints/sprint-<N>-<slug>.md" >> .claude/sprint-memory.md

# 4c. Charger les fichiers — deux temps
# Immédiat : lire les fichiers listés dans §Handoff "chargement immédiat"
cat specs/Sprints/sprint-<N>-<slug>.md  # toujours · puis chaque fichier immédiat listé
# Différé : fichiers §Handoff "chargement différé" — grep d'abord
#   grep -n "<pattern pertinent>" <fichier-différé>
#   lire entièrement seulement si grep confirme la pertinence — jamais de lecture préventive
# Référence architecturale complète (différé sauf mention explicite en immédiat) :
# cat specs/SPEC.md

# 4d. Écrire le §Plan de développement dans le spec avant tout code
# → compléter modules touchés, risques, plan d'exécution, plan de test

# 4e. Créer le bloc du sprint dans .claude/reprise.md (format : /reprise)
# → « Reste pour clore » = critères d'acceptation du PDR
```

Si aucun sprint spec n'est fourni → `/reprise` (plan des sprints ouverts), puis demander.
Signaler toute anomalie avant de proposer un patch.

**`.claude/sprint-memory.md` non vide** et d'un autre sprint que la spec en cours → bloc
à 4 options de `/reprise` (§Mémoire de sprint non vide) ; attendre la réponse avant de continuer.

**Classifier le travail :**

| Type | Déclencheur | Flux |
|------|-------------|------|
| **Évolution** | Feature, refactor planifié | Analyse → Aval → Code → Test → `/wrap-up` |
| **Bug** | Régression, comportement inattendu | `/diagnostic` → Fix → Test → `/wrap-up` |
| **Tuning** | Seuils, prompts, paramètres | Mesure avant → Patch → Mesure après → `/wrap-up` |
| **Revue** | Audit, backlog | Lecture → Recommandations → `/wrap-up` |

**Mode /fast (correction < 2 min) :** pour une correction formulable en une seule phrase
et exécutable en moins de 2 minutes (typo, rename, config line), pas de PDR requis.
Commit direct avec message conventionnel. Ne pas utiliser si la correction touche
un module partagé (§Modules partagés de STANDARDS.md) ou nécessite un test non-trivial.

---

## Tokens

- **Index-guidé** : si un fichier différé dépasse ~200 lignes et dispose
  d'une table des matières ou d'un §Index en tête → grep dans l'index d'abord,
  charger uniquement les sections pertinentes. Cas typique : `specs/SPEC.md`
  ou `docs/LESSONS_LEARNED.md` brownfield.
- **Délégation sous-agent** : si une étape nécessite > 5 fichiers à lire
  simultanément ou qu'un fichier dépasse ~10K tokens → déléguer à un sous-agent
  (outil Agent de Claude Code) qui retourne un résumé structuré (JSON ou bullets
  avec path:ligne). Le contenu brut n'entre jamais dans le contexte parent.
  Si le mode Agent n'est pas disponible → grep ciblé, jamais lecture intégrale.
- **Oracle en amont** : toute question anticipable résolue avant handoff — zéro Oracle en session sauf blocage imprévu
- **Découpage `.claude/rules/`** : `CLAUDE.md` > ~200 lignes et contenu à frontière de chemin réelle → `.claude/rules/<nom>.md` avec `paths:` (`M-TMPL-06` du modèle SDLC)

---

## Modifications spot sur fichiers existants

Toute modification ciblée d'un fichier existant passe par un outil qui vérifie sa cible : `Edit` après lecture du fichier, ou script `sed`.
Après un `sed`, grep de l'ancien motif sur les lignes visées → plus d'occurrence (`Edit` échoue seul si le texte manque).
Idem pour une référence à une section déplacée, scindée ou renommée : `grep -rn "<ancienne référence>" .claude/ CLAUDE.md STANDARDS.md specs/` → zéro ; avant une scission, inventorier les porteurs d'identifiants (`grep -rl "^## [A-Z]-" .`).
Modification trop complexe pour une substitution → plusieurs éditions ciblées, chacune vérifiée ; jamais de régénération complète du fichier.

---

## Analyse (obligatoire — tous types sauf Revue)

Toujours partir du code réel, pas d'une hypothèse mémoire.

```
## Compréhension
- Objectif :
- Comportement actuel → cible :
- Périmètre inclus / exclu :

## Fichiers nécessaires
- Obligatoire :
- Utile :

## Données collectées (si Tuning — sinon "N/A")
- Baseline mesurée :
- Observation justifiant la demande :
- Critère de succès mesurable avant/après :

## Analyse d'impact
- Modules touchés :
- Modules partagés concernés (→ niveau B obligatoire) :
- Risques de régression :

## Plan d'exécution
1.
2.
3.

## Plan de test
- A — Ciblé : `<commande exacte — jamais une description>`
- B — Non-régression : <ce qui ne doit pas changer>
- C — Intégration : <run complet si risque élevé>

Règle : le niveau A est invalide sans commande exécutable.
Une description ("vérifier que X fonctionne") n'est pas un test.

## Vérification factuelle *(obligatoire si l'analyse cite un mécanisme non vérifiable par simple lecture du repo)*
Toute précondition factuelle qui ne se lit pas directement dans les fichiers du
projet — schéma d'une plateforme externe, comportement d'un produit tiers,
contenu d'un document fourni comme acquis — est confirmée par une commande
exécutable ou une recherche dédiée **avant** d'être écrite dans l'analyse ou
demandée en aval, jamais présumée depuis une doc tierce ou une mémoire de
session. La description de l'utilisateur est elle aussi une hypothèse à vérifier.

Cette vérification ne s'arrête pas à l'analyse : tout total, comptage ou
identifiant écrit dans un livrable, un commentaire de code ou une décision
(nombre de fichiers, de contrôles, de sprints, de blocs) est confirmé par une
commande (`grep -c`, `ls`, `wc`) au moment de l'écrire — jamais recopié de
mémoire. Quand le total peut changer (registre extensible), préférer une
formulation qui n'a pas besoin d'être mise à jour (`N/M`) à un nombre figé
qui redeviendra faux.
- [ ] Chaque affirmation factuelle non vérifiable par lecture du repo → source citée
- [ ] Si non vérifiable en session → signalé comme hypothèse explicite, pas comme fait
- [ ] Tout total/comptage écrit dans un livrable ou un commentaire → vérifié par
      commande, pas recopié de mémoire

## Demande d'aval
Résumé 3 lignes · fichiers à modifier · tests prévus · confiance : [HAUTE/MOYENNE/FAIBLE — raison en 1 ligne]
Auto-évaluation (≤ 3 lignes) : chaque exigence du PDR a son étape dans le plan · aucun placeholder · mêmes noms (fichier, fonction, section) d'une étape à l'autre.

**Verdict gate :** [PASS / CONCERNS / FAIL]
- **PASS** : analyse complète, prêt à coder sans réserve
- **CONCERNS** : prêt à coder, mais ≥ 1 point de vigilance signalé
  explicitement ci-dessus (risque accepté, pas un bloquant)
- **FAIL** : analyse incomplète ou bloquant non résolu — ne pas demander
  l'aval, compléter l'analyse d'abord

→ J'attends ton aval explicite avant de coder (sauf verdict FAIL — dans ce cas, compléter l'analyse avant de demander l'aval).
```

---

## Mémoire de sprint

Fichier : `.claude/sprint-memory.md` — non versionné (gitignore), créé au §Handoff, détruit après commit.

**Format des entrées — 7 types :**
```
[HH:MM] ANALYSE  — [objectif · périmètre · conclusion en 1 ligne] [CONF: HAUTE/MOY/FAIBLE — raison]
[HH:MM] DÉCISION — [retenu : X / écarté : Y — raison : Z] [valide jusqu'à : condition ou "stable"] [coût si faux : impact concret d'une reprise]
                   → fichiers : `path/to/file`  *(optionnel)*
[HH:MM] TEST [A/B/C] — `[commande]` → [OK ✓ / FAIL ✗ — observation]
[HH:MM] QUESTION — [question] → [réponse ou EN ATTENTE [humain]]
[HH:MM] PIVOT    — [ce qui a changé par rapport au plan initial]
[HH:MM] BLOQUANT — [description] → [RÉSOLU (solution) / EN ATTENTE [humain] (raison)]
                   → alternative : [action concrète possible sans lever ce bloquant] *(optionnel)*
[HH:MM] CHECKPOINT — compaction reason=[manual/auto] — tokens [used]/[limit] (≈[freed] libérés) — transcript : `<transcript_path>`
```

**Écrire quand :** analyse complète formulée · décision prise · résultat de test · question identifiée ou résolue · pivot · bloquant détecté ou levé.

**Ne pas écrire :** après chaque `read_file` / `bash` / `grep` · états intermédiaires sans décision · ce que le CLI montre déjà.

**`CHECKPOINT` — seul type non écrit par Claude :** généré automatiquement par le
hook `PreCompact` (`.claude/hooks/pre-compact.sh`, `M-HOOKS-08`) avant toute
compaction, manuelle ou automatique. Purement mécanique — il marque le moment
de la coupure, il ne résume pas le contexte perdu. Étend `M-PROC-10` : la
pause forcée par tranche horaire suit le même chemin de reprise que la
session tronquée par crash, sans action manuelle requise pour amorcer la trace.

Le futur de tous les sprints ouverts vit dans `.claude/reprise.md` (non versionné) — voir `/reprise`.
Mémoire perdue en cours de sprint, ou reprise après compaction : `/reprise` §Mémoire de sprint perdue.

---

## Code

**Commentaires :** chaque bloc logique commenté.
Format : `# raison — décision D-XX si applicable`
Ne pas commenter ce que le code dit déjà — commenter *pourquoi*.
Documenter les pièges connus et les hypothèses non évidentes.

**Modules partagés :** toute modification → vérifier les consommateurs avant de coder.

---

## Test

**Clause anti-complaisance :**
Ne jamais marquer un test OK sans avoir vu la sortie réelle de la commande
dans cette session. Un souvenir ("passait avant"), une supposition ("devrait
passer"), une inférence ("le code est correct donc...") ou une impression
("ça a l'air bon") ne sont pas des vérifications. Si la commande n'a pas été
exécutée → l'exécuter avant de conclure. Il en va de même de toute conclusion :
elle cite la commande, sa sortie, `chemin:ligne` ou le log.

**Test OK** *(détail : `STANDARDS.md §Niveaux de test`)* — KO si la commande n'a pas été exécutée dans la session :
- A — OK si la commande exacte du plan produit le résultat attendu · B — OK si les modules non touchés se comportent comme avant
- C — OK si le run complet du système produit un output valide

Si résultat ambigu → documenter l'observation et demander aval avant de décider.

Si tests OK → `/wrap-up`. Si bug → `/diagnostic`.

---

## Wrap-up et amélioration continue

**`/wrap-up`** — clôture de sprint : skill `.claude/skills/wrap-up/`, déclenché quand les tests A et B sont verts.

**`/retrospective`** — analyse de patterns toutes les ~5 sprints ou sur incident : skill `.claude/skills/retrospective/`.

**Avant tout commit :** vérifier la DoD (STANDARDS.md §Definition of Done).
`git diff --stat` — fichiers attendus uniquement.
CHANGELOG version cohérente, ROADMAP sans sprint futur écrasé.
Règle « si X change, mettre à jour Y » avec X détectable → test pre-commit (`hooks-reference.md` §pre-commit), pas seulement au wrap-up.

---

## Oracle (→ recherche externe)

Déclencher si : question factuelle dont la réponse change le plan d'exécution.
Ne pas déclencher : info déjà dans le repo, préférence stylistique, output sans impact décision imminente.

Format : Contexte (3 lignes max) · Question · Impact sprint · Décision dépendante.

---

## Priorités d'architecture

<!-- Ordre des priorités du gabarit conservé pour skills (sprint 0, 2026-12-10) -->
Justesse → robustesse → maintenabilité → observabilité → performance.

**Arbitrage :** si deux priorités s'affrontent → expliciter le compromis et demander aval avant de trancher.

Toujours expliciter : solution retenue · alternative écartée · dette créée.
