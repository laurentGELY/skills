# skills

Recueil de skills Claude Code autonomes : chaque skill fonctionne dans n'importe quel dépôt, et aucun ne lit de fichier de gouvernance SDLC (`CLAUDE.md`, `STANDARDS.md`, `specs/`…).

## Catalogue

| Skill | Rôle | Version |
|---|---|---|
| `epure` | Retouches chirurgicales anti-« AI slop » en français et en anglais : textes, documents `.md`/`.docx`/`.pdf`, revue d'interface ; sans réécrire ni ajouter de fait | 1.2.0 |

Historique des versions : `skills/epure/CHANGELOG.md`. Chaque version publiée porte un tag `<skill>-<version>` (ex. `epure-1.2.0`).

## Installation

### Par la marketplace Claude Code

Dans une session Claude Code :

```
/plugin marketplace add laurentGELY/skills
/plugin install epure@skills
```

Équivalent en ligne de commande :

```bash
claude plugin marketplace add laurentGELY/skills
claude plugin install epure@skills
```

Depuis un clone local, remplacer `laurentGELY/skills` par le chemin du clone (`./` depuis sa racine). Vérification : `claude plugin details epure@skills` → `Skills (1) epure`.

Un skill installé par plugin porte le préfixe du plugin : **`/epure:epure`**. La documentation indique que `/epure` seul fonctionne aussi tant qu'aucune autre commande ne porte ce nom ; cette forme courte n'est pas encore vérifiée ici. Pour un appel court garanti, installer par copie.

### Par copie du dossier

```bash
git clone https://github.com/laurentGELY/skills.git
mkdir -p ~/.claude/skills && cp -r skills/skills/epure ~/.claude/skills/
```

Pour un seul projet, copier dans `.claude/skills/` du projet au lieu de `~/.claude/skills/`. Invocation : **`/epure`**.

Seuls ces deux modes sont pris en charge. Un installateur tiers qui parcourt tout le dépôt (par exemple `npx skills add`) pourrait aussi lister les skills de gouvernance de `.claude/skills/`, qui ne sont pas distribués : comportement non vérifié.

## Utilisation

`/epure` seul (ou `/epure:epure`) détecte la langue et le mode. Arguments facultatifs : `fr`/`en`, `scan`, `ui`, un chemin de fichier, `reformule`. Détail : section « Calling it » de `skills/epure/SKILL.md`.

Les scripts n'exigent que Python 3 ; `pdftotext`, `pypdf` ou `python-docx` sont utilisés s'ils sont présents.

## Tests

Depuis la racine du dépôt :

```bash
bash tests/epure/run_tests.sh
```

Attendu : `Total : 44 ok · 0 échec(s) · 0 saut(s)` (le cas PDF est sauté si ni `pdftotext` ni `pypdf` n'est installé).

## Organisation

- `skills/<nom>/` : un dossier par skill distribué.
- `tests/<nom>/` : tests et fixtures, non distribués.
- `.claude-plugin/marketplace.json` : catalogue de la marketplace.
- `.claude/`, `docs/`, `specs/`, `CLAUDE.md`, `STANDARDS.md` : gouvernance du dépôt, non distribuée.

Décision : `docs/DECISIONS.md` § D-ARCH-01.
