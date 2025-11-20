import numpy as np

W=[4/9, 1/9, 1/9, 1/9, 1/9, 1/36, 1/36, 1/36, 1/36]

cxs = np.array([0, 1, 0,-1, 0, 1,-1,-1, 1])
cys = np.array([0, 0, 1, 0,-1, 1, 1, -1, -1])

cxys = np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,1]])

i_oppose = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])

def InitialiserValues(dim, width, c = 1, nu = 15.6E-6):
    dict = {}
    dict["nu"] = nu
    dict["c"] = c
    dict["Delta_x"] = width / dim
    dict["L"] = width
    dict["Delta_t"] = dict["Delta_x"]/c
    dict["tau"] = (3*dict["Delta_t"]*dict["nu"])/(dict["Delta_x"]**2) + 1/2
    dict["cs"] = 1/(3**0.5)
    return dict


def sum(tab):
    x = 0
    for i in tab:
        x = x + i
    return x

def unify_density(f_tab,rho):
    for i in range(9):
        f_tab[:,:,i] = f_tab[:,:,i] * rho / np.sum(f_tab,2)

#permet d'imposer une vitesse fixe sur une tranche
def SetLimitConditionUniform(f_tab, x, dim, h):
    f0 = f_tab[:, x, 0]
    f1 = f_tab[:, x, 1]
    f2 = f_tab[:, x, 2]
    f3 = f_tab[:, x, 3]
    f4 = f_tab[:, x, 4]
    f5 = f_tab[:, x, 5]
    f6 = f_tab[:, x, 6]
    f7 = f_tab[:, x, 7]
    f8 = f_tab[:, x, 8]

    
    y = np.linspace(0,h,dim)

    U0 = 0.01

    rho = (f0 + f2 + f4 + 2*(f3 + f6 + f7)) / (1 - U0)

    f_tab[:, x, 1] = f_tab[:, x, 3] + (2/3) * rho * U0
    f_tab[:, x, 5] = f_tab[:, x, 7] + (1/6) * rho * U0
    f_tab[:, x, 8] = f_tab[:, x, 6] + (1/6) * rho * U0

#permet d'imposer une vitesse fixe sur une tranche selon le profil de Poiseuille
def SetLimitConditionPoiseuille(f_tab, x, dim, h):
    f0 = f_tab[:, x, 0]
    f1 = f_tab[:, x, 1]
    f2 = f_tab[:, x, 2]
    f3 = f_tab[:, x, 3]
    f4 = f_tab[:, x, 4]
    f5 = f_tab[:, x, 5]
    f6 = f_tab[:, x, 6]
    f7 = f_tab[:, x, 7]
    f8 = f_tab[:, x, 8]

    
    y = np.linspace(0,h,dim)

    U0 = 0.01
    U = U0*(4*y/h - 4*y*y/(h*h))

    rho = (f0 + f2 + f4 + 2*(f3 + f6 + f7)) / (1 - U0)

    f_tab[:, x, 1] = f_tab[:, x, 3] + (2/3) * rho * U
    f_tab[:, x, 5] = f_tab[:, x, 7] + (1/6) * rho * U
    f_tab[:, x, 8] = f_tab[:, x, 6] + (1/6) * rho * U