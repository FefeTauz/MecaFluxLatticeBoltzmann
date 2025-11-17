
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def center_mask(mask):
    """
    Recentre l'objet dans le mask au milieu de la grille.
    mask : tableau booléen (True = objet)
    """
    h, w = mask.shape  # h = nombre de lignes, w = nombre de colonnes

    # indices des pixels de l'objet
    ys, xs = np.where(mask)

    # si aucun pixel objet, on ne fait rien
    if ys.size == 0:
        return mask

    # boîte englobante de l'objet
    min_y, max_y = ys.min(), ys.max()
    min_x, max_x = xs.min(), xs.max()

    obj_h = max_y - min_y + 1
    obj_w = max_x - min_x + 1

    # région contenant uniquement l'objet
    obj_region = mask[min_y:max_y + 1, min_x:max_x + 1]

    # nouveau mask vide
    new_mask = np.zeros_like(mask, dtype=bool)

    # position de départ pour mettre l'objet au centre
    start_y = (h - obj_h) // 2
    start_x = (w - obj_w) // 2

    new_mask[start_y:start_y + obj_h, start_x:start_x + obj_w] = obj_region

    return new_mask


nx, ny = 100, 200  # nombre de points selon x et y

# 1. Charger l'image en niveaux de gris
img = Image.open("obstacle.png").convert("L")

# 2. Redimensionner exactement sur la grille de simu
img_resized = img.resize((nx, ny), resample=Image.NEAREST)

# 3. Transformer en tableau numpy
data = np.array(img_resized)

# 4. Seuil noir blanc
threshold = 128  # 256/2 sépare le noir du blanc
# ici: objet noir sur fond blanc -> objet = data < threshold
mask = data < threshold      # True pour l'obstacle, False pour le fluide

# 4bis. On recentre l'objet dans la grille
mask = center_mask(mask)

"""
Vx[mask] = 0.0
Vy[mask] = 0.0
"""

# 5. Affichage simple de l'objet pour vérifier
plt.imshow(mask.T, origin="lower")
plt.title("Objet (mask centré)")
plt.colorbar()
plt.show()

# 6. Liste des points de l'objet pour le groupe LBM
solid_indices = np.argwhere(mask)  # tableau de [i, j]
print("Nombre de points solides :", len(solid_indices))
print("Quelques points :", solid_indices[:20])

# éventuellement sauvegarde pour eux
np.save("object_indices.npy", solid_indices)

