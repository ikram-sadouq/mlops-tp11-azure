# Bilan du TP11 : MLOps dans le cloud Azure

## Parcours suivi
- Parcours : B (local)
- Si A : region utilisee = ...   etape(s) basculee(s) en parcours B = ...

## Partie commune
| Mesure                         | Valeur |
|--------------------------------|--------|
| F1 en local (modele v1)        |        |
| Mme Benali en local (v1)       |        |
| verifier_yaml.py : fichiers OK |   / 8 |

## Deploiement
| Mesure                                  | Valeur |
|-----------------------------------------|--------|
| Mme Benali via le point de terminaison |         |
| Mme Benali via le deploiement vert (v2) |        |
| 200 appels a 90 / 10 : bleu / vert      |    /   |
| Latence mediane vue du client           |    ms |

## Couts (parcours A) ou equivalent (parcours B)
- Estimation couts.py pour la seance : ... USD
- Cout releve dans Cost Management (A, quand il apparait) : ... USD
- Ressources supprimees (A) : az group list ne montre plus rg-tp-mlops : oui / non
- Services arretes (B) : MLflow, bleu, vert, routeur : oui / non

## Difficultes rencontrees et solutions
- ...
