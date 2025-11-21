# Simulation de Fluide par Lattice Boltzmann (LBM)

Ce projet implémente une **simulation 2D de dynamique des fluides** utilisant la méthode de **Lattice Boltzmann (LBM)** avec le schéma **D2Q9** et l’opérateur de collision **BGK**.

La particularité de ce projet est l’intégration d’une **interface graphique (Tkinter)** qui permet à l’utilisateur de dessiner des obstacles en temps réel avant de lancer la simulation.

---

## Fonctionnalités

* **Simulation physique :** Résolution de l’équation de Boltzmann sur un réseau discret (D2Q9).
* **Éditeur d’obstacles :** Interface interactive pour dessiner des murs et des formes arbitraires à la souris.
* **Visualisation :** Affichage en temps réel du champ de vitesse ou de la vorticité du fluide contournant les obstacles.
* **Paramètres ajustables :** Contrôle de la viscosité (via le temps de relaxation τ) et de la vitesse d’entrée.

---

## Exécution du programme

Le programme principal se situe dans :

```python
IHM/ihmatplot.py
```

### Étapes d’utilisation

1. **Sélection de la dimension de la grille :**
   Plus la grille est grande, plus la simulation est précise, mais elle devient également plus lente.

2. **Dessiner des obstacles :**
   Dans l’onglet **Dessin**, utilisez les outils pour créer des formes.

3. **Choisir la visualisation :**
   Dans l’onglet **Affichage**, sélectionnez l’affichage du **champ de vitesse** ou de la **vorticité** du fluide.

4. **Configurer l’écoulement :**
   Dans l’onglet **Écoulement**, choisissez le **nombre de Reynolds** qui caractérise le système, ainsi que le **type d’écoulement** à l’entrée et à la sortie.

5. **Lancer ou arrêter la simulation :**

   * **Démarrer** : lance la simulation.
   * **Arrêter** : met la simulation en pause pour modifier l’état avant de la relancer.
   * **Vider la toile** : efface tous les dessins.

---

## Prérequis

Les dépendances nécessaires sont listées dans `requirements.txt`.
Pour les installer :

## Remarques


* La précision et le comportement dépendent fortement de la **taille de la grille** et des **paramètres de simulation**.
