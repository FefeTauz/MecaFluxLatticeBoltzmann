import tkinter as tk
import math
from simulation import *
from affichage import *
from initialisation import *
from animation import *
from functools import partial
dim=500
class MecaFluApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulation Mécanique des fluides")
        self.running = False
        self.vitesse = np.zeros((300,dim,dim))
        self.vitesse_var = tk.DoubleVar(value=self.vitesse)
        self.obstacle = np.zeros((dim,dim), dtype = bool)
        self.ostacle_var = tk.DoubleVar(value=self.obstacle)
        self.ftab=np.ones((dim,dim,9)) + 0.01* np.random.randn(dim,dim,9)
        self.ftab_var = tk.DoubleVar(value=self.ftab)
        
        self.root.configure(bg='#D9D9D9')
        self.control_frame = tk.Frame(root, width=150, bg='#D9D9D9', padx=10, pady=10)
        self.control_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.control_frame.pack_propagate(False)
        self.start_button = tk.Button(self.control_frame, text="Demarrer", command=self.start_simulation)
        self.start_button.pack(pady=5, fill=tk.X)
        self.stop_button = tk.Button(self.control_frame, text="Arrêter", command=self.stop_simulation)
        self.stop_button.pack(pady=5, fill=tk.X)
        self.CANVAS_WIDTH = dim
        self.CANVAS_HEIGHT = dim
        self.canvas = tk.Canvas(root, width=self.CANVAS_WIDTH, height=self.CANVAS_HEIGHT, bg="#F4EDED")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
    def start_simulation(self):
        """Démarre la simulation avec les valeurs actuelles des curseurs."""
        if self.running:
            return
            
        self.running = True
        self.animate()
        
    def stop_simulation(self):
        """Arrête la simulation."""
        self.running = False
        
    def animate(self):
        """Boucle principale de l'animation."""
        if not self.running:
            return
if __name__ == "__main__":
    root = tk.Tk()
    app = MecaFluApp(root)
    root.mainloop()