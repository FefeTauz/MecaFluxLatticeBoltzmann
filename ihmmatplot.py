import tkinter as tk
import math
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial

def UpdateFonction(f_tab,obstacle,dim,values):
    next_stape(f_tab,obstacle,values["tau"])
    SetLimitConditionPoiseuille(f_tab,0,dim,values["L"])
    SetLimitConditionPoiseuille(f_tab,dim-1,dim,values["L"])

dim=200
class MecaFluApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulation Mécanique des fluides")
        self.running = False
        self.menu_barre=tk.Menu(root)
        self.root.config(menu=self.menu_barre)
        self.menu_forme=tk.Menu(self.menu_barre,tearoff=0)
        self.menu_barre.add_cascade(label="Forme",menu=self.menu_forme)
        self.menu_cercle=tk.Menu(self.menu_forme,tearoff=0)
        self.menu_forme.add_cascade(label="Cercle",menu=self.menu_cercle)
        self.menu_cercle.add_command(label="cerlce",command=self.appuie_cercle)
        self.DT = 1
        self.cercle=[]
        self.pas=1
        self.vitesse = np.zeros((300,dim,dim))
        self.tau=1
        self.id_line=[]
        self.values={}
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
    def creer_dessin(self,event):
        rayon=10
        centre_x= event.x
        centre_y=event.y
        xsup=centre_x - rayon
        ysup = centre_y - rayon
        xinf=centre_x + rayon
        yinf = centre_y + rayon
        self.canvas.create_oval(xsup,ysup,xinf,yinf,fill="black")
        for x in range(centre_x-rayon,centre_x+rayon):
            for y in range(centre_y-rayon,centre_y+rayon):
                distancecarre=(x-centre_x)**2 + (y-centre_y)**2
                if distancecarre<=rayon**2:
                    self.obstacle[x][y]= True
    def appuie_cercle(self):
        self.canvas.bind('<Button-1>',self.creer_dessin)
    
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
    
        
        
    def start_simulation(self):
        if self.running:
            return
            
        self.running = True
        for x,y in self.liste_coordonnees:
            for i in range(3):
                self.obstacle[x+i][y]=True
                self.obstacle[x-i][y]=True
                self.obstacle[x+i][y+i]=True
                self.obstacle[x-i][y-i]=True
                self.obstacle[x][y]=True
                self.obstacle[x][y+i]=True
                self.obstacle[x][y-i]=True
                self.obstacle[x-i][y+i]=True
                self.obstacle[x+i][y-i]=True
        self.obstacle[0,:] = True
        self.obstacle[dim-1,:] = True
        self.ftab = self.ftab +  0.001* np.random.randn(dim,dim,9)
        self.ftab[:,:,0] = 2
        unify_density(self.ftab,1.3)
        dict=InitialiserValues(dim,0.1)
        self.tau=dict["tau"]
        self.values = InitialiserValues(dim,0.1,1)
        
        for i in range(10):
            UpdateFonction(self.ftab,self.obstacle,dim,self.values)
        AnimateWithFonctions(self.ftab,partial(GenerateVitesseTab,obstacle = self.obstacle),partial(UpdateFonction,obstacle = self.obstacle,dim = dim,values = self.values),300,0.01)

        
    def stop_simulation(self):
        """Arrête la simulation."""
        self.running = False
        

if __name__ == "__main__":
    root = tk.Tk()
    app = MecaFluApp(root)
    root.mainloop()