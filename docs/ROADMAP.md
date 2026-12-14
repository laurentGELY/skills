# ROADMAP — skills · v1.0
<!-- Template SDLC v1.3 · Copier dans docs/ROADMAP.md du repo cible · Adapter le contenu, pas la structure -->

---

## ▶ Now — Sprint actif

| Item | Type | Taille | Statut |
|------|------|--------|--------|
| — En attente du prochain PDR (candidat : skill `test-hook`) | — | — | ⏳ |

**Règle :** un seul sprint **en exécution** par copie de travail ; un sprint en attente d'un déclencheur reste en §Now avec ⏸ + déclencheur + pointeur `.claude/reprise.md`.

---

## ⏭ Next — Prêt à démarrer

> Items dont les bloquants sont levés et le périmètre est défini.
> Peut démarrer dès que §Now est terminé.

| Item | Type | Taille | Débloque | Bloqué par | Déclencheur |
|------|------|--------|----------|------------|-------------|
| Réaligner STANDARDS sur le code réel d'epure : QB-2 ignore les modules voisins d'un même dossier `scripts/` (7 faux positifs au wrap-up du sprint 1) et vérifie le `try/except` de `pypdf`/`docx` ; QB-1 et §Observabilité acceptent la sortie réelle de `run_tests.sh` (`saut`, `Total : N ok · 0 échec(s) · K saut(s)`) ou fixent un format commun. (Emplacement des skills, SPEC §2 et QB-3 `*/skills/*` : confirmés au sprint 1.) | Doc | XS | QB-1/QB-2 fiables | — | prochain commit qui touche un skill (QB-2 lancé par /wrap-up) · observé par : /wrap-up |
| `/sdlc-sync` complet SDLC-37 → SDLC-45 : étapes de `/wrap-up`, autres gabarits, marqueur `SDLC version` de `CLAUDE.md` (le sprint 2 n'a repris que le hook, `deny` et `08`) | Doc | S | gouvernance à jour | — | `grep -m1 'SDLC version' CLAUDE.md` affiche encore SDLC-37 · observé par : `../SDLC/sdlc-inventaire.sh` (colonne version) |

**Colonne Déclencheur** (§Next et §Later) : `<déclencheur> · observé par : <script | section | /reprise | personne>`.
« personne » est autorisé mais visible, et compte comme dette sans maison au wrap-up (`M-PROC-56`).

**Règle de passage Next → Now :** bloquants levés + spec rédigée ou rédigeable en < 30 min.

---

## 🗂 Later — Backlog

> Items identifiés mais non prioritaires ou bloqués.

| Item | Catégorie | Taille | Débloque | Bloqué par | Déclencheur/Condition | Expiration |
|------|-----------|--------|----------|------------|----------------------|------------|
| — | Standard | — | — | — | — | — |

**Catégories §Later :**
- `Standard` — backlog ordinaire, déclencheur optionnel
- `Seed` — idée à déclenchement conditionnel : la colonne Déclencheur/Condition
  doit être une condition mesurable (ex : "si latence DB > 100ms sur 3 runs consécutifs"),
  pas une intention vague ("quand on aura le temps"). Un Seed n'est pas planifié avant
  que sa condition soit atteinte.

**Règle de passage Later → Next :** déclencheur atteint OU décision humaine explicite.

---

## §Seuils métriques déclencheurs

> Seuils quantitatifs qui font passer un item Later → Next automatiquement.
> À définir après le premier sprint de mesure.

<!-- [→ REMPLIR après sprint 1 — ex: "Si métrique X < seuil Y → activer item Z"] -->
- À définir

---

## §Signaux faibles

> Canal informel pour idées non matures. Max 5 lignes.
> Critère de passage vers §Later : idée assez concrète pour écrire un contexte de 3 phrases.

<!-- [idées en vrac — pas de format imposé] -->

---

## Tailles de référence

| Taille | Durée estimée | Exemples |
|--------|--------------|---------|
| XS | < 1h | Correction config, ajout d'une règle doc |
| S | 1-3h | Nouveau parseur simple, ajout d'un champ |
| M | 3h-1j | Nouveau module, refactor ciblé, audit |
| L | > 1j | Refonte architecture, nouveau pipeline |

---

## Historique — Sprints complétés

<!-- Déplacer ici les sprints terminés depuis §Now, avec leur tableau de livrables -->

### Sprint 2 — Report SDLC-45 : hook du modèle, 4 remontées soldées · Fix · S · clos 2026-12-14

| Livrable | État |
|----------|------|
| Hook 1.3.0 + banc | ✅ `RÉSULTAT : 69/69 OK` · inventaire `6/6 · témoins OK` |
| `permissions.deny` (4 règles) · `hooks-reference.md` = `08` v1.8 | ✅ `cmp` |
| D-HOOK-10 · file de remontées vide, bilan au CHANGELOG | ✅ |

### Sprint 1 — Import d'epure 1.2.0, dépôt installable · Feature · S · clos 2026-12-11

| Livrable | État |
|----------|------|
| `skills/epure/` 1.2.0 (identique à l'archive + `CHANGELOG.md`) · tag `epure-1.2.0` | ✅ `diff -r` |
| `tests/epure/` | ✅ `Total : 44 ok · 0 échec(s) · 0 saut(s)` |
| `.claude-plugin/marketplace.json` + `README.md` (marketplace et copie) | ✅ validate --strict · installation en HOME jetable |
| D-ARCH-01 + D-EPURE-01 à 12 | ✅ |

### Sprint 0 — Bootstrap SDLC · Doc · M · clos 2026-12-10

| Livrable | État |
|----------|------|
| Gouvernance adaptée (CLAUDE.md, STANDARDS.md, SPEC, skills de gouvernance) | ✅ critères 1 à 10 |
| Hook D-HOOK-01 à 09 + banc `test-pre-tool-bash.sh` | ✅ `RÉSULTAT : N/N OK` |
| `docs/CLAUDE_PROJECT.md` + sync Claude.ai | ✅ |
