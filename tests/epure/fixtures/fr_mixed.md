# Retour sur le sprint 14

Il est important de noter que nous avons raté la démo de jeudi. Pas de beaucoup : le build est passé à 14 h 10, la réunion commençait à 14 h. Le problème venait d'une migration de base, qui joue un rôle crucial dans la stabilité de la recette, que personne n'avait relue, et qui verrouillait la table des commandes pendant onze minutes sur l'environnement de recette.

Je ne sais pas encore si on doit revoir tout le circuit de relecture ou juste ajouter une étape pour les migrations. Paul pense que la seconde option suffit ; Inès veut un hook qui bloque toute migration sans test de durée. Les deux se défendent, et je penche plutôt pour Inès, mais je n'ai pas mesuré combien de temps ça ajouterait à chaque PR.

Ce qui m'agace, c'est qu'on avait déjà eu le cas en mars. Le ticket existe, il est resté en « à trier » pendant six semaines.

Prochaine étape : Inès écrit le hook vendredi, on le teste en isolation, et on décide lundi s'il passe en bloquant ou en avertissement. Si quelqu'un a une meilleure idée d'ici là, qu'il le dise. J'espère que cela vous sera utile !
