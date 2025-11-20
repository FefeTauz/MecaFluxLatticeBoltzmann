import tkinter as tk
import math
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

dim=200
class MecaFluApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulation Mécanique des fluides")
        self.running = False
        self.DT = 1
        self.pas=1
        self.vitesse = np.zeros((300,dim,dim))
        self.tau=1
        self.id_line=[]
        self.vitesse_var = tk.DoubleVar(value=self.vitesse)
        self.obstacle = np.zeros((dim,dim), dtype = bool)
        self.ostacle_var = tk.DoubleVar(value=self.obstacle)
        self.ftab=np.zeros((dim,dim,9))
        self.ftab_var = tk.DoubleVar(value=self.ftab)
        self.CANVAS_WIDTH = dim
        self.CANVAS_HEIGHT = dim
        self.canvas = tk.Canvas(root, width=self.CANVAS_WIDTH, height=self.CANVAS_HEIGHT, bg="#F4EDED")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.root.configure(bg='#D9D9D9')
        self.control_frame = tk.Frame(root, width=150, bg='#D9D9D9', padx=10, pady=10)
        self.control_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.control_frame.pack_propagate(False)
        self.start_button = tk.Button(self.control_frame, text="Demarrer", command=self.start_simulation)
        self.start_button.pack(pady=5, fill=tk.X)
        self.stop_button = tk.Button(self.control_frame, text="Arrêter", command=self.stop_simulation)
        self.stop_button.pack(pady=5, fill=tk.X)
       
        #dessin
        self.x_precedent = None
        self.y_precedent = None
        self.liste_coordonnees = []
        
        self.couleur_trait = "black"
        self.epaisseur_trait = 3
        
        self.canvas.bind('<Button-1>', self.commencer_dessin)
        self.canvas.bind('<B1-Motion>', self.dessiner)
        self.canvas.bind('<ButtonRelease-1>', self.arreter_dessin)
        
        btn_vider = tk.Button(self.control_frame, text="Vider la Toile", command=self.vider_toile)
        btn_vider.pack(side=tk.LEFT, padx=10, pady=5)
    def commencer_dessin(self, event):
        """ Stocke les coordonnées initiales du clic. """
        self.x_precedent = event.x
        self.y_precedent = event.y
        self.liste_coordonnees.append((event.x, event.y))


    def dessiner(self, event):
        """ Dessine une ligne entre la position précédente et la position actuelle, et enregistre la coordonnée. """
        
        if self.x_precedent and self.y_precedent:
            # Crée la ligne
            self.id_line.append(self.canvas.create_line(
                self.x_precedent, self.y_precedent, 
                event.x, event.y,
                fill=self.couleur_trait,
                width=self.epaisseur_trait,
                capstyle=tk.ROUND,
                smooth=tk.TRUE
            ))
            self.liste_coordonnees.append((event.x, event.y))
            # Met à jour les coordonnées précédentes pour le prochain segment
            self.x_precedent = event.x
            self.y_precedent = event.y

    def arreter_dessin(self, event):
        self.x_precedent = None
        self.y_precedent = None


    def vider_toile(self):
        self.canvas.delete("all")
        self.liste_coordonnees = []
    
    def colorier_pixel(self,x,y,couleur):
        self.canvas.create_rectangle(x,y,x+self.pas,y+self.pas,fill=couleur,outline=couleur)
    def vitesse_en_couleur(self):
        for i in range(0,dim,self.pas):
            for j in range(0,dim,self.pas):
                if not self.obstacle[i][j]:
                    R=int(255*self.vitesse[i][j])
                    B=int(255*(1-self.vitesse[i][j]))
                    G=0
                    self.colorier_pixel(i,j,f"#{R:02x}{G:02x}{B:02x}")

        
        

    def update_simulation(self):
        next_stape(self.ftab,self.obstacle,self.tau)
        self.vitesse=vitesse_vectorielle_tkinter(norme(CalculerTableauVitesse(self.ftab,CalculerTableauDensite(self.ftab),self.obstacle)))
        self.vitesse_en_couleur()
        for i in range(len(self.id_line)):
            self.canvas.tag_raise(self.id_line[i])
        
        
    def start_simulation(self):
        if self.running:
            return
            
        self.running = True
        for x,y in self.liste_coordonnees:
            self.obstacle[x+1][y]=True
            self.obstacle[x-1][y]=True
            self.obstacle[x+1][y+1]=True
            self.obstacle[x-1][y-1]=True
            self.obstacle[x][y]=True
            self.obstacle[x][y+1]=True
            self.obstacle[x][y-1]=True
            self.obstacle[x-1][y+1]=True
            self.obstacle[x+1][y-1]=True
        self.obstacle[0,:] = True
        self.obstacle[dim-1,:] = True
        self.ftab = self.ftab +  0.001* np.random.randn(dim,dim,9)
        self.ftab[:,:,0] = 2
        unify_density(self.ftab,1.3)
        dict=InitialiserValues(dim,0.1)
        self.tau=dict["tau"]
        self.animate()
        
    def stop_simulation(self):
        """Arrête la simulation."""
        self.running = False
        
    def animate(self):
        """Boucle principale de l'animation."""
        if not self.running:
            return
        
        self.update_simulation()
        self.root.after(int(self.DT), self.animate)
if __name__ == "__main__":
    root = tk.Tk()
    app = MecaFluApp(root)
    root.mainloop()