import random
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk


# taille de la grille
N = 30  # lignes
M = 30  # colonnes


# nombre maximal d'iterations avant arrêt du programme
MAX_ITER = 1000  # TODO


### GESTION DE L'HERBE ###


def creer_matrice_herbe(x=N, y=M):
    matrice_herbe = np.random.random((x, y))
    return matrice_herbe


def croissance_herbe(matrice_herbe, taux_croissance=0.02, x=N, y=M):
    matrice_herbe += taux_croissance
    matrice_herbe = np.minimum(matrice_herbe, np.ones((x, y)))
    matrice_herbe = np.maximum(matrice_herbe, np.zeros_like(matrice_herbe))
    return matrice_herbe


## GESTION DE L'AFFICHAGE ###


def update_plot(global_plot, grass, grass_qty, prey_population, prey_pop_size, predator_population, predator_pop_size):
    fig = global_plot[0]
    ax1, ax2 = global_plot[1]


    ax1.cla()
    ax2.cla()


    ax1.imshow(grass, cmap='Greens', vmin=0, vmax=1)


    preys_x = []
    preys_y = []
    for idx in range(len(prey_population)):
        preys_x.append(prey_population[idx]['x'])
        preys_y.append(prey_population[idx]['y'])
    ax1.scatter(preys_x, preys_y, color='b', marker=4, label='Proies')


    # courbe du nombre de predateurs
    predators_x = []
    predators_y = []
    for idx in range(len(predator_population)) :
        predators_x.append(predator_population[idx]['x'])
        predators_y.append(predator_population[idx]['y'])
    ax1.scatter(predators_x, predators_y, color='r', marker=5, label='Predateurs')

    ax1.legend(loc='upper right')

    ax2.plot(grass_qty, color='g', label='Evolution de l herbe en fonction du nombre de tours')
    ax2.plot(prey_pop_size, color='b', label='Evolution du nombre de proies en fonction du nombre de tours')
    ax2.plot(predator_pop_size, color='r', label='Evolution du nombre de predateurs en fonction du nombre de tours')
    ax2.legend(loc='upper right')

    plt.suptitle('Simulation ecosystème proies/predateurs', color='r') # affichage d'un titre

    fig.canvas.flush_events()
    fig.canvas.draw()

    

    plt.pause(0.001)


def set_plot(width=20, height=10):
    return plt.subplots(1, 2, figsize=(width, height))


### SIMULATION ###


def creer_proie(repro,xlap,ylap,x=N, y=M):
    if repro==0:
        animal = {
            'x':-1,
            'y':-1,
            'energie':-1,
            'age' : -1,
            'sexeM' : 1,
            'sexeF' : 2
            }
        animal['x']=random.randint(0,x-1)
        animal['y']=random.randint(0,y-1)
        animal['energie']=1
    else:
        animal = {
            'x':-1,
            'y':-1,
            'energie':-1,
            'age' : -1,
            'sexeM' : 1,
            'sexeF' : 2
            }
        animal['x']=xlap
        animal['y']=ylap
        animal['energie']=1
    return animal

def creer_predateur(repro,xlou,ylou,x=N, y=M):
    if repro==0:
        animal = {
            'x':-1,
            'y':-1,
            'energie':-1,
            'age' : 1,
            'sexeM' : 1,
            'sexeF' : 2
            }
        animal['x']=random.randint(0,x-1)
        animal['y']=random.randint(0,y-1)
        animal['energie']=1
    else:
        animal = {
            'x':-1,
            'y':-1,
            'energie':1,
            'age' : 1,
            'sexeM' : 1,
            'sexeF' : 2
            }
        animal['x']=xlou
        animal['y']=ylou
        animal['energie']=1
    return animal

def distance_entre_animaux(a1,a2):
    d = abs((a1['x'])-(a2['x']))+abs((a1['y'])-(a2['y']))
    return d

def deplacer_proie(lapin,liste_predateurs,L_NRJ_STEP,nb_case=1, x=N, y=M) : # fonction qui permet aux proies de fuir les predateurs 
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
              'y-':[posN,0]}
        
        if lapin['energie'] > nb_case*L_NRJ_STEP :
            lapin['energie'] -= L_NRJ_STEP*nb_case #se déplace si il a assez d'énérgie
            distP_L = 4 #valeur pour passer en manuel ou automatique
            for loup in liste_predateurs:
                if distance_entre_animaux(loup,lapin) < distP_L :
                    distP_L = distance_entre_animaux(loup,lapin) #detecte le loup le plus proche<distP_L
            if distP_L < 4: #mode manuel
                for keys,values in dist.items() :
                    sommedist = 0
                    for loup in liste_predateurs:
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
            if distP_L>=4:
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


def deplacer_predateur(p, liste_proies,P_NRJ_STEP,nb_case=2, x=N, y=M): # fonction qui permet au prédateur de sauter sur le lapin
    if p['energie'] > nb_case*0.05 : 
        p['energie'] -= 0.05
        distP_L=3
        lapin_à_manger={}
        for lapin in liste_proies:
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


def manger_herbe(lapin, matrice_herbe, coeff=0.1):
    if lapin['energie'] < 1:
        matrice_herbe[lapin['y']][lapin['x']] -= coeff
        lapin['energie'] += coeff
        return True


def manger_lapin(pred, liste_lapins, nb_case=0):
    if pred['energie'] < 1:
        for lapin in liste_lapins:
            if pred['x'] == lapin['x'] and lapin['y'] == pred['y']:
                liste_lapins.remove(lapin)
                pred['energie'] = 1
    return True



def reproduction_proie(proie, liste_proies, proba_repro, nb_repro):
    # le lapin se reproduit ?
    # si oui ajouter ses enfants à la liste des proies
    # TODO
    proba = random.random()
    if 0 < proba and proba < proba_repro :
        repro=1
        for lapin in liste_proies :
            if proie['x']==lapin['x'] and lapin['y']==proie['y'] :  
                    if proie['age'] >= 0 :
                        liste_proies.append(creer_proie(repro,proie['x'],proie['y'],x=N, y=M))
                        proie['energie'] = 1 
    return True

def reproduction_predateur(pred, liste_predateurs,proba_repro,nb_repro):
    proba = random.random()
    if 0 < proba and proba < proba_repro : 
        repro=1
        for loup in liste_predateurs : 
            if pred['x']==loup['x'] and loup['y']==pred['y'] :
                    if pred['age'] >= 0 :
                        liste_predateurs.append(creer_predateur(repro,pred['x'],pred['y'],x=N, y=M))
                        pred['energie'] = 1

def mort_epuisement_proie(p, L_NRJ_STEP, liste_proies, nb_case=1):
    for i in liste_proies:
        if p['energie'] < nb_case * L_NRJ_STEP:
            liste_proies.remove(i)


def mort_epuisement_predateur(p, P_NRJ_STEP, liste_predateurs, nb_case=1):
    for i in liste_predateurs:
        if p['energie'] < nb_case * P_NRJ_STEP:
            liste_predateurs.remove(i)


def simulation(x=N, y=M, init_nb_proies=200, init_nb_predateurs=40, L_CHANCE_REPRO=0.03, L_NB_REPRO=2, P_CHANCE_REPRO=0.05, P_NB_REPRO=2, L_NRJ_STEP=0.18, P_NRJ_STEP=0.06, Qh=0.02, Qm=0.1):
    matrice_herbe = creer_matrice_herbe()
    
    liste_proies = []  # Liste de proies # TODO
    for i in range(init_nb_proies) : 
        b=creer_proie(0,xlap=0,ylap=0,x=N, y=M)
        liste_proies.append(b)


    liste_predateurs = []  # Liste de predateurs # TODO
    for i in range(init_nb_predateurs) :
        a=creer_predateur(0,xlou=0,ylou=0,x=N, y=M)
        liste_predateurs.append(a)


    stats_proies_nb = [len(liste_proies)]
    stats_predateurs_nb = [len(liste_predateurs)]
    stats_herbe_somme = [np.sum(matrice_herbe)]


    global_plot = set_plot()


    for s in range(MAX_ITER):
        print(f'Etape {s}')
        
        matrice_herbe = croissance_herbe(matrice_herbe, taux_croissance=Qh)
        
        for lapin in liste_proies:
            deplacer_proie(lapin, liste_predateurs, L_NRJ_STEP, nb_case=1, x=N, y=M)
        for loup in liste_predateurs:
            deplacer_predateur(loup, liste_proies, P_NRJ_STEP, nb_case=1, x=N, y=M)

        for lapin in liste_proies:
            mort_epuisement_proie(lapin, L_NRJ_STEP, liste_proies, nb_case=1)
        for loup in liste_predateurs:
            mort_epuisement_predateur(loup, P_NRJ_STEP, liste_predateurs, nb_case=1)

        for loup in liste_predateurs:
            reproduction_predateur(loup, liste_predateurs,proba_repro=P_CHANCE_REPRO,nb_repro=P_NB_REPRO)
        for lapin in liste_proies:
            reproduction_proie(lapin, liste_proies, proba_repro=L_CHANCE_REPRO, nb_repro=L_NB_REPRO)

        for lapin in liste_proies:
            manger_herbe(lapin, matrice_herbe, coeff=Qm)
        for pred in liste_predateurs:
            manger_lapin(pred, liste_proies, nb_case=0)
    
        stats_proies_nb.append(len(liste_proies))
        stats_predateurs_nb.append(len(liste_predateurs))
        stats_herbe_somme.append(np.sum(matrice_herbe))


        update_plot(global_plot, matrice_herbe, stats_herbe_somme, liste_proies, stats_proies_nb, liste_predateurs, stats_predateurs_nb)


    plt.waitforbuttonpress()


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
fenetre.geometry("1080x780")
fenetre.config(background='green')
width=300
height=300
image=tk.PhotoImage(file="loup2.png").zoom(10).subsample(32)
canvas=tk.Canvas(fenetre,width=300,height=300,bg='green')
canvas.create_image(width/2,height/2,image=image)
canvas.pack()
titre = tk.Label(fenetre, text="SIMULATION PROIES PRÉDATEURS", font=("Helvetica", 24),bg='green',fg='white')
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
    frame = tk.Frame(fenetre,bg='green',bd=1, relief="sunken")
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