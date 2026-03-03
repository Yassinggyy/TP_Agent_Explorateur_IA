import turtle, random, time

# Étape 0: Initialisation du monde [cite: 1113]
wn = turtle.Screen() # [cite: 1116]
wn.bgcolor("lightgray") # [cite: 1117]
wn.title("Robot explorateur intelligent") # [cite: 1118]

# Robot [cite: 1119]
robot = turtle.Turtle() # [cite: 1120]
robot.shape("triangle") # [cite: 1121]
robot.color("blue") # [cite: 1122]
robot.penup() # [cite: 1123]
robot.speed(0) # [cite: 1124]

# Obstacles [cite: 1125]
obstacles = [] # [cite: 1126]
for i in range(5): # [cite: 1127]
    obs = turtle.Turtle() # [cite: 1128]
    obs.shape("square")
    obs.color("red")
    obs.penup()
    obs.goto(random.randint(-200, 200), random.randint(-200, 200)) # [cite: 1129]
    obstacles.append(obs)

# Étape 1: Perception [cite: 1130]
def detect_obstacle(robot, obstacles, distance=40): # [cite: 1131, 1132]
    """Renvoie True si un obstacle est trop proche."""
    for obs in obstacles:
        if robot.distance(obs) < distance:
            return True
    return False

# Étape 2: Décision et Action [cite: 1133]
def robot_step(robot, obstacles): # [cite: 1134, 1135]
    """Applique le cycle de décision."""
    if detect_obstacle(robot, obstacles): # [cite: 1136]
        # Si obstacle détecté -> tourner [cite: 1141]
        angle = random.choice([90, -90])
        robot.left(angle)
    else:
        # Sinon -> avancer [cite: 1141]
        robot.forward(10)

# Étape 3: Boucle principale [cite: 1137]
for step in range(200): # [cite: 1138]
    robot_step(robot, obstacles) # [cite: 1139, 1140]
    time.sleep(0.05) # Pause légère pour fluidifier l'animation visuelle

wn.mainloop()