import tkinter as tk #interface graphique
from tkinter import ttk
import subprocess #import de fichier

def lancer_programme_minimal():#lance le projet minimal
    subprocess.Popen(['python', 'projet_minimal.py']) #la fonction popen est utilisée pour éxécuter le programme minimal sous python
def lancer_programme_male_femelle():#lance le projet male femelle
    subprocess.Popen(['python', 'male_femelle_tkinter.py']) #la fonction popen est utilisée pour éxécuter le programme avancé sous python
def lancer_programme_proies_predateur_carottes() : # lance le projet proie_predateur_carottes
    subprocess.Popen(['python', 'proie_predateur_carottes_tkinter.py']) 
def lancer_programme_poules_renard_viperes() : # lance le projet poules renards viperes
    subprocess.Popen(['python', 'poules_renards_viperes_tkinter.py'])

fenetre = tk.Tk() # apparition de la fenêtre
fenetre.title("Interface de simulation") # titre de la fenêtre 
fenetre.geometry("600x400") # taille de la fenêtre

# Ajouter un titre à l'interface
titre = tk.Label(fenetre, text="SIMULATION PROIES PRÉDATEURS", bg='red', font=("Helvetica", 24), fg='black')
titre.pack(pady=20)

# Créer un cadre pour les boutons
frame = tk.Frame(fenetre, bg='white', bd=5)
frame.pack(pady=10, padx=10, fill='both', expand=True)

# Configurer le style des boutons
style = ttk.Style()
style.configure('TButton', font=('Helvetica', 12), padding=10, background='#4CAF50', foreground='black')
style.map('TButton', background=[('active', '#45a049')], foreground=[('active', 'black')])

# Créer les boutons avec le style défini
bouton_lancer = ttk.Button(frame, text="Lancer la simulation du programme minimal", command=lancer_programme_minimal, style='TButton')
bouton_lancer.pack(pady=10)

bouton_lancer2 = ttk.Button(frame, text="Lancer la simulation du programme male femelle", command=lancer_programme_male_femelle, style='TButton')
bouton_lancer2.pack(pady=10)

bouton_lancer3 = ttk.Button(frame, text="Lancer la simulation du programme proies/predateur/carottes", command=lancer_programme_proies_predateur_carottes, style='TButton')
bouton_lancer3.pack(pady=10)

bouton_lancer4 = ttk.Button(frame, text="Lancer la simulation du programme poules/renards/viperes", command=lancer_programme_poules_renard_viperes, style='TButton')
bouton_lancer4.pack(pady=10)

fenetre.mainloop()
