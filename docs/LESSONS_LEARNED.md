<!-- VERSION : 1.0 | 10/12/2026 | skills -->

# LESSONS LEARNED

Registre des apprentissages par sprint.

---

## §Index des patterns

<!-- Remplir au fil des sprints — format : P-XX · [description] · sprints [N, M] -->
*Vide au bootstrap.*

Dernière /retrospective : —

---

## §Entrées par sprint

<!-- Format d'entrée :
### Sprint N — JJ/MM/AAAA — [Titre]
**Code :** [observations — ou "RAS"]
**Processus :** [observations — ou "RAS"]
**Lien pattern :** [confirme P-XX / infirme P-XX / aucun]
**Action proposée :** [action + destination] → décision : [en attente]
**Hook candidat :** [HOOK_CANDIDATE] [description] → ligne bash : `[pattern]` — décision : [en attente]
**SDLC candidat :** [SDLC_CANDIDATE] [description] → fichier cible : [...] — décision : [en attente]
-->

### Sprint 0 — 10/12/2026 — Bootstrap SDLC
**Code :** le gabarit du hook, activé tel quel, échouait au banc au schéma réel (venv bloqué par un test sur `$VIRTUAL_ENV`) ; la revue adversariale a trouvé 7 contournements de motifs (options groupées, lanceurs, chemins, continuation de ligne) → banc de 54 cas.
**Processus :** RAS (rétrospective humaine). Le hook lit le texte brut : documentation via Edit/Write, commits via `git commit -F`.
**Lien pattern :** aucun (premier sprint).
**SDLC candidat :** → docs/REMONTEE_SDLC.md [SDLC_CANDIDATE] 10/12-1, 10/12-2, 10/12-3 (statut : report à confirmer)
