import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import tkinter as tk
from tkinter import ttk
import math
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial
from shape_creator import *

def UpdateFonctionPoiseuille(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,values["tau"])
    ConditionLimitePoiseuille(f_tab,0,dim,values["L"])
    ConditionLimitePoiseuille(f_tab,dim-1,dim,values["L"])

def UpdateFonctionUniforme(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,values["tau"])
    ConditionLimiteUniforme(f_tab,0,dim,values["L"])
    ConditionLimiteUniforme(f_tab,dim-1,dim,values["L"])

class MecaFluApp:
    def __init__(self, root,dim):
        self.root = root
        self.root.title("Simulation Mécanique des fluides")
        self.running = False
        self.menu_barre=tk.Menu(root)
        self.root.config(menu=self.menu_barre)

        self.dim = dim

        #Liste de controle du dessin
        #====================================================
        self.menu_dessin=tk.Menu(self.menu_barre,tearoff=0)
        self.menu_barre.add_cascade(label="Dessin",menu=self.menu_dessin)

        self.type_dessin = forme_var = tk.IntVar(value=0)

        self.menu_pinceau=tk.Menu(self.menu_dessin,tearoff=0)
        self.menu_dessin.add_cascade(label="Pinceau",menu=self.menu_pinceau)
        self.menu_pinceau.add_radiobutton(label="Crayon",command= self.ChangerTypeDessin,value = 0,variable = self.type_dessin)

        self.menu_forme=tk.Menu(self.menu_dessin,tearoff=0)
        self.menu_dessin.add_cascade(label="Forme",menu=self.menu_forme)
        self.menu_forme.add_radiobutton(label="Cercle",command= self.ChangerTypeDessin,value = 1,variable = self.type_dessin)
        self.menu_forme.add_radiobutton(label="Carre",command= self.ChangerTypeDessin,value = 2,variable = self.type_dessin)
        #====================================================

        #Liste de controle du type d'affichage de la simulation
        #====================================================
        self.menu_affichage=tk.Menu(self.menu_barre,tearoff=0)
        self.menu_barre.add_cascade(label="Affichage",menu=self.menu_affichage)

        self.type_affichage = tk.IntVar(value=0)

        self.menu_affichage.add_radiobutton(label="Vitesse",value = 0,variable = self.type_affichage)
        self.menu_affichage.add_radiobutton(label="Vortex",value = 1,variable = self.type_affichage)
        #====================================================

         #Liste de controle du type de flux en entree
        #====================================================
        self.menu_flux=tk.Menu(self.menu_barre,tearoff=0)
        self.menu_barre.add_cascade(label="Ecoulement",menu=self.menu_flux)

        self.type_flux = tk.IntVar(value=0)

        self.menu_flux.add_radiobutton(label="Poiseuille",value = 0,variable = self.type_flux)
        self.menu_flux.add_radiobutton(label="Uniforme",value = 1,variable = self.type_flux)
        #====================================================

        self.DT = 1
        self.cercle=[]
        self.pas=1
        self.tau=1
        self.id_line=[]
        self.values = {}
        self.DefinirValeursAvecRe(50)
        self.obstacle = np.zeros((self.dim,self.dim), dtype = bool)
        self.ostacle_var = tk.DoubleVar(value=self.obstacle)
        self.ftab=np.zeros((self.dim,self.dim,9))
        self.ftab_var = tk.DoubleVar(value=self.ftab)

        #Creation du Canvas
        #====================================================
        CANVAS_WIDTH = self.dim
        CANVAS_HEIGHT = self.dim
        canvas_frame = tk.Frame(root, width=300, height=300)
        canvas_frame.pack(padx=10, pady=10,side=tk.LEFT)
        canvas_frame.pack_propagate(False)  # empêche le frame de redimensionner le Canvas
        self.canvas = tk.Canvas(canvas_frame, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="#F4EDED")
        self.canvas.pack(side=tk.LEFT,fill=tk.BOTH, expand=True)
        #====================================================

        self.root.configure(bg='#D9D9D9')

        self.management_frame = tk.Frame(root, width=150,height = 800, bg='#D9D9D9', padx=10, pady=10)
        self.management_frame.pack(side=tk.RIGHT, fill=tk.BOTH)

        #Cadre de controle (lancer, effacer le tableau)
        #====================================================
        self.control_frame = tk.Frame(self.management_frame, height = 3*int(CANVAS_HEIGHT/4), bg='#D9D9D9', padx=10, pady=10)
        self.control_frame.pack(side=tk.BOTTOM, fill=tk.BOTH)

        self.start_button = tk.Button(self.control_frame, text="Demarrer", command=self.start_simulation)
        self.start_button.pack(pady=5, fill=tk.X)

        self.stop_button = tk.Button(self.control_frame, text="Arrêter", command=self.stop_simulation)
        self.stop_button.pack(pady=5, fill=tk.X)

        self.btn_vider = tk.Button(self.control_frame, text="Vider la Toile", command=self.vider_toile)
        self.btn_vider.pack(pady=5, fill=tk.X)
       #====================================================

        #Cadre de definition des valeurs
        #====================================================
        self.values_frame = tk.Frame(self.management_frame, height = int(CANVAS_HEIGHT/4), bg='#D9D9D9', padx=10, pady=10)
        self.values_frame.pack(side=tk.TOP, fill=tk.BOTH)

        frame = tk.Frame(self.values_frame)
        frame.pack(pady=5)

        Re = tk.IntVar(value=50)
        Re.trace_add("write",lambda *args: self.DefinirValeursAvecRe(Re.get()))  # appelée à chaque modification

        tk.Label(frame, text="Re :").pack(side = tk.TOP)
        entry = tk.Entry(frame,textvariable=Re, width=10)
        entry.pack(side = tk.BOTTOM)
       #====================================================

        #dessin
        self.x_precedent = None
        self.y_precedent = None
        self.liste_coordonnees = []
        
        self.couleur_trait = "black"
        self.epaisseur_trait = 3
        
        self.canvas.bind('<Button-1>', self.commencer_dessin)
        self.canvas.bind('<B1-Motion>', self.dessiner)
        self.canvas.bind('<ButtonRelease-1>', self.arreter_dessin)
    

    def DefinirValeursAvecRe(self, Re):
        if Re < 10:
            L = 10**15.6E-6/U0
        else:
            L = Re*15.6E-6/U0

        self.values = InitialiserValeurs(self.dim,L,1)

    def ChangerTypeDessin(self):
        match self.type_dessin.get():
            case 0:
                self.canvas.bind('<Button-1>',self.commencer_dessin)
            case 1:
                self.canvas.bind('<Button-1>',lambda event : CreerSphere(event,10,self.canvas,self.obstacle))
            case 2:
                self.canvas.bind('<Button-1>',lambda event : CreerCarre(event,10,self.canvas,self.obstacle))
            
    
    def commencer_dessin(self, event):
        """ Stocke les coordonnées initiales du clic. """
        self.x_precedent = event.x
        self.y_precedent = event.y


    def dessiner(self, event):
        """ Dessine une ligne entre la position précédente et la position actuelle, et enregistre la coordonnée. """
        
        if self.x_precedent and self.y_precedent:
            CreerSegment(self.x_precedent,self.y_precedent,event,self.canvas,self.obstacle)

            # Met à jour les coordonnées précédentes pour le prochain segment
            self.x_precedent = event.x
            self.y_precedent = event.y

    def arreter_dessin(self, event):
        self.x_precedent = None
        self.y_precedent = None


    def vider_toile(self):
        self.canvas.delete("all")
        self.liste_coordonnees = []
        self.obstacle[:,:] = False
    
        
        
    def start_simulation(self):
        if self.running:
            return
            
        self.running = True
        # for x,y in self.liste_coordonnees:
        #     self.obstacle[y-3:y+3,x-3:x+3] = True
        self.obstacle[0,:] = True
        self.obstacle[self.dim-1,:] = True
        self.ftab = self.ftab +  0.001* np.random.randn(self.dim,self.dim,9)
        self.ftab[:,:,0] = 2
        unifier_densite(self.ftab,1.3)

        for i in range(20):
            if self.type_flux.get() == 0:
                UpdateFonctionPoiseuille(self.ftab,self.obstacle,self.dim,self.values)
            if self.type_flux.get() == 1:
                UpdateFonctionUniforme(self.ftab,self.obstacle,self.dim,self.values)

        if self.type_affichage.get() == 0 and self.type_flux.get() == 0:
            AnimeAvecFonctions(self.ftab,partial(GenererVitesseTab,obstacle = self.obstacle),partial(UpdateFonctionPoiseuille,obstacle = self.obstacle,dim = self.dim,values = self.values),300,0.01)
        elif self.type_affichage.get() == 1 and self.type_flux.get() == 0:
            AnimeAvecFonctions(self.ftab,partial(GenererCurlTab,obstacle = self.obstacle),partial(UpdateFonctionPoiseuille,obstacle = self.obstacle,dim = self.dim,values = self.values),300,0.01)
        elif self.type_affichage.get() == 0 and self.type_flux.get() == 1:
            AnimeAvecFonctions(self.ftab,partial(GenererVitesseTab,obstacle = self.obstacle),partial(UpdateFonctionUniforme,obstacle = self.obstacle,dim = self.dim,values = self.values),300,0.01)
        else:
            AnimeAvecFonctions(self.ftab,partial(GenererCurlTab,obstacle = self.obstacle),partial(UpdateFonctionUniforme,obstacle = self.obstacle,dim = self.dim,values = self.values),300,0.01)

        
    def stop_simulation(self):
        """Arrête la simulation."""
        self.running = False


def LancerSimulation(dim):
    root = tk.Tk()
    app = MecaFluApp(root,dim)
    root.mainloop()

if __name__ == "__main__":
    def submit():
        try:
            valeur = int(entry.get())
        except ValueError:
            tk.messagebox.showerror("Erreur", "Veuillez entrer un entier valide")
            return
        root.destroy()        # ferme la fenêtre
        LancerSimulation(valeur)  # lance la Simulation
        

    root = tk.Tk()

    tk.Label(root, text="Entrez la dimension :").pack(pady=5)

    entry = tk.Entry(root,width=10)
    entry.pack(pady=5)
    entry.focus()  # place le curseur dans l'Entry

    tk.Button(root, text="Valider", command=submit).pack(pady=5)

    root.mainloop()
