# PROJET Mario Kart — conduite libre (version finale)

Cette version permet a deux joueurs de conduire librement sur une piste d'essai,
avec acceleration, freinage, braquage et derapage automatique. Elle est construite
a partir du code `marioo_kart` fourni par l'enseignant et conserve son
organisation modele / vue / controleur (MVC).

## Installation et lancement

Python 3.12 ou plus recent est recommande.

```bash
python -m pip install -r requirements.txt
python main.py
```

Sur le Mac avec Anaconda :

```bash
/opt/anaconda3/bin/python -m pip install -r requirements.txt
/opt/anaconda3/bin/python main.py
```

La fenetre affiche d'abord le menu. Utiliser les fleches haut/bas pour
choisir `JOUER` ou `QUITTER`, puis Entrée pour valider.

## Fonctionnalites realisees

- Deux voitures controlees independamment sur un meme clavier.
- Acceleration et freinage progressifs, vitesse limitee en marche avant/arriere.
- Braquage dependant de la vitesse, avec inversion en marche arriere.
- Representation de la vitesse par un vecteur 2D distinct de l'orientation.
- Derapage declenche automatiquement en cas d'ecart important entre la
  direction de la voiture et la trajectoire, avec correction d'adherence et
  frottements. Aucun bouton special n'est necessaire.
- Grille de route de test, issue du code de depart : pas de terrains differencies,
  pas de checkpoints ou de boosts a cette etape.

## Structure du code

- `main.py` : point d'entree du professeur.
- `controller/game_controller.py` : boucle pygame et application des commandes.
- `controller/input_handler.py` : lecture des touches pour les deux joueurs.
- `model/car.py` : classe voiture, etat et sprite.
- `model/physics.py` : calcul des mouvements, inertie, adhesion et glissement.
- `model/game_model.py` : piste de test et mise a jour des deux voitures.
- `model/circuit.py`, `model/road_tile.py` : grille de depart du professeur.
- `view/game_view.py` : menu et rendu graphique pygame.

La constante `GRIP_SCALE = 0.87` est definie uniquement dans le module de
physique. Chaque fichier Python contient l'en-tete impose par le sujet.

## Presentation et jouabilite

- Menu principal avec deux options selectionnables au clavier.
- Affichage des voitures avec roues et pare-brise dessines en pygame.
- Piste d'essai en deux nuances de gris, sans obstacles.
- Bandeau discret avec le rappel des commandes.
- Les voitures peuvent traverser les bords sans etre freinees ; le dessin reste
  continu durant leur passage d'un bord a l'autre.
- Touche R pour replacer les voitures au depart d'une session de conduite.
- Aucune image externe et aucun ajout de physique complexe.

## Verification

Les verifications a effectuer sont decrites dans `VERIFICATIONS.md`. Les
fonctionnalites de conduite et de rendu doivent etre testees manuellement
avec pygame sur le poste de developpement.

## Fonctionnalites non incluses

Il n'y a pas de course a gagner : conduite libre uniquement. Le programme
ne comporte pas de terrains differencies, de checkpoints, de boosts, d'objets
ou de tours de piste.


## Déclaration d'utilisation de l'intelligence artificielle 

Dans le cadre de ce projet, j'ai utilisé ChatGPT (OpenAI) comme outil d'assistance à la programmation Python.

- Conception : l'IA m'a accompagné dans l'organisation du programme, en conservant l'architecture MVC fournie. Elle m'a notamment aidé à réfléchir à la séparation entre la gestion des commandes, la dynamique des voitures et l'affichage graphique.

- Écriture du code : l'IA a été utilisée pour générer et modifier certaines parties du programme, notamment les mécanismes d'accélération, de freinage, de braquage et de dérapage, ainsi que des améliorations de l'interface graphique. Plusieurs versions ont été réalisées pour simplifier le code et l'adapter aux notions étudiées en cours.

- Débogage : l'IA m'a aidé à identifier et corriger certains problèmes, notamment le comportement des voitures aux limites de l'écran. Elle a également contribué à la préparation de vérifications du programme. J'ai testé les différentes versions sur mon ordinateur avec pygame.

## Copier-Coller en Terminale pour Francisco Mastelloni 

cd ~/Downloads/MarioKart_Conduite_Libre_Optimisee
/opt/anaconda3/bin/python main.py


