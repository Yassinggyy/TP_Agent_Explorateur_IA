from collections import deque
import heapq

# --- Configuration de l'environnement ---
# Grille de 10x10. (x, y)
START = (0, 0)
GOAL = (8, 8)
# Liste d'obstacles (coordonnées)
OBSTACLES = {(2, 2), (2, 3), (2, 4), (5, 5), (6, 5), (7, 5), (8, 5)}

def get_voisins(noeud):
    """Retourne les voisins valides (haut, bas, gauche, droite) d'un nœud."""
    x, y = noeud
    voisins_potentiels = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
    voisins_valides = []
    for vx, vy in voisins_potentiels:
        # Limites de la grille (0 à 9) et vérification des obstacles
        if 0 <= vx < 10 and 0 <= vy < 10 and (vx, vy) not in OBSTACLES:
            voisins_valides.append((vx, vy))
    return voisins_valides

def reconstruire_chemin(came_from, current):
    """Reconstruit le chemin optimal à partir du dictionnaire des parents."""
    chemin = [current]
    while current in came_from and came_from[current] is not None:
        current = came_from[current]
        chemin.append(current)
    chemin.reverse()
    return chemin

# --- 1. Algorithme BFS (Recherche non informée) ---
# Utilise une file (FIFO) [cite: 858]
def bfs(start, goal):
    frontiere = deque([start])
    came_from = {start: None}
    
    while frontiere:
        current = frontiere.popleft() # FIFO
        
        if current == goal:
            return reconstruire_chemin(came_from, current)
            
        for voisin in get_voisins(current):
            if voisin not in came_from:
                came_from[voisin] = current
                frontiere.append(voisin)
    return None

# --- 2. Algorithme DFS (Recherche non informée) ---
# Utilise une pile (LIFO) [cite: 858]
def dfs(start, goal):
    frontiere = [start]
    came_from = {start: None}
    
    while frontiere:
        current = frontiere.pop() # LIFO
        
        if current == goal:
            return reconstruire_chemin(came_from, current)
            
        for voisin in get_voisins(current):
            if voisin not in came_from:
                came_from[voisin] = current
                frontiere.append(voisin)
    return None

# --- 3. Algorithme de Dijkstra (Recherche informée) ---
# Explore en utilisant le coût réel g(n) [cite: 16]
def dijkstra(start, goal):
    frontiere = []
    heapq.heappush(frontiere, (0, start))
    came_from = {start: None}
    g_score = {start: 0}
    
    while frontiere:
        current_g, current = heapq.heappop(frontiere)
        
        if current == goal:
            return reconstruire_chemin(came_from, current)
            
        for voisin in get_voisins(current):
            # Le coût pour se déplacer d'une case à l'autre est toujours de 1
            tentative_g = g_score[current] + 1
            
            if voisin not in g_score or tentative_g < g_score[voisin]:
                came_from[voisin] = current
                g_score[voisin] = tentative_g
                heapq.heappush(frontiere, (tentative_g, voisin))
    return None

# --- 4. Algorithme A* (Recherche informée) ---
# Utilise l'heuristique f(n) = g(n) + h(n) [cite: 18, 59]
def heuristique_manhattan(a, b):
    """Calcule la distance de Manhattan entre deux points a et b."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(start, goal):
    frontiere = []
    heapq.heappush(frontiere, (0, start))
    came_from = {start: None}
    g_score = {start: 0}
    # f_score = g_score + heuristique
    f_score = {start: heuristique_manhattan(start, goal)}
    
    while frontiere:
        _, current = heapq.heappop(frontiere)
        
        if current == goal:
            return reconstruire_chemin(came_from, current)
            
        for voisin in get_voisins(current):
            tentative_g = g_score[current] + 1
            
            if voisin not in g_score or tentative_g < g_score[voisin]:
                came_from[voisin] = current
                g_score[voisin] = tentative_g
                f_score[voisin] = tentative_g + heuristique_manhattan(voisin, goal)
                heapq.heappush(frontiere, (f_score[voisin], voisin))
    return None

# --- Exécution et comparaison ---
if __name__ == "__main__":
    print(f"Départ : {START} | Cible : {GOAL}")
    print("-" * 40)
    
    chemin_bfs = bfs(START, GOAL)
    print(f"BFS (Longueur: {len(chemin_bfs)-1}) -> {chemin_bfs}")
    
    chemin_dfs = dfs(START, GOAL)
    print(f"DFS (Longueur: {len(chemin_dfs)-1}) -> {chemin_dfs}")
    
    chemin_dijkstra = dijkstra(START, GOAL)
    print(f"Dijkstra (Longueur: {len(chemin_dijkstra)-1}) -> {chemin_dijkstra}")
    
    chemin_astar = a_star(START, GOAL)
    print(f"A* (Longueur: {len(chemin_astar)-1}) -> {chemin_astar}")