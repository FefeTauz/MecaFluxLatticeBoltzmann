import tkinter as tk

class ApplicationDessin(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Application de Dessin Simple")
        self.geometry("800x600")

        # Variables pour stocker les coordonnées du dessin
        self.x_precedent = None
        self.y_precedent = None
        
        # ⭐ NOUVEAU : Liste pour stocker TOUTES les coordonnées dessinées (sous forme de tuples (x, y))
        self.liste_coordonnees = []
        
        # Paramètres du trait de dessin
        self.couleur_trait = "black"
        self.epaisseur_trait = 3

        # Création du widget Canvas (la toile)
        self.canvas = tk.Canvas(self, bg="white", width=800, height=600)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # 1. Événements de souris
        self.canvas.bind('<Button-1>', self.commencer_dessin)
        self.canvas.bind('<B1-Motion>', self.dessiner)
        self.canvas.bind('<ButtonRelease-1>', self.arreter_dessin)
        
        # 2. Création de l'interface de contrôle
        self.creer_interface_controle()


    def creer_interface_controle(self):
        """ Crée le cadre et les boutons de contrôle. """
        
        control_frame = tk.Frame(self)
        control_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bouton pour vider la toile
        btn_vider = tk.Button(control_frame, text="Vider la Toile", command=self.vider_toile)
        btn_vider.pack(side=tk.LEFT, padx=10, pady=5)
        
        # ⭐ NOUVEAU : Bouton pour afficher les coordonnées dans la console
        btn_afficher = tk.Button(control_frame, text="Afficher les Coordonnées", command=self.afficher_coordonnees)
        btn_afficher.pack(side=tk.LEFT, padx=10, pady=5)


    # --- Fonctions de Gestion des Événements ---

    def commencer_dessin(self, event):
        """ Stocke les coordonnées initiales du clic. """
        self.x_precedent = event.x
        self.y_precedent = event.y
        # ⭐ NOUVEAU : Enregistre le premier point du nouveau trait
        self.liste_coordonnees.append((event.x, event.y))


    def dessiner(self, event):
        """ Dessine une ligne entre la position précédente et la position actuelle, et enregistre la coordonnée. """
        
        if self.x_precedent and self.y_precedent:
            # Crée la ligne
            self.canvas.create_line(
                self.x_precedent, self.y_precedent, 
                event.x, event.y,
                fill=self.couleur_trait,
                width=self.epaisseur_trait,
                capstyle=tk.ROUND,
                smooth=tk.TRUE
            )
            
            # ⭐ NOUVEAU : Enregistre la coordonnée actuelle
            self.liste_coordonnees.append((event.x, event.y))
            
            # Met à jour les coordonnées précédentes pour le prochain segment
            self.x_precedent = event.x
            self.y_precedent = event.y

    def arreter_dessin(self, event):
        """ Réinitialise les coordonnées pour commencer un nouveau trait. """
        self.x_precedent = None
        self.y_precedent = None


    def vider_toile(self):
        """ Supprime tous les éléments du Canvas ET vide la liste des coordonnées. """
        self.canvas.delete("all")
        # ⭐ NOUVEAU : Vide la liste pour synchroniser avec la toile
        self.liste_coordonnees = []
        print("La toile et la liste des coordonnées ont été vidées.")


    def afficher_coordonnees(self):
        """ Affiche la liste des coordonnées enregistrées dans la console. """
        
        if not self.liste_coordonnees:
            print("Aucune coordonnée enregistrée. Dessinez quelque chose !")
        else:
            print(f"\n--- {len(self.liste_coordonnees)} Coordonnées Enregistrées ---")
            # N'affiche que les 10 premières et les 10 dernières pour éviter un débordement de console
            if len(self.liste_coordonnees) > 20:
                print(self.liste_coordonnees[:10])
                print("...")
                print(self.liste_coordonnees[-10:])
            else:
                print(self.liste_coordonnees)
            print("----------------------------------------\n")
            

# --- Lancement de l'Application ---
if __name__ == "__main__":
    app = ApplicationDessin()
    app.mainloop()