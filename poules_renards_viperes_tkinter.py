import random 
import numpy as np
import matplotlib.pyplot as plt 
import tkinter as tk

# taille de la grille
N=30 # lignes
M=30 # colonnes


# Population de départ des proies et des prédateurs
P=50 # Lapins      
R=50  # Prédateurs   
V=50  # Carottes 

# chance de reproduction
P_CHANCE_REPRO=0.11             # probabilité de reproduction des lapins 
P_NB_REPRO=1                  # nombre de petis lapins max à la naissance 
R_CHANCE_REPRO=0.18           # probabilité de reproduction des loups  
R_NB_REPRO=1                   # nombre de petits loups max à la uy  


V_CHANCE_REPRO=0.18           # probabilité de reproduction des loups  
V_NB_REPRO=1            
# énergie consommée à chaque tour
P_NRJ_STEP=0.25               # energie consomme par tour pour un lapin  
R_NRJ_STEP=0.07               # energie consomme par tour pour un loup  
V_NRJ_STEP=0.065


# Croissance de l'herbe par tour
Qh = 0.01                         
# Quantité d'herbe mangée par un lapin par tour
Qm = 0.25                        


# nombre maximal d'iterations avant arrêt du programme
MAX_ITER=500                    


### GESTION DE L'HERBE ###


def creer_matrice_herbe(x=N,y=M):
    matrice_herbe = np.random.random((x, y)) # remplie à 100% à modifier
    # aléatoire entre 0 et 1 ?
    return matrice_herbe


def croissance_herbe(matrice_herbe, taux_croissance=Qh):
    matrice_herbe += Qh
    matrice_herbe=np.minimum(matrice_herbe, np.ones_like((matrice_herbe)))
    matrice_herbe=np.maximum(matrice_herbe, np.zeros_like((matrice_herbe)))
    # modifier la matrice d'herbe pour faire croitre l'herbe jusqu'à 1 au maximum
    return matrice_herbe


## GESTION DE L'AFFICHAGE ###


def update_plot(global_plot, grass, grass_qty, poule_population, poule_pop_size, renard_population, renard_pop_size, vipere_population, viperes_pop_size):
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


    poule_x = []
    poule_y = []
    for idx in range(len(poule_population)):
        poule_x.append(poule_population[idx]['x'])
        poule_y.append(poule_population[idx]['y'])
    ax1.scatter(poule_x, poule_y, color='blue',label='Poules', marker=4)


    # courbe du nombre de predateurs
    renard_x = []
    renard_y = []
    for idx in range(len(renard_population)) :
        renard_x.append(renard_population[idx]['x'])
        renard_y.append(renard_population[idx]['y'])
    ax1.scatter(renard_x, renard_y, color='orange',label='Renards', marker=5)


    # courbe du nombre de carottes 
    vipere_x=[]
    vipere_y=[]
    for idx in range(len(vipere_population)) : 
        vipere_x.append(vipere_population[idx]['x'])
        vipere_y.append(vipere_population[idx]['y'])
    ax1.scatter(vipere_x, vipere_y, color='purple', label='Viperes', marker=7)

    ax1.legend(loc='upper right')

    ax2.plot(grass_qty, color='green', label='Evolution de l herbe')
    ax2.plot(poule_pop_size, color='blue', label='Evolution des poules')
    ax2.plot(renard_pop_size, color='orange', label='Evolution des renards')
    ax2.plot(viperes_pop_size,color='purple', label='Evolution des viperes')

    ax2.legend(loc='upper right')

    plt.suptitle('Simulation poules renards viperes', color='r')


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
def creer_renard(x=N, y=M) : 
    carottes={
        'x' : -1, 
        'y' : -1,
        'energie':-1,
    }
    carottes['x']=random.randint(0,x-1)
    carottes['y']=random.randint(0,y-1)
    carottes['energie']=1
    return carottes

def creer_vipere(x=N, y=M):
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        }
    
    animal['x']=random.randint(0,x-1)
    animal['y']=random.randint(0,y-1)
    animal['energie']=1
    return animal


def creer_poule(x=N, y=M):#ajout d'un nouveau prédateur
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        }
    animal['x']=random.randint(0,x-1)
    animal['y']=random.randint(0,y-1)
    animal['energie']=1 
    return animal


def distance_entre_animaux(a1,a2):
    d = abs((a1['x'])-(a2['x']))+abs((a1['y'])-(a2['y']))
    return d

def deplacer_vipere(p,V_NRJ_STEP,nb_case=1, x=N, y=M): 
    if p['energie'] > nb_case*V_NRJ_STEP :
        p['energie'] -= V_NRJ_STEP*nb_case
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
    
def deplacer_poule(p,P_NRJ_STEP,nb_case=1, x=N, y=M):

    if p['energie'] > nb_case*P_NRJ_STEP :
        p['energie'] -= V_NRJ_STEP*nb_case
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
    
def deplacer_renard(p,R_NRJ_STEP,nb_case=1, x=N, y=M):
    if p['energie'] > nb_case*R_NRJ_STEP :
        p['energie'] -= R_NRJ_STEP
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

def manger_herbe(poule,matrice_herbe,coeff=Qm):#Les poules mangent de l'herbe
    if poule['energie']<1 and matrice_herbe[poule['y']][poule['x']]>=coeff:
        matrice_herbe[poule['y']][poule['x']]-=coeff
        poule['energie']+=coeff
        return True

def manger_poule(renard,liste_poules,nb_case=0):#Les renards mangent les poules
    if renard['energie']<1:
        for poule in liste_poules:
            if renard['x']==poule['x'] and poule['y']==renard['y']:
                liste_poules.remove(poule)
                renard['energie']=1
    return True    

def manger_vipere(poule,liste_viperes,nb_case=0): # les poules mangent les viperes
    if poule['energie']<1:
        for vipere in liste_viperes:
            if poule['x']==vipere['x'] and vipere['y']==poule['y']:
                liste_viperes.remove(vipere)
                poule['energie']=1
    return True  
        
def manger_renard(vipere,liste_renards,nb_case=0): # les viperes mangent les renards
    if vipere['energie']<1:
        for renard in liste_renards:
            if renard['x']==vipere['x'] and vipere['y']==renard['y']:
                liste_renards.remove(renard)
                vipere['energie']=1
    return True          

def reproduction_poule(poule, liste_poules, proba_repro=P_CHANCE_REPRO, nb_repro=P_NB_REPRO):     
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for i in range(nb_repro) : 
            liste_poules.append(creer_poule(x=N, y=M))
    return True

def reproduction_renard(renard, liste_renards,proba_repro=R_CHANCE_REPRO,nb_repro=R_NB_REPRO):
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for i in range(nb_repro) : 
            liste_renards.append(creer_renard(x=N, y=M))
    return True

def reproduction_vipere(vipere, liste_viperes,proba_repro=V_CHANCE_REPRO,nb_repro=V_NB_REPRO):
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for i in range(nb_repro) : 
            liste_viperes.append(creer_vipere(x=N, y=M))
    return True

def mort_epuisement_poule(p,P_NRJ_STEP,liste_poules,nb_case=1) :
    for i in liste_poules :  
        if p['energie'] <nb_case*P_NRJ_STEP:
            liste_poules.remove(i)

def mort_epuisement_renard(p,R_NRJ_STEP,liste_renards,nb_case=1) : 
    for i in liste_renards: 
        if p['energie'] < nb_case*R_NRJ_STEP : 
            liste_renards.remove(i)

def mort_epuisement_vipere(p,V_NRJ_STEP,liste_viperes,nb_case=1) : 
    for i in liste_viperes: 
        if p['energie'] < nb_case*V_NRJ_STEP : 
            liste_viperes.remove(i)

def mort_vieillesse_poule(p,liste_poules) : 
    if p['age'] == 100 : 
        for i in liste_poules : 
            liste_poules.remove(i)

def mort_vieillesse_renard(p, liste_renards) : 
    if p['age'] == 100 : 
        for i in liste_renards : 
            liste_renards.remove(i)

def simulation(x=N, y=M, init_nb_poule=P, init_nb_renard=R,init_nb_vipere=V):
     
    # creer la matrice contenant l'herbe
    matrice_herbe = creer_matrice_herbe()
    
    # exemple pour changer la valeur de l'herbe dans la matrice
    matrice_herbe[0][3] = 0.8  # Une cellule est plus verte que les autres
    
    # creation du nombre initial de proies et de prédateurs
    liste_poules = []  # Liste de proies  
    for i in range(P) : 
        b=creer_poule(x=N, y=M)
        liste_poules.append(b)
        
    liste_renards = []  # Liste de predateurs  
    for i in range(R) : 
        a=creer_renard(x=N, y=M)
        liste_renards.append(a)


    liste_viperes=[]
    for i in range(V) : 
        c=creer_vipere(x=N, y=M) 
        liste_viperes.append(c)


    # Statistiques de départ (taille des listes) # A CONSERVER
    stats_poules_nb = [len(liste_poules)]  # Liste contenant l'évolution du nombre de proies
    stats_renards_nb = [len(liste_renards)]  # Liste contenant l'évolution du nombre de predateurs
    stats_viperes_nb = [len(liste_viperes)] # Liste contenant l'écolution du nombre de carottes
    stats_herbe_somme = [np.sum(matrice_herbe)]  # Somme des valeurs des cellules pour voir la progression de l'herbe


    global_plot = set_plot() # definition du graphique de départ # A CONSERVER


    for s in range(MAX_ITER): # boucle sur le nombre maximal d'itérations
        print(f'Etape {s}')
        
        # gestion de l'herbe  
        # faire croitre l'herbe
        matrice_herbe=croissance_herbe(matrice_herbe, taux_croissance=Qh)


        # deplacements  
        for poule in liste_poules:
            deplacer_poule(poule,P_NRJ_STEP,nb_case=1, x=N, y=M)

        for renard in liste_renards:
            deplacer_renard(renard,R_NRJ_STEP, nb_case=1, x=N, y=M)

        for vipere in liste_viperes:
            deplacer_vipere(vipere,V_NRJ_STEP, nb_case=1, x=N, y=M)


        # morts d'épuisement (energie nulle ?)  
        for poules in liste_poules:
            mort_epuisement_poule(poules,P_NRJ_STEP,liste_poules,nb_case=1)


        for renard in liste_renards:
            mort_epuisement_renard(renard,R_NRJ_STEP,liste_renards,nb_case=1)

        for vipere in liste_viperes:
            mort_epuisement_vipere(vipere,V_NRJ_STEP,liste_viperes,nb_case=1)



        # reproductions ?     
        for poule in liste_poules :
            reproduction_poule(poule,liste_poules,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO)


        for renard in liste_renards :
            reproduction_renard(renard,liste_renards,proba_repro=R_CHANCE_REPRO,nb_repro=R_NB_REPRO)


        for vipere in liste_viperes :
            reproduction_renard(vipere,liste_viperes,proba_repro=V_CHANCE_REPRO,nb_repro=V_NB_REPRO)


        # lapins mangent l'herbe  
        for poule in liste_poules:
            manger_herbe(poule,matrice_herbe,coeff=Qm)
        for poule in liste_poules:
            manger_vipere(poule,liste_viperes,nb_case=0)
        # predateurs chassent les lapins  
        for renard in liste_renards:
            manger_poule(renard,liste_poules,nb_case=0)

        for vipere in liste_viperes:
            manger_renard(vipere,liste_renards,nb_case=0)

        # mettre à jour les stats (a conserver)
        stats_poules_nb.append(len(liste_poules))  # Liste contenant l'évolution du nombre de proies
        stats_renards_nb.append(len(liste_renards)) # Liste contenant l'évolution du nombre de predateurs
        stats_viperes_nb.append(len(liste_viperes))
        stats_herbe_somme.append(np.sum(matrice_herbe))  # Somme des valeurs des cellules pour voir la progression de l'herbe


        # afficher les courbes (à conserver)
        update_plot(global_plot, matrice_herbe, stats_herbe_somme, liste_poules, stats_poules_nb, liste_renards, stats_renards_nb, liste_viperes, stats_viperes_nb)
    plt.waitforbuttonpress() # pour garder l'affichage ouvert

if __name__ == "__main__":
    simulation(y=30, x=30, init_nb_poule=20, init_nb_renard=20,init_nb_vipere=20)

