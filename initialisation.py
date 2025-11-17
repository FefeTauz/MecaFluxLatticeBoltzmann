#création des vecteurs unitaires simulation
# D2Q9(2 dimensions, 9 directions de propagation)

W=[1/36, 1/9, 1/36, 1 / 9, 4 / 9, 1 / 9, 1 / 36, 1 / 9, 1 / 36]

cxs = [0, 1, 0,-1, 0, 1,-1,-1, 1]
cys = [0, 0, 1, 0,-1, 1, 1, -1, -1]

tau = 1

Vect_unit = [
    [-1, 1],
    [0, 1],
    [1, 1],
    [-1, 0],
    [0, 0],
    [1, 0],
    [-1, -1],
    [0, -1],
    [1, -1],
]