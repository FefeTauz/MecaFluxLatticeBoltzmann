import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import numpy as np
from initialisation import *
from simulation import *

def test_p():
    resultat = p([1 for i in range(9)])
    assert resultat == 9
def test_u():
    resultat = (1/9) * np.array([1 for i in range(2)])
    assert (resultat == u([1 for i in range(9)],p([1 for i in range(9)]))).all
            
def test_feq():
    resultat = W[0]*9
    assert resultat == feq(0,[0,0],p([1 for i in range(9)]))

def test_diffusion():
    resultat= np.array([[[1,0,0,0,0,0,0,0,0],[0 for i in range(9)]],[[0 for i in range(9)],[0,0,0,0,0,0,0,0,0]]])
    assert (resultat==diffusion(np.array([[[0 for i in range(9)],[0 for i in range(9)]],[[0 for i in range(9)],[1,0,0,0,0,0,0,0,0]]]))).all


def test_calculertableaudensite():
    resultat= CalculerTableauDensite(np.array([[[1 for i in range(9)],[1 for i in range(9)]],[[1 for i in range(9)],[1 for i in range(9)]]]))
    assert (resultat==[[1,9],[9,0]]).all
    
def test_sum():
    resultat=9
    assert resultat==sum([1 for i in range(9)])

def test_calculertableauvitesse():
    resultat=CalculerTableauVitesse(np.array([[[0 for i in range(9)],[0 for i in range(9)]],[[0 for i in range(9)],[0 for i in range(9)]]]),9)
    assert (resultat==np.array([[[0 for i in range(2)],[0 for i in range(2)]],[[0 for i in range(2)],[0 for i in range(2)]]])).all


def test_calculercompdequilibre():
    resultat= CalculerComposanteiTableauEquilibre(1,np.array([[[1,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0]],[[1,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0]]]))
    assert (resultat==0).all
