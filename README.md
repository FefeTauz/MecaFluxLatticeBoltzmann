# Simulation de Fluide par Lattice Boltzmann (LBM) 

Ce projet implémente une simulation de dynamique des fluides en 2D utilisant la méthode de **Lattice Boltzmann (LBM)** avec le schéma D2Q9 et l'opérateur de collision BGK.

La particularité de ce projet est l'intégration d'une **interface graphique (Tkinter)** permettant à l'utilisateur de dessiner ses propres obstacles en temps réel avant de lancer la simulation.

## Fonctionnalités

* **Simulation Physique :** Résolution de l'équation de Boltzmann sur un réseau discret (D2Q9).
* **Éditeur d'Obstacles :** Interface interactive pour dessiner des murs et des formes arbitraires à la souris.
* **Visualisation :** Affichage en temps réel du champ de vitesse (ou de la vorticité) du fluide contournant les obstacles.
* **Paramètres ajustables :** Contrôle de la viscosité (via le temps de relaxation $\tau$) et de la vitesse d'entrée.

## Execution des programmes

-Pour lancer une simulation en dessinant la forme d'un obstacle: Executer le fichier ihmmatplot.py.
Il s'agit de visualiser le champ de vitesse en 2D pour un écoulement de poiseuille (Fluide dans un cylindre) avec un obstacle choisi par l'utilisateur au centre de la fenêtre

-Pour lancer une simulation permettant de visualiser un champ de vitesse pour un écoulement de poiseuille avec une sphère parfaite comme obstacle: Executer le fichier TestEcoulementAvecObstacle.py

-Pour visualiser la courbe v(r) pour un écoulement de poiseuille, Executer le fichier TestProfilPoiseuille.py