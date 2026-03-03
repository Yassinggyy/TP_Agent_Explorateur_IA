# TP2 - Agent Intelligent Explorateur (Planification A*) 🤖

Ce dépôt contient l'implémentation Python d'un agent explorateur intelligent évoluant dans un environnement 2D continu et discret. 

**Auteurs :** Yassine Ouarhezi & Yassine Zahouani  
**Niveau :** 4ème année - Intelligence Artificielle et Data Science  

## 🎯 Objectifs du Projet
L'objectif de ce TP est de faire la transition entre un **Agent Réflexe Simple** (qui agit uniquement selon sa perception immédiate) et un **Agent à Base de Buts** capable de planifier sa trajectoire pour éviter des obstacles.

Nous avons implémenté et comparé 4 algorithmes de recherche en IA :
1. **BFS (Recherche en largeur)** - Recherche non informée
2. **DFS (Recherche en profondeur)** - Recherche non informée
3. **Dijkstra** - Recherche informée
4. **A*** (avec heuristique de Manhattan) - Recherche informée

## 🛠️ Prérequis et Installation
Le projet utilise uniquement les bibliothèques standard de Python. Aucune installation externe n'est requise.
- Python 3.x
- Module `turtle` (inclus nativement)
- Module `heapq` et `collections` (inclus nativement)

## 🚀 Comment lancer la simulation
Ouvrez un terminal dans le dossier du projet et exécutez le script principal :

```bash
python robot_ia.py
