import numpy as np
from initialisation import *
def feq(i,u,p, c=1):
    return W[i]*p*(1+3*u[i]/c +(9/2)*(u[i]**2)-(3/2)*np.dot(u,u))

def u(f,p, c=1):
    return (1/p)*np.array([f[i]*c for i in range(9)])
def p(f): 
    return np.sum(f)

    