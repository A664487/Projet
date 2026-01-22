import random 
import numpy as np
import matplotlib.pyplot as plt 
import tkinter as tk 
 
# ligne a ajouter pour visualiser la fenetre graphique sous spyder
# %matplotlib qt{5}

# taille de la grille
N=30 # lignes
M=30 # colonnes

# nombre maximal d'iterations avant arrêt du programme
MAX_ITER=500                  


### GESTION DE L'HERBE ###

def creer_matrice_herbe(x=N,y=M):
    matrice_herbe = np.random.random((x, y))  # prend une valeur aléatoire en 0 et 1 
    return matrice_herbe

def croissance_herbe(matrice_herbe, taux_croissance=0.02): # modifier la matrice d'herbe pour faire croitre l'herbe jusqu'à 1 au maximum
    matrice_herbe += taux_croissance
    matrice_herbe=np.minimum(matrice_herbe, np.ones_like((matrice_herbe))) # fixe le minimum de la matrice herbe
    matrice_herbe=np.maximum(matrice_herbe, np.zeros_like((matrice_herbe)))  # fixe le maximum de la matrice herbe
    return matrice_herbe

## GESTION DE L'AFFICHAGE ###

def update_plot(global_plot, grass, grass_qty, prey_populationM, prey_populationF, prey_pop_sizeM, prey_pop_sizeF, predator_populationM, predator_populationF, predator_pop_sizeM, predator_pop_sizeF):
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

    preys_xM = []
    preys_yM = []
    preys_xF = []
    preys_yF = []
    for idx in range(len(prey_populationM)):
        preys_xM.append(prey_populationM[idx]['x'])
        preys_yM.append(prey_populationM[idx]['y'])
    ax1.scatter(preys_xM, preys_yM, color='b', label='proies males', marker=4)
    for idx in range(len(prey_populationF)) : 
        preys_xF.append(prey_populationF[idx]['x'])
        preys_yF.append(prey_populationF[idx]['y'])
    ax1.scatter(preys_xF, preys_yF, color='pink', label='proies femelles', marker=4)

    # courbe du nombre de predateurs
    predators_xM = []
    predators_yM = []
    predators_xF = []
    predators_yF = []
    for idx in range(len(predator_populationM)) :
        predators_xM.append(predator_populationM[idx]['x'])
        predators_yM.append(predator_populationM[idx]['y'])
    ax1.scatter(predators_xM, predators_yM , color='red', label='predateurs males', marker=7)
    for idx in range(len(predator_populationF)) :
        predators_xF.append(predator_populationF[idx]['x'])
        predators_yF.append(predator_populationF[idx]['y'])
    ax1.scatter(predators_xF, predators_yF, color='deeppink', label='predateurs femelles', marker=7)

    ax1.legend(loc='upper right')

    ax2.plot(grass_qty, color='g', label='evolution de la croissance d herbe')
    ax2.plot(prey_pop_sizeM, color='b', label='nombre de proies males en fonction du nombre de tours')
    ax2.plot(prey_pop_sizeF, color='pink', label='nombre de proies femelles en fonction du nombre de tours')
    ax2.plot(predator_pop_sizeM, color='r', label='nombre de predateurs males en fonction du nombre de tours')
    ax2.plot(predator_pop_sizeF, color='deeppink', label='nombre de predateurs femelles en fonction du nombre de tours')
    ax2.legend(loc='upper right')


    plt.suptitle('Simulation ecosystème proies/predateurs en prenant en compte le genre', color='r') # affichage d'un titre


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

def creer_proie(sexe,x=N, y=M):
    sexeanimal=''
    sx=random.randint(0,1)
    if sx==1:
        sexeanimal='f'
    if sx==0:
        sexeanimal='m'
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        'age' : -1,
        'sexe' : sexeanimal
        }
    animal['x']=random.randint(0,x-1) # la proie se met aléatoirement sur l'axe des x 
    animal['y']=random.randint(0,y-1) # la proie se met aléatoirement sur l'axe des y
    animal['energie']=1 # l'animal apparaît avec une énergie maximum 
    if sexe=='m':
        animal['sexe']='m'
    if sexe=='f':
        animal['sexe']='f'
    
    return animal


def creer_predateur(sexe,x=N, y=M):
    animal = {
        'x':-1,
        'y':-1,
        'energie':-1,
        'age' : -1,
        'sexe' : random.randint(0,1) 
        }
    animal['x']=random.randint(0,x-1) # le predateur se met aléatoirement sur l'axe des x 
    animal['y']=random.randint(0,y-1) # le predateur se met aléatoirement sur l'axe des y
    animal['energie']=1
    if sexe=='m':
        animal['sexe']='m'
    if sexe=='f':
        animal['sexe']='f'
    return animal


def distance_entre_animaux(a1,a2):
    d = abs((a1['x'])-(a2['x']))+abs((a1['y'])-(a2['y']))
    return d


def deplacer_proie(lapin, liste_predateurMF, L_NRJ_STEP,nb_case=1, x=N, y=M) : # fonction qui permet aux proies de fuir les predateurs 
        deplacement=10000
        #position du prochain déplacement
        posE={'x' : lapin['x']+1 , 'y' : lapin['y']}
        posO={'x' : lapin['x']-1 , 'y' : lapin['y']}
        posS={'x' : lapin['x'] , 'y' : lapin['y']+1}
        posN ={'x' : lapin['x'] , 'y' : lapin['y']-1}
        #dictionnaire contenant toutes les prochaines positions et la somme des distances avec les loups
        dist={
            'x+':[posE,0],
            'x-':[posO,0],
              'y+':[posS,0],
              'y-':[posN,0]
              }
        if lapin['energie'] > nb_case*L_NRJ_STEP :
            lapin['energie'] -= L_NRJ_STEP*nb_case #se déplace si il a assez d'énérgie
            distP_L = 4 #valeur pour passer en manuel ou automatique
            for loup in liste_predateurMF :
                if distance_entre_animaux(loup, lapin) < distP_L :
                    distP_L = distance_entre_animaux(loup, lapin) #detecte le loup le plus proche<distP_L
            if distP_L < 4: #mode manuel
                for keys,values in dist.items() :
                    sommedist = 0
                    for loup in liste_predateurMF :
                        if distance_entre_animaux(values[0],loup) == 0:
                            sommedist += 10
                        elif (values[0]['x'] == 30 and keys == "x+") or (values[0]['y'] == 30 and keys == "y+") :
                            sommedist += 1000
                        elif (values[0]['x'] == -1 and keys == "x-") or (values[0]['y'] == -1 and keys == "y-"):
                            sommedist += 1000
                        else:
                            sommedist += 1/distance_entre_animaux(values[0],loup)
                    values[1] += sommedist
                for keys,values in dist.items() :
                    if values[1] < deplacement : 
                        deplacement = values[1]
                        axe1 = keys[0]
                        axe2 = keys
                lapin[axe1] = dist[axe2][0][axe1]
            if distP_L>=4 :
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


def deplacer_predateur(p, liste_proieMF, P_NRJ_STEP,nb_case=2, x=N, y=M): # fonction qui permet au prédateur de sauter sur le lapin
    if p['energie'] > nb_case*P_NRJ_STEP : 
        p['energie'] -= P_NRJ_STEP*nb_case
        distP_L=3
        lapin_à_manger={}
        for lapin in liste_proieMF :
            if distance_entre_animaux(p,lapin)<distP_L:
                distP_L=distance_entre_animaux(p,lapin)
                lapin_à_manger=lapin #detecte le loup le plus proche<distP_L
        if distP_L<3:
            p['x']=lapin_à_manger['x']
            p['y']=lapin_à_manger['y']
        if distP_L>=3 :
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

def manger_herbe(lapin, matrice_herbe, coeff=0.1): # fonction qui permet aux proies de manger de l'herbe et de gagner de l'energie
    if lapin['energie']<1 and matrice_herbe[lapin['y']][lapin['x']]>coeff:
        matrice_herbe[lapin['y']][lapin['x']]-=coeff
        lapin['energie']+=coeff
        return True


def manger_lapin(pred,liste_proiesMF,liste_proiesM,liste_proiesF,nb_case=0): # fonction qui permet aux predateurs de manger des proies et de gagner de l'energie
    if pred['energie']<1 :
        for lapin in liste_proiesMF:
            if pred['x']==lapin['x'] and lapin['y']==pred['y']:
                liste_proiesMF.remove(lapin)
                if lapin in liste_proiesF:
                    liste_proiesF.remove(lapin)
                if lapin in liste_proiesM:
                    liste_proiesM.remove(lapin)
                
                pred['energie']=1
    return True       

def reproduction_proie(proie, liste_proiesMF,liste_proiesM,liste_proiesF, proba_repro=0.15, nb_repro=2): # fonction qui permet aux proies de se reproduire sur la meme case avec un genre different 
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for lapin in liste_proiesMF : 
            if proie['sexe'] != lapin['sexe'] : 
                if proie['x']==lapin['x'] and lapin['y']==proie['y'] :  
                    if proie['age'] >= 25 and proie['age'] >= 25 :  
                            newlap=creer_proie('sexe',x=N, y=M)
                            if newlap['sexe']=='f':
                                liste_proiesF.append(newlap)
                            if newlap['sexe']=='m':
                                liste_proiesM.append(newlap)
                            liste_proiesMF.append(newlap)
    return True

def reproduction_predateur(pred, liste_predateursMF,liste_predateursM,liste_predateursF, proba_repro=0.1,nb_repro=2): # focntion qui permet aux predateurs de se reprousuire sur la meme case avec un genre different 
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        for loup in liste_predateursMF : 
            if pred['sexe'] != loup['sexe'] :
                if pred['x']==loup['x'] and loup['y']==pred['y'] :
                    if pred['age'] >= 0 and pred['age'] >= 0 :
                            newloup=creer_proie('sexe',x=N, y=M)
                            if newloup['sexe']=='f':
                                liste_predateursF.append(newloup)
                            if newloup['sexe']=='m':
                                liste_predateursM.append(newloup)
                            liste_predateursMF.append(newloup)
    return True

def mort_epuisement_proie(p,L_NRJ_STEP, liste_proiesMF,liste_proiesM,liste_proiesF,nb_case=1) : # fonction qui permet aux proies de disparaître de la matrice herbe quand elles ont plus d'energie
    for i in liste_proiesMF:  
        if p['energie'] < nb_case*L_NRJ_STEP : 
            liste_proiesMF.remove(i)
            if i in liste_proiesF:
                liste_proiesF.remove(i)
            if i in liste_proiesM:
                liste_proiesM.remove(i)

def mort_epuisement_predateur(p, P_NRJ_STEP, liste_predateursMF,liste_predateursM,liste_predateursF, nb_case=1) : # fonction qui permet aux predateurs de disparaître de la matrice herbe quand elles ont plus d'energie
    for i in liste_predateursMF :  
        if p['energie'] <nb_case*P_NRJ_STEP : 
            liste_predateursMF.remove(i)
            if i in liste_predateursF:
                liste_predateursF.remove(i)
            if i in liste_predateursM:
                liste_predateursM.remove(i)

def mort_vieillesse_proie(p, liste_proieMF,liste_proiesM,liste_proiesF) : # fonction qui permet de faire disparaître les proies une fois qu'elles ont atteint un certain nombre de tours
    if p['age'] == 100 : 
        for i in liste_proieMF : 
            liste_proieMF.remove(i)
            if i in liste_proiesF:
                liste_proiesF.remove(i)
            if i in liste_proiesM:
                liste_proiesM.remove(i)

def mort_vieillesse_predateur(p, liste_predateurMF,liste_predateursM,liste_predateursF) : # fonction qui permet de faire disparaître les predateurs une fois qu'ils ont atteint un certain nombre de tours
    if p['age'] == 100 and p['age'] == 100 : 
        for i in liste_predateurMF : 
            liste_predateurMF.remove(i)
            if i in liste_predateursF:
                liste_predateursF.remove(i)
            if i in liste_predateursM:
                liste_predateursM.remove(i)

def simulation(x=N, y=M, init_nb_proies=200, init_nb_predateurs=40, L_CHANCE_REPRO=0.03, L_NB_REPRO=2, P_CHANCE_REPRO=0.05, P_NB_REPRO=2, L_NRJ_STEP=0.18, P_NRJ_STEP=0.06, Qh=0.02, Qm=0.1):
    
    # creer la matrice contenant l'herbe
    matrice_herbe = creer_matrice_herbe()
    
    # exemple pour changer la valeur de l'herbe dans la matrice
    matrice_herbe[0][3] = 0.8  # Une cellule est plus verte que les autres
    
    # creation du nombre initial de proies et de prédateurs
    liste_proiesF = []  # Liste de proies 
    femaleLap=random.randint(0,init_nb_proies)
    for i in range(femaleLap) : 
        b=creer_proie('f',x=N, y=M)
        liste_proiesF.append(b)
    
    # creation du nombre initial de proies et de prédateurs
    liste_proiesM = []  # Liste de proies 
    male=init_nb_proies-femaleLap
    for i in range(male) : 
        b=creer_proie('m',x=N, y=M)
        liste_proiesM.append(b)


    liste_proieMF=[] # liste comprenant le nombre de males et de femelles
    for i in liste_proiesM :
        liste_proieMF.append(i)
    for j in liste_proiesF :
        liste_proieMF.append(j)


    liste_predateursF = []  # Liste de predateurs 
    femaleLou = random.randint(0,init_nb_predateurs)
    for i in range(femaleLou) : 
        a=creer_predateur('f',x=N, y=M)
        liste_predateursF.append(a)
    
    liste_predateursM = []  # Liste de predateurs 
    male = init_nb_predateurs-femaleLou
    for i in range(male) : 
        a=creer_predateur('m',x=N, y=M)
        liste_predateursM.append(a)
    
    liste_predateurMF=[] # liste comprenant le nombre de males et de femelles
    for i in liste_predateursM :
        liste_predateurMF.append(i)
    for j in liste_predateursF :
        liste_predateurMF.append(j)

    # Statistiques de départ (taille des listes) # A CONSERVER
    stats_proies_nbF = [len(liste_proiesF)]  # Liste contenant l'évolution du nombre de proies femelles
    stats_proies_nbM = [len(liste_proiesM)] # Liste contenant l'évolution du nombre de proies males 
    stats_predateurs_nbF = [len(liste_predateursF)]  # Liste contenant l'évolution du nombre de predateurs femmelles
    stats_predateurs_nbM = [len(liste_predateursM)] # Liste contenant l'évolution du nombre de predateurs femmelles
    stats_herbe_somme = [np.sum(matrice_herbe)]  # Somme des valeurs des cellules pour voir la progression de l'herbe

    global_plot = set_plot() # definition du graphique de départ # A CONSERVER

    for s in range(MAX_ITER): # boucle sur le nombre maximal d'itérations
        print(f'Etape {s}')
        
        # gestion de l'herbe
        # faire croitre l'herbe
        matrice_herbe=croissance_herbe(matrice_herbe, taux_croissance=Qh)

        # deplacements
        for lapin in liste_proieMF :
            deplacer_proie(lapin, liste_predateurMF, L_NRJ_STEP,nb_case=1, x=N, y=M)

        for loup in liste_predateurMF :
            deplacer_predateur(loup, liste_proieMF, P_NRJ_STEP, nb_case=1, x=N, y=M)

        # morts d'épuisement
        for lapin in liste_proieMF :
            mort_epuisement_proie(lapin, L_NRJ_STEP, liste_proieMF,liste_proiesM,liste_proiesF, nb_case=1)

        for loup in liste_predateurMF :
            mort_epuisement_predateur(loup, P_NRJ_STEP, liste_predateurMF,liste_predateursM,liste_predateursF, nb_case=1)

        # mort de vieillesse
        for lapin in liste_proieMF : 
            mort_vieillesse_proie(lapin, liste_proieMF,liste_proiesM,liste_proiesF)

        for loup in liste_predateurMF : 
            mort_vieillesse_predateur(loup, liste_predateurMF,liste_predateursM,liste_predateursF)

        # reproductions ?
        for loup in liste_predateurMF:
            reproduction_predateur(loup, liste_predateurMF,liste_predateursM,liste_predateursF, proba_repro=P_CHANCE_REPRO, nb_repro=P_NB_REPRO)
            loup['age'] += 1

        for lapin in liste_proieMF :
            reproduction_proie(lapin ,liste_proieMF,liste_proiesM,liste_proiesF, proba_repro=L_CHANCE_REPRO, nb_repro=L_NB_REPRO)
            lapin['age'] += 1
 
        # lapins mangent l'herbe 
        for lapin in liste_proieMF :
            manger_herbe(lapin,matrice_herbe,coeff=Qm)

        # predateurs chassent les lapins 
        for pred in liste_predateurMF:
            manger_lapin(pred,liste_proieMF,liste_proiesM,liste_proiesF,nb_case=0)

        # mettre à jour les stats (a conserver)
        stats_proies_nbM.append(len(liste_proiesM))  # Liste contenant l'évolution du nombre de proies
        stats_proies_nbF.append(len(liste_proiesF))
        stats_predateurs_nbM.append(len(liste_predateursM)) # Liste contenant l'évolution du nombre de predateurs
        stats_predateurs_nbF.append(len(liste_predateursF))
        stats_herbe_somme.append(np.sum(matrice_herbe))  # Somme des valeurs des cellules pour voir la progression de l'herbe


        # afficher les courbes (à conserver)
        update_plot(global_plot, matrice_herbe, stats_herbe_somme, liste_proiesM, liste_proiesF, stats_proies_nbM, stats_proies_nbF, liste_predateursM, liste_predateursF, stats_predateurs_nbM, stats_predateurs_nbF)


    plt.waitforbuttonpress() # pour garder l'affichage ouvert

def lancer_simulation():
    init_nb_proies = int(proies_entry.get())
    init_nb_predateurs = int(predateurs_entry.get())
    L_CHANCE_REPRO = float(l_chance_repro_entry.get())
    L_NB_REPRO = int(l_nb_repro_entry.get())
    P_CHANCE_REPRO = float(p_chance_repro_entry.get())
    P_NB_REPRO = int(p_nb_repro_entry.get())
    L_NRJ_STEP = float(l_nrj_step_entry.get())
    P_NRJ_STEP = float(p_nrj_step_entry.get())
    Qh = float(qh_entry.get())
    Qm = float(qm_entry.get())

    simulation(
        x=N, y=M, init_nb_proies=init_nb_proies, init_nb_predateurs=init_nb_predateurs,
        L_CHANCE_REPRO=L_CHANCE_REPRO, L_NB_REPRO=L_NB_REPRO, 
        P_CHANCE_REPRO=P_CHANCE_REPRO, P_NB_REPRO=P_NB_REPRO, 
        L_NRJ_STEP=L_NRJ_STEP, P_NRJ_STEP=P_NRJ_STEP, Qh=Qh, Qm=Qm
    )

fenetre = tk.Tk()
fenetre.title("Interface de simulation")

titre = tk.Label(fenetre, text="SIMULATION PROIES PRÉDATEURS EN FONCTION DU GENRE", font=("Helvetica", 24))
titre.pack()

# Création des entrées pour chaque paramètre
params = [
    ("Nombre initial de proies", 200), ("Nombre initial de prédateurs", 40),
    ("Chance de reproduction des proies", 0.03), ("Nombre de petits proies", 2),
    ("Chance de reproduction des prédateurs", 0.05), ("Nombre de petits prédateurs", 2),
    ("Énergie consommée par les proies par tour", 0.18), ("Énergie consommée par les prédateurs par tour", 0.06),
    ("Taux de croissance de l'herbe", 0.02), ("Quantité d'herbe mangée par tour", 0.1)
]

entries = []
for label_text, default_value in params:
    frame = tk.Frame(fenetre)
    frame.pack()
    label = tk.Label(frame, text=label_text)
    label.pack(side=tk.LEFT)
    entry = tk.Entry(frame)
    entry.insert(tk.END, str(default_value))
    entry.pack(side=tk.RIGHT)
    entries.append(entry)

proies_entry, predateurs_entry, l_chance_repro_entry, l_nb_repro_entry, p_chance_repro_entry, p_nb_repro_entry, l_nrj_step_entry, p_nrj_step_entry, qh_entry, qm_entry = entries

bouton_lancer = tk.Button(fenetre, text="Lancer la simulation", command=lancer_simulation)
bouton_lancer.pack()

fenetre.mainloop()