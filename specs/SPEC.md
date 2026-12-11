<!-- VERSION : 1.0 | 10/12/2026 | skills -->
<!-- Structure du domaine posée au sprint 0 (2026-12-10) · à compléter sur code réel dès le sprint 1 -->

# SPEC — skills

Référence architecturale exhaustive du projet. Toujours à jour.
Mise à jour dans le même commit que tout changement de comportement système.

---

## §1 — Vue d'ensemble

**Objectif :** recueil de skills Claude Code **autonomes** — chaque skill fonctionne dans n'importe
quel dépôt, sans structure SDLC.

**Distribution :** marketplace Claude Code (`.claude-plugin/marketplace.json`) et copie du dossier
d'un skill dans le `.claude/skills/` d'un autre dépôt.

**Utilisateurs :** l'auteur, ses projets (dont ceux gouvernés par SDLC, via le catalogue du modèle —
sprint SDLC-38), toute personne qui installe la marketplace.

**Skills :**

| Skill | Rôle | Statut |
|-------|------|--------|
| `epure` | Retouches anti-« AI slop », FR et EN, sur textes, documents `.md`/`.docx`/`.pdf` et interfaces | sprint 1 |

---

## §2 — Architecture

Trois zones dans le dépôt ; seule la distribution sort du dépôt :

| Zone | Contenu | Distribuée |
|------|---------|------------|
| **Distribution** | `.claude-plugin/marketplace.json` · dossiers des skills (`SKILL.md`, références `.md`, scripts) | oui |
| **Tests** | `tests/<skill>/run_tests.sh` · `tests/<skill>/fixtures/` | non |
| **Gouvernance** | `CLAUDE.md` · `STANDARDS.md` · `docs/` · `specs/` · `.claude/` (skills et hooks de gouvernance) | **jamais** |

```
skills/
├── .claude-plugin/marketplace.json   # catalogue — configuration principale (sprint 1)
├── skills/epure/                     # SKILL.md · CHANGELOG.md · NOTICE.md · references/*.md · scripts/ (*.py, ui_probe.js)
├── tests/epure/                      # run_tests.sh · fixtures/
└── (gouvernance)                     # CLAUDE.md · STANDARDS.md · docs/ · specs/ · .claude/
```

**Emplacement vérifié (sprint 1) :** un dossier par skill sous `skills/` ; chaque plugin du
manifeste a pour source `./skills/<nom>`, dossier sans `plugin.json` dont le `SKILL.md` racine
est chargé comme skill unique (<https://code.claude.com/docs/en/plugins-reference>, consultée le
2026-12-10 ; `claude plugin validate . --strict` → `Validation passed`). Décision : D-ARCH-01.

---

## §3 — Modules

| Module | Rôle | Dépendances |
|--------|------|-------------|
| `epure/SKILL.md` | Point d'entrée lu par Claude Code : quand déclencher, procédure de retouche | aucune |
| `epure/references/*.md` | Règles anti-« AI slop » FR/EN, chargées à la demande | aucune |
| `epure/scripts/*.py` | Extraction et contrôles déterministes sur `.md`/`.docx`/`.pdf` | Python 3, bibliothèque standard ; optionnel : `pdftotext`, `pypdf`, `python-docx` |
| `epure/scripts/ui_probe.js` | Relevé du texte d'une interface, exécuté dans un navigateur | navigateur — jamais Node |
| `tests/epure/run_tests.sh` | Tests du skill sur fixtures | bash, python3 |

Liste indicative avant le sprint 1 : elle est réécrite sur le code réel. Modules partagés : `STANDARDS.md` §Modules partagés.

---

## §4 — Interfaces et formats

- **`SKILL.md`** : frontmatter YAML (`name`, `description`) puis instructions Markdown. La
  `description` décide du déclenchement : elle dit quand utiliser le skill.
- **`marketplace.json`** : catalogue des plugins de la marketplace. Champs obligatoires `name`,
  `owner` (objet, `name` obligatoire), `plugins` ; chaque plugin : `name`, `source` relative
  commençant par `./` (résolue depuis la racine du dépôt), `description`. Pas de `version` : la
  version vit dans le frontmatter du skill, son `CHANGELOG.md` et le tag git
  (<https://code.claude.com/docs/en/plugins/marketplace-reference>, consultée le 2026-12-10).
  Invocation après installation par plugin : `/<plugin>:<skill>` (`/epure:epure`) ; après copie : `/epure`.
- **Scripts** : appel en ligne de commande (`python3 <script>.py <fichier>`), résultat sur stdout,
  diagnostics et `AVERTISSEMENT : …` sur stderr, exit non nul en cas d'échec.
- **Dépendance optionnelle absente** : repli annoncé sur stderr (ex. `.pdf` sans `pdftotext` ni
  `pypdf` → message explicite et sortie propre), jamais d'échec silencieux.
- **Tests** : sortie `PASS|FAIL|SKIP <cas>` puis `RÉSULTAT : N/M OK` (`STANDARDS.md` §Observabilité).

---

## §5 — Contraintes et hypothèses

- **Autonomie** : aucun skill distribué ne lit ni ne cite de fichier SDLC (contrôle QB-3 de `STANDARDS.md`).
- **Aucune dépendance obligatoire** : bibliothèque standard Python ; `pdftotext`, `pypdf`, `python-docx` optionnels (QB-2).
- **Aucun accès réseau à l'exécution.**
- **Bilingue** : chaque règle de retouche existe en FR et en EN.
- **Node absent** : `ui_probe.js` ne s'exécute que dans un navigateur ; npm/npx/yarn bloqués (D-HOOK-03).
- **Fixtures stables** : `tests/*/fixtures/` ne change qu'avec une décision `D-…` et la mise à jour des seuils.
