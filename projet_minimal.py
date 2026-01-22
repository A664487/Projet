import random 
import numpy as np
import matplotlib.pyplot as plt

# ligne a ajouter pour visualiser la fenetre graphique sous spyder
# %matplotlib qt{5}


# taille de la grille
N=30 # lignes
M=30 # colonnes

# Population de départ des proies et des prédateurs
L=200    # Lapins       
P=40    # Prédateurs   

# chance de reproduction
L_CHANCE_REPRO=0.02             # probabilité de reproduction des lapins 
L_NB_REPRO=2                    # nombre de petis lapins max à la naissance 

P_CHANCE_REPRO=0.055              # probabilité de reproduction des loups
P_NB_REPRO=2                    # nombre de petits loups max à la naissance 

# énergie consommée à chaque tour
L_NRJ_STEP=0.18                  # energie consomme par tour pour un lapin 
P_NRJ_STEP=0.05                 # energie consomme par tour pour un loup 


# Croissance de l'herbe par tour
Qh=0.02                       

# Quantité d'herbe mangée par un lapin par tour
Qm=0.1                       

# nombre maximal d'iterations avant arrêt du programme
MAX_ITER=500                  

### GESTION DE L'HERBE ###

def creer_matrice_herbe(x=N,y=M):
    matrice_herbe = np.random.random((x, y)) # prend une valeur aléatoire en 0 et 1 
    return matrice_herbe

def croissance_herbe(matrice_herbe, taux_croissance=Qh,):  # modifier la matrice d'herbe pour faire croitre l'herbe jusqu'à 1 au maximum
    matrice_herbe += Qh # ajoute Qh à la matrice herbe
    matrice_herbe=np.minimum(matrice_herbe, np.ones_like((matrice_herbe))) # fixe le minimum de la matrice herbe
    matrice_herbe=np.maximum(matrice_herbe, np.zeros_like((matrice_herbe))) # fixe le maximum de la matrice herbe
    return matrice_herbe

## GESTION DE L'AFFICHAGE ###

def update_plot(global_plot, grass, grass_qty, prey_population, prey_pop_size, predator_population, predator_pop_size):
    """Update 2D environment plot and population line plot.
    
    Args:
        global_plot (tuple): Tuple with the figure container and a tuple with the two subplots.
        grass (array): Numpy array representing the environment.
        grass_qty (list): List with grass quantity for each step of the simulation.
        prey_population (list): List of individuals. Each individual is a dictionary with at least 'x' and 'y' keys.
        prey_pop_size (list): List of number of individuals for each step.
        predator_population (list): List of individuals. Each individual is a dictionary with at least 'x' and 'y' keys.
        predator_pop_size (list): List of number of individuals for each step.
    """

    ### NE PAS CHANGER CETTE FONCTION ###

    fig = global_plot[0]
    ax1, ax2 = global_plot[1]

    # Plots
    ax1.cla()
    ax2.cla()

    ax1.imshow(grass, cmap='Greens', vmin=0, vmax=1) # affichage de la matrice d'herbe

    # courbe du nombre de proies
    preys_x = []
    preys_y = []
    for idx in range(len(prey_population)):
        preys_x.append(prey_population[idx]['x'])
        preys_y.append(prey_population[idx]['y'])
    ax1.scatter(preys_x, preys_y, color='b', marker=4, label='Proies') # affichage de la courbe proie
    
    # courbe du nombre de predateurs
    predators_x = []
    predators_y = []
    for idx in range(len(predator_population)):
        predators_x.append(predator_population[idx]['x'])
        predators_y.append(predator_population[idx]['y'])
    ax1.scatter(predators_x, predators_y, color='r', marker=5, label='Predateurs') # affichage de la courbe predateur

    ax1.legend(loc='upper right') # location des légendes sur le graphique

    ax2.plot(grass_qty, color='g', label='Evolution de l herbe en fonction du nombre de tours') # affichage de la courbe herbe
    ax2.plot(prey_pop_size, color='b', label='Evolution du nombre de proies en fonction du nombre de tours') # affichage de la courbe proie
    ax2.plot(predator_pop_size, color='r', label='Evolution du nombre de predateurs en fonction du nombre de tours') # affichage de la courbe predateur
    ax2.legend(loc='upper right')

    plt.suptitle('Simulation ecosystème proies/predateurs', color='r') # affichage d'un titre

    # affichage sur la fenetre graphique
    fig.canvas.flush_events()
    fig.canvas.draw()

    plt.pause(0.001) # pause pour voir l'affichage bouger

def set_plot(width=20, height=10):
    """Initialize plot with two empty subplots.

    Args:
        width (float, optional): Width of the plot. Defaults to 25.6 (suits for 2560*1440 screen).
        height (float, optional): Height of the plot. Defaults to 13.3 (suits for 2560*1440 screen).

    Returns:
        tuple: First element of tuple is the figure container. Second element of the tuple is a tuple with the two
        subplots.
    """
    ### NE PAS CHANGER CETTE FONCTION ###
    return plt.subplots(1, 2, figsize=(width, height))


### SIMULATION ###

def creer_proie(x=N, y=M):  # fonction qui permet de creer une proie
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1
        }
    animal['x']=random.randint(0,x-1) # la proie se met aléatoirement sur l'axe des x 
    animal['y']=random.randint(0,y-1) # la proie se met aléatoirement sur l'axe des y
    animal['energie']=1 # l'animal apparaît avec une énergie maximum 
    return animal

def creer_predateur(x=N, y=M): # fonction qui permet de creer un predateur 
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1
        }
    animal['x']=random.randint(0,x-1) # le prédateur se met aléatoirement sur l'axe des x 
    animal['y']=random.randint(0,y-1) # le prédateur se met aléatoirement sur l'axe des y
    animal['energie']=1 # l'animal apparaît avec une énergie maximum 
    return animal

def distance_entre_animaux(a1,a2): # calcul de la distance entre animaux 
    d = (abs(a1['x'])-abs(a2['y']))+(abs(a1['y'])-abs(a2['x']))
    return d
    
def deplacer_proie(p,nb_case=1, x=N, y=M): # fonction qui permet aux proies de se déplacer aléatoirement sur la matrice herbe
    if p['energie'] > nb_case*0.05 :
        p['energie'] -= 0.05
        a=random.randint(0,1) 
        if a == 0 : 
            b=random.randint(0,1)
            if b == 0 and p['x'] < x-1: 
                p['x'] += 1
            elif b==1 and p['x'] >= x-1 : 
                p['x'] -= 1
        else : 
            b=random.randint(0,1)
            if b == 1 and p['y'] < y-1 : 
                p['y'] += 1 
            elif b==0 and p['y'] >= y-1 :  
                p['y'] -= 1
        return True
    
def deplacer_predateur(p,nb_case=1, x=N, y=M): # fonction qui permet aux predateurs de se déplacer aléatoirement sur la matrice herbe
    if p['energie'] > nb_case*0.05 :  
        p['energie'] -= 0.05
        a=random.randint(0,1)
        if a == 0 : 
            b=random.randint(0,1)
            if b == 0 and p['x'] < x-1: 
                p['x'] += 1
            elif b==1 and p['x'] >= x-1 : 
                p['x'] -= 1
        else : 
            b=random.randint(0,1)
            if b == 1 and p['y'] < y-1 : 
                p['y'] += 1 
            elif b==0 and p['y'] >= y-1 :  
                p['y'] -= 1 
        return True

def manger_herbe(lapin,matrice_herbe,coeff=Qm): # fonction qui permet aux lapins de manger l'herbe puis de gagner de l'energie
    if lapin['energie'] < 1:
        matrice_herbe[lapin['y']][lapin['x']]-=coeff
        lapin['energie']+=coeff
        return True

def manger_lapin(pred,liste_lapins,nb_case=0): # fonction qui permet aux predateurs de manger les lapins puis de gagner de l'energie
    if pred['energie']<1:
        for lapin in liste_lapins:
            if pred['x']==lapin['x'] and lapin['y']==pred['y']:
                liste_lapins.remove(lapin)
                pred['energie']=1
    return True       

def reproduction_proie(proie,liste_proies,proba_repro=L_CHANCE_REPRO,nb_repro=L_NB_REPRO): # fonction qui permet aux proies de se reproduire aléatoirement entre elles ou toute seule, leur produit apparaît aléatoirement sur la matrice herbe
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        randomnb=random.randint(1,nb_repro)
        for i in range(nb_repro) : 
            liste_proies.append(creer_predateur(x=N, y=M))
    return True

def reproduction_predateur(pred,liste_predateurs,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO): # fonction qui permet aux predateurs de se reproduire aléatoirement entre eux ou tout seul, leur produit apparaît aléatoirement sur la matrice herbe
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        randomnb=random.randint(1,nb_repro)
        for i in range(randomnb) : 
            liste_predateurs.append(creer_predateur(x=N, y=M))
    return True

def mort_epuisement_proie(p,L_NRJ_STEP,liste_proies,nb_case=1) : # fonction qui permet aux proies de disparaître de la matrice herbe quand elles ont plus d'energie
    for i in liste_proies :  
        if p['energie'] <nb_case*L_NRJ_STEP:
            liste_proies.remove(i)

def mort_epuisement_predateur(p,P_NRJ_STEP,liste_predateurs,nb_case=1) : # fonction qui permet aux predateurs de disparaître de la matrice herbe quand elles ont plus d'energie
    for i in liste_predateurs: 
        if p['energie'] < nb_case*P_NRJ_STEP : 
            liste_predateurs.remove(i)

def simulation(x=N, y=M, init_nb_proies=L, init_nb_predateurs=P):

    # creer la matrice contenant l'herbe
    matrice_herbe = creer_matrice_herbe()
    
    # exemple pour changer la valeur de l'herbe dans la matrice
    matrice_herbe[0][3] = 0.8  # Une cellule est plus verte que les autres
    
    # creation du nombre initial de proies et de prédateurs
    liste_proies = []  # Liste de proies 
    for i in range(L) : 
        b=creer_proie(x=N, y=M)
        liste_proies.append(b)
        
    liste_predateurs = []  # Liste de predateurs
    for i in range(P) : 
        a=creer_predateur(x=N, y=M)
        liste_predateurs.append(a)

    # Statistiques de départ (taille des listes) # A CONSERVER
    stats_proies_nb = [len(liste_proies)]  # Liste contenant l'évolution du nombre de proies
    stats_predateurs_nb = [len(liste_predateurs)]  # Liste contenant l'évolution du nombre de predateurs
    stats_herbe_somme = [np.sum(matrice_herbe)]  # Somme des valeurs des cellules pour voir la progression de l'herbe

    global_plot = set_plot() # definition du graphique de départ # A CONSERVER

    for s in range(MAX_ITER): # boucle sur le nombre maximal d'itérations
        print(f'Etape {s}')
        
        # gestion de l'herbe
        # faire croitre l'herbe
        matrice_herbe=croissance_herbe(matrice_herbe, taux_croissance=Qh)
        
        # deplacements
        for lapin in liste_proies:
            deplacer_proie(lapin,nb_case=1, x=N, y=M)
        for loup in liste_predateurs:
            deplacer_predateur(loup,nb_case=1, x=N, y=M)

        # morts d'épuisement (energie nulle ?) 
        for lapin in liste_proies:
            mort_epuisement_proie(lapin,L_NRJ_STEP,liste_proies,nb_case=1)
        for loup in liste_predateurs:
            mort_epuisement_predateur(loup,P_NRJ_STEP,liste_predateurs,nb_case=1)

        # reproductions ? 
        for loup in liste_predateurs:
            reproduction_predateur(loup,liste_predateurs,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO)
        for lapin in liste_proies:
            reproduction_proie(lapin,liste_proies,proba_repro=L_CHANCE_REPRO,nb_repro=L_NB_REPRO)

        # lapins mangent l'herbe
        for lapin in liste_proies:
            manger_herbe(lapin,matrice_herbe,coeff=Qm)

        # predateurs chassent les lapins 
        for pred in liste_predateurs:
            manger_lapin(pred,liste_proies,nb_case=0)
    
        # mettre à jour les stats (a conserver)
        stats_proies_nb.append(len(liste_proies))  # Liste contenant l'évolution du nombre de proies
        stats_predateurs_nb.append(len(liste_predateurs)) # Liste contenant l'évolution du nombre de predateurs
        stats_herbe_somme.append(np.sum(matrice_herbe))  # Somme des valeurs des cellules pour voir la progression de l'herbe

        # afficher les courbes (à conserver)
        update_plot(global_plot, matrice_herbe, stats_herbe_somme, liste_proies, stats_proies_nb, liste_predateurs, stats_predateurs_nb)

    plt.waitforbuttonpress() # pour garder l'affichage ouvert

if __name__ == "__main__":
    simulation(y=30, x=30, init_nb_proies=20, init_nb_predateurs=20)