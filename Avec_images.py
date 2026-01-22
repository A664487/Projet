import random 
import numpy as np
import matplotlib.pyplot as plt 

# taille de la grille
N=30 # lignes
M=30 # colonnes

# Population de départ des proies et des prédateurs
L=150 # Lapins       
P=20  # Prédateurs   
C=5 # Carottes 

# chance de reproduction
L_CHANCE_REPRO=0.15             # probabilité de reproduction des lapins 
L_NB_REPRO=1                  # nombre de petis lapins max à la naissance 

P_CHANCE_REPRO=0.09           # probabilité de reproduction des loups 
P_NB_REPRO=1                   # nombre de petits loups max à la naissance 

C_CHANCE_APPAR=0.05
C_NB_APPAR=1

# énergie consommée à chaque tour
L_NRJ_STEP=0.1               # energie consomme par tour pour un lapin 
P_NRJ_STEP=0.14               # energie consomme par tour pour un loup 

# Croissance de l'herbe par tour
Qh = 0.15                       
# Quantité d'herbe mangée par un lapin par tour
Qm = 0.2                       

# nombre maximal d'iterations avant arrêt du programme
MAX_ITER=500                  

### GESTION DE L'HERBE ###

def creer_matrice_herbe(x=N,y=M): # création de la matrice herbe 
    matrice_herbe = np.random.random((x, y)) 
    return matrice_herbe

def croissance_herbe(matrice_herbe, taux_croissance=Qh): # croissance de l'herbe 
    matrice_herbe += Qh
    matrice_herbe=np.minimum(matrice_herbe, np.ones_like((matrice_herbe)))
    matrice_herbe=np.maximum(matrice_herbe, np.zeros_like((matrice_herbe)))
    return matrice_herbe

## GESTION DE L'AFFICHAGE ###

def update_plot(global_plot, grass, grass_qty, prey_population, prey_pop_size, predator_population, predator_pop_size, carotte_population, carottes_pop_size):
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

    preys_x = []
    preys_y = []
    for idx in range(len(prey_population)):
        preys_x.append(prey_population[idx]['x'])
        preys_y.append(prey_population[idx]['y'])
        ax1.annotate('', xy=(preys_x[idx], preys_y[idx]))
        ax1.imshow(plt.imread('lapin-removebg-preview.png'), extent=[preys_x[idx]-0.5, preys_x[idx]+0.5, preys_y[idx]-0.5, preys_y[idx]+0.5])

    # courbe du nombre de predateurs
    predators_x = []
    predators_y = []
    for idx in range(len(predator_population)) :
        predators_x.append(predator_population[idx]['x'])
        predators_y.append(predator_population[idx]['y'])
        ax1.annotate('', xy=(predators_x[idx], predators_y[idx]))
        ax1.imshow(plt.imread('loup3-removebg-preview.png'), extent=[predators_x[idx]-0.5, predators_x[idx]+0.5, predators_y[idx]-0.5, predators_y[idx]+0.5])

    ax2.plot(grass_qty, color='g', label='Evolution de l herbe en fonction du nombre de tours')
    ax2.plot(prey_pop_size, color='b', label='Evolution du nombre de proies en fonction du nombre de tours')
    ax2.plot(predator_pop_size, color='r', label='Evolution du nombre de predateurs en fonction du nombre de tours')
    ax2.legend(loc='upper right')

    plt.suptitle('Simulation ecosystème proies/predateurs/carottes', color='r') # affichage d'un titre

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

def creer_carottes(x=N, y=M) : # creation des carottes 
    carottes={
        'x' : -1, 
        'y' : -1, 
        'age' : 0
    }
    carottes['x']=random.randint(0,x-1)
    carottes['y']=random.randint(0,y-1)
    return carottes

def creer_proie(x=N, y=M): # creation des proies 
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        'age' : -1
        }
    animal['x']=random.randint(0,x-1)
    animal['y']=random.randint(0,y-1)
    animal['energie']=1
    return animal

def creer_predateur(x=N, y=M): # creation des predateurs 
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        'age' : -1
        }
    animal['x']=random.randint(0,x-1)
    animal['y']=random.randint(0,y-1)
    animal['energie']=1 
    return animal

def distance_entre_animaux(a1,a2): # fonction qui permet de connaître la distance entre les proies et les predateurs 
    d = (abs(a1['x'])+abs(a2['y']))-(abs(a1['y'])+abs(a2['x']))
    return d

def deplacer_proie(lapin,liste_predateurs,L_NRJ_STEP,nb_case=1, x=N, y=M):
        deplacement=10000
        #position des possibilités du prochain déplacement
        posE={'x':lapin['x']+1,'y':lapin['y']}
        posO={'x':lapin['x']-1,'y':lapin['y']}
        posS={'x':lapin['x'],'y':lapin['y']+1}
        posN ={'x':lapin['x'],'y':lapin['y']-1}
        #dictionnaire contenant toutes les prochaines positions et la somme des distances avec les loups
        dist={
            'x+':[posE,0],
            'x-':[posO,0],
              'y+':[posS,0],
              'y-':[posN,0]}
        
        if lapin['energie']>nb_case*L_NRJ_STEP:
            lapin['energie'] -= L_NRJ_STEP*nb_case #se déplace si il a assez d'énérgie
            distP_L=4 #valeur pour passer en manuel ou automatique
            for loup in liste_predateurs:
                if distance_entre_animaux(loup,lapin)<distP_L:
                    distP_L=distance_entre_animaux(loup,lapin) #detecte le loup le plus proche<distP_L
            if distP_L<4: #mode manuel (le lapin se déplace sur la case où les loups sont le plus éloigné)
                for keys,values in dist.items():
                    sommedist=0
                    for loup in liste_predateurs:
                        if distance_entre_animaux(values[0],loup)==0:
                            sommedist+=10 
                        elif (values[0]['x']==30 and keys=="x+") or (values[0]['y']==30 and keys=="y+"):
                            sommedist+=1000 #évite que le lapin se déplace hors de la grille 
                        elif (values[0]['x']==-1 and keys=="x-") or (values[0]['y']==-1 and keys=="y-"):
                            sommedist+=1000
                        else:
                            sommedist+=1/distance_entre_animaux(values[0],loup)
                    values[1]+=sommedist
                for keys,values in dist.items():
                    if values[1]<deplacement:
                        deplacement=values[1]
                        axe1=keys[0]
                        axe2=keys
                lapin[axe1]=dist[axe2][0][axe1] #assigne au lapin la position où les loups sont le plus éloigné
            if distP_L>=4: #s'il n'y a pas de loup dans un rayon de 3 cases, le lapin se déplace aléatoirement
                a=random.randint(0,1)
                if a == 0 : 
                    b=random.randint(0,1)
                    if b == 0 and lapin['x'] < x-1:
                        lapin['x'] += 1
                    elif b==1 and lapin['x'] >= x-1 :
                        lapin['x'] -= 1
                else :
                    b=random.randint(0,1)
                    if b == 1 and lapin['y'] < y-1 : 
                        lapin['y'] += 1
                    elif b==0 and lapin['y'] >= y-1 :
                        lapin['y'] -= 1 
        return True
    
def deplacer_predateur(p,liste_proies,P_NRJ_STEP,nb_case=1, x=N, y=M): 
    if p['energie'] > nb_case*P_NRJ_STEP : 
        p['energie'] -= P_NRJ_STEP
        distP_L=3
        lapin_à_manger={}
        for lapin in liste_proies: #detecte le loup le plus proche<distP_L
            if distance_entre_animaux(p,lapin)<distP_L:
                distP_L=distance_entre_animaux(p,lapin)
                lapin_à_manger=lapin 
        if distP_L<3: #saute sur le lapin le plus groche dans un rayon de 2 cases
            p['x']=lapin_à_manger['x']
            p['y']=lapin_à_manger['y']
        if distP_L>=3: # s'il n'y a pas de lapin dans le rayon de distP_L cases, le loup se déplace aléatoirement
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

def manger_herbe(lapin,matrice_herbe,coeff=Qm): # fonction qui permet aux proies de manger l'herbe 
    if lapin['energie']<1 :
        matrice_herbe[lapin['y']][lapin['x']]-=coeff
        lapin['energie']+=coeff
        return True
    
def manger_carotte(proie, liste_carottes) : # fonction qui permet aux proies de manger les carottes 
    if proie['energie'] < 1:
        for carottes in liste_carottes:
            if proie['x']==carottes['x'] and carottes['y']==proie['y']:
                liste_carottes.remove(carottes)
                proie['energie']=1
        return True

def manger_lapin(pred,liste_lapins,nb_case=0): # fonction qui permet aux prédateurs de manger les proies 
    if pred['energie']<1:
        for lapin in liste_lapins:
            if pred['x']==lapin['x'] and lapin['y']==pred['y']:
                liste_lapins.remove(lapin)
                pred['energie']=1
    return True       

def reproduction_proie(proie, liste_proies, proba_repro=L_CHANCE_REPRO, nb_repro=L_NB_REPRO): # reproduction des proies sur la même case
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for lapin in liste_proies : 
            if proie['x']==lapin['x'] and lapin['y']==proie['y'] :  
                    if proie['age'] >= 25 :  
                        liste_proies.append(creer_proie(x=N, y=M))
                        proie['energie'] = 1 
    return True

def reproduction_predateur(pred, liste_predateurs,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO) : # reproduction des prédateurs sur la même case
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for loup in liste_predateurs : 
            if pred['x']==loup['x'] and loup['y']==pred['y'] :
                    if pred['age'] >= 0 :
                        liste_predateurs.append(creer_predateur(x=N, y=M))
                        pred['energie'] = 1 
    return True

def apparition_carottes(proie, liste_carottes, proba_appar=C_CHANCE_APPAR, nb_appar=C_NB_APPAR) : # apparition des carottes sur la matrice d'herbe 
    proba=random.random()
    if 0 < proba and proba < proba_appar : 
        for carottes in liste_carottes : 
            if proie['x'] == carottes['x'] and carottes['y'] == proie['y'] : 
                liste_carottes.remove(carottes)
                proie['energie'] = 1  

def mort_epuisement_proie(p,L_NRJ_STEP,liste_proies,nb_case=1) : # mort d'épuisement de la proie si elle a plus assez d'énergie pour se déplacer
    for i in liste_proies :  
        if p['energie'] < nb_case*L_NRJ_STEP:
            liste_proies.remove(i)

def mort_epuisement_predateur(p,P_NRJ_STEP,liste_predateurs,nb_case=1) : # mort d'épuisement du prédateur s'il a plus assez d'énergie pour se déplacer
    for i in liste_predateurs: 
        if p['energie'] < nb_case*P_NRJ_STEP : 
            liste_predateurs.remove(i)

def mort_vieillesse_proie(p, liste_proie) : # mort de la proie de vieillesse une fois qu'il a passé un certain nombe de tours 
    if p['age'] == 100 :
        for i in liste_proie : 
            liste_proie.remove(i)

def mort_vieillesse_predateur(p, liste_predateur) :  # mort du prédateur de vieillesse une fois qu'il a passé un certain nombe de tours 
    if p['age'] == 100 : 
        for i in liste_predateur : 
            liste_predateur.remove(i)

def carotte_perime(p, liste_carotte) :  # fonction qui enlève les carottes une fois qu'elles ont passées un certain nombre de tours 
    if p['age'] == 50 : 
        for i in liste_carotte : 
            liste_carotte.remove(i)

def simulation(x=N, y=M, init_nb_proies=L, init_nb_predateurs=P):
    matrice_herbe = creer_matrice_herbe()
    
    matrice_herbe[0][3] = 0.8  # Une cellule est plus verte que les autres
    
    # creation du nombre initial de proies et de prédateurs
    liste_proies = []  
    for i in range(L) : 
        b=creer_proie(x=N, y=M)
        liste_proies.append(b)
        
    liste_predateurs = []  
    for i in range(P) : 
        a=creer_predateur(x=N, y=M)
        liste_predateurs.append(a)

    liste_carottes=[]
    for i in range(C) : 
        c=creer_carottes(x=N, y=M) 
        liste_carottes.append(c)

    # Statistiques de départ (taille des listes) # A CONSERVER
    stats_proies_nb = [len(liste_proies)]  # Liste contenant l'évolution du nombre de proies
    stats_predateurs_nb = [len(liste_predateurs)]  # Liste contenant l'évolution du nombre de predateurs
    stats_carottes_nb = [len(liste_carottes)] # Liste contenant l'écolution du nombre de carottes
    stats_herbe_somme = [np.sum(matrice_herbe)]  # Somme des valeurs des cellules pour voir la progression de l'herbe

    global_plot = set_plot() # definition du graphique de départ # A CONSERVER

    for s in range(MAX_ITER): # boucle sur le nombre maximal d'itérations
        print(f'Etape {s}')
        
        matrice_herbe=croissance_herbe(matrice_herbe, taux_croissance=Qh)

        # deplacements 
        for lapin in liste_proies:
            deplacer_proie(lapin, liste_predateurs,L_NRJ_STEP,nb_case=1, x=N, y=M)

        for loup in liste_predateurs:
            deplacer_predateur(loup, liste_proies,P_NRJ_STEP,nb_case=1, x=N, y=M)

        # morts d'épuisement (energie nulle ?) 
        for lapin in liste_proies:
            mort_epuisement_proie(lapin,L_NRJ_STEP,liste_proies,nb_case=1)

        for loup in liste_predateurs:
            mort_epuisement_predateur(loup,P_NRJ_STEP,liste_predateurs,nb_case=1)

        # mort de vieillesse
        for lapin in liste_proies : 
            mort_vieillesse_proie(lapin,liste_proies)

        for loup in liste_predateurs : 
            mort_vieillesse_predateur(lapin,liste_predateurs)

        # reproductions/apparition   
        for loup in liste_predateurs :
            reproduction_predateur(loup,liste_predateurs,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO)
            loup['age'] += 1 

        for lapin in liste_proies :
            reproduction_proie(lapin,liste_proies,proba_repro=L_CHANCE_REPRO,nb_repro=L_NB_REPRO)
            lapin['age'] += 1

        for carottes in liste_carottes : 
            apparition_carottes(carottes, liste_carottes, proba_appar=C_CHANCE_APPAR, nb_appar=C_NB_APPAR)
            carottes['age'] += 1 

        # lapins mangent l'herbe 
        for lapin in liste_proies:
            manger_herbe(lapin,matrice_herbe,coeff=Qm)

        # predateurs chassent les lapins 
        for pred in liste_predateurs:
            manger_lapin(pred,liste_proies,nb_case=0)
        
        # carottes périmées 
        for carottes in liste_carottes : 
            carotte_perime(carottes, liste_carottes)
            carottes['age'] += 1 
    
        # mettre à jour les stats (a conserver)
        stats_proies_nb.append(len(liste_proies))  # Liste contenant l'évolution du nombre de proies
        stats_predateurs_nb.append(len(liste_predateurs)) # Liste contenant l'évolution du nombre de predateurs
        stats_carottes_nb.append(len(liste_carottes))
        stats_herbe_somme.append(np.sum(matrice_herbe))  # Somme des valeurs des cellules pour voir la progression de l'herbe

        # afficher les courbes (à conserver)
        update_plot(global_plot, matrice_herbe, stats_herbe_somme, liste_proies, stats_proies_nb, liste_predateurs, stats_predateurs_nb, liste_carottes, stats_carottes_nb)
    plt.waitforbuttonpress() # pour garder l'affichage ouvert

if __name__ == "__main__":
    simulation(y=30, x=30, init_nb_proies=20, init_nb_predateurs=20)