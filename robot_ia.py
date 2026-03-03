import turtle
import time
from collections import deque
import heapq

# ==========================================
# 1. DÉFINITION DE L'ENVIRONNEMENT (GRILLE)
# ==========================================
TAILLE_GRILLE = 10
TAILLE_CASE = 40

START = (0, 0)
GOAL = (8, 8)
OBSTACLES = {(2, 2), (2, 3), (2, 4), (5, 5), (6, 5), (7, 5), (8, 5)}

def get_voisins(noeud):
    x, y = noeud
    voisins_potentiels = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
    return [(vx, vy) for vx, vy in voisins_potentiels 
            if 0 <= vx < TAILLE_GRILLE and 0 <= vy < TAILLE_GRILLE and (vx, vy) not in OBSTACLES]

def reconstruire_chemin(came_from, current):
    chemin = [current]
    while current in came_from and came_from[current] is not None:
        current = came_from[current]
        chemin.append(current)
    chemin.reverse()
    return chemin

# ==========================================
# 2. ALGORITHMES DE RECHERCHE
# ==========================================
def bfs(start, goal):
    frontiere = deque([start])
    came_from = {start: None}
    while frontiere:
        current = frontiere.popleft()
        if current == goal: return reconstruire_chemin(came_from, current)
        for voisin in get_voisins(current):
            if voisin not in came_from:
                came_from[voisin] = current
                frontiere.append(voisin)
    return []

def dfs(start, goal):
    frontiere = [start]
    came_from = {start: None}
    while frontiere:
        current = frontiere.pop()
        if current == goal: return reconstruire_chemin(came_from, current)
        for voisin in get_voisins(current):
            if voisin not in came_from:
                came_from[voisin] = current
                frontiere.append(voisin)
    return []

def dijkstra(start, goal):
    frontiere = [(0, start)]
    came_from = {start: None}
    g_score = {start: 0}
    while frontiere:
        current_g, current = heapq.heappop(frontiere)
        if current == goal: return reconstruire_chemin(came_from, current)
        for voisin in get_voisins(current):
            tentative_g = g_score[current] + 1
            if voisin not in g_score or tentative_g < g_score[voisin]:
                came_from[voisin] = current
                g_score[voisin] = tentative_g
                heapq.heappush(frontiere, (tentative_g, voisin))
    return []

def heuristique(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(start, goal):
    frontiere = [(0, start)]
    came_from = {start: None}
    g_score = {start: 0}
    while frontiere:
        _, current = heapq.heappop(frontiere)
        if current == goal: return reconstruire_chemin(came_from, current)
        for voisin in get_voisins(current):
            tentative_g = g_score[current] + 1
            if voisin not in g_score or tentative_g < g_score[voisin]:
                came_from[voisin] = current
                g_score[voisin] = tentative_g
                f_score = tentative_g + heuristique(voisin, goal)
                heapq.heappush(frontiere, (f_score, voisin))
    return []

# ==========================================
# 3. FORMATAGE DE L'AFFICHAGE CONSOLE
# ==========================================
def afficher_resultats():
    chemins = {
        "BFS": bfs(START, GOAL),
        "DFS": dfs(START, GOAL),
        "Dijkstra": dijkstra(START, GOAL),
        "A*": a_star(START, GOAL)
    }
    
    print("\n" + "="*80)
    print(f" RÉSULTATS DE L'EXPLORATION | Départ : {START} | Cible : {GOAL}")
    print("="*80)
    print(f"{'Algorithme':<12} | {'Longueur':<10} | {'Aperçu du chemin (5 premiers et dernier pas)'}")
    print("-" * 80)
    
    for nom, chemin in chemins.items():
        longueur = len(chemin) - 1 if chemin else "Échec"
        if chemin:
            apercu = f"{chemin[:5]} ... {chemin[-1:]}" if len(chemin) > 6 else str(chemin)
        else:
            apercu = "Aucun chemin trouvé"
            
        print(f"{nom:<12} | {longueur:<10} | {apercu}")
    print("="*80 + "\n")
    
    return chemins["A*"] # On retourne A* pour l'animation Turtle

# ==========================================
# 4. ANIMATION TURTLE (TRADUCTION DES ACTIONS)
# ==========================================
def dessiner_environnement():
    wn = turtle.Screen()
    wn.title("Agent Explorateur - Planification A*")
    wn.bgcolor("lightgray")
    wn.setworldcoordinates(-10, -10, TAILLE_GRILLE*TAILLE_CASE + 10, TAILLE_GRILLE*TAILLE_CASE + 10)
    wn.tracer(0) # Accélère le dessin initial

    drawer = turtle.Turtle()
    drawer.hideturtle()
    drawer.penup()

    # Dessiner obstacles (Rouge)
    drawer.color("red")
    for (x, y) in OBSTACLES:
        drawer.goto(x * TAILLE_CASE, y * TAILLE_CASE)
        drawer.dot(TAILLE_CASE - 5)

    # Dessiner Cible (Vert)
    drawer.color("green")
    drawer.goto(GOAL[0] * TAILLE_CASE, GOAL[1] * TAILLE_CASE)
    drawer.dot(TAILLE_CASE - 5)
    
    wn.update()
    return wn

def executer_chemin_turtle(chemin):
    robot = turtle.Turtle()
    robot.shape("triangle")
    robot.color("blue")
    robot.penup()
    
    # Position initiale
    robot.goto(START[0] * TAILLE_CASE, START[1] * TAILLE_CASE)
    robot.setheading(0) # Pointe vers la droite (Est)
    
    # Traduction du chemin en actions (Avancer / Tourner)
    for i in range(1, len(chemin)):
        noeud_actuel = chemin[i-1]
        noeud_suivant = chemin[i]
        
        dx = noeud_suivant[0] - noeud_actuel[0]
        dy = noeud_suivant[1] - noeud_actuel[1]
        
        # Calcul de l'angle cible
        if dx == 1: angle_cible = 0      # Est
        elif dx == -1: angle_cible = 180 # Ouest
        elif dy == 1: angle_cible = 90   # Nord
        elif dy == -1: angle_cible = 270 # Sud
        
        # Action : Tourner
        robot.setheading(angle_cible) 
        
        # Action : Avancer
        robot.forward(TAILLE_CASE)
        time.sleep(0.3) # Pause pour voir l'animation

if __name__ == "__main__":
    # 1. Afficher les résultats propres dans la console
    chemin_optimal = afficher_resultats()
    
    # 2. Lancer l'environnement graphique et exécuter le chemin
    if chemin_optimal:
        print("Lancement de la simulation Turtle avec le chemin A*...")
        wn = dessiner_environnement()
        
        # Ligne ajoutée pour réactiver l'animation visuelle du robot
        wn.tracer(1) 
        
        executer_chemin_turtle(chemin_optimal)
        wn.mainloop()
    else:
        print("Erreur : Aucun chemin trouvé pour le robot.")