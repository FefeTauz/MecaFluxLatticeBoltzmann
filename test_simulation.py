import numpy as np
from initialisation import *
from simulation import *

def test_p():
    resultat = p([1 for i in range(9)])
    assert resultat == 9
def test_u():
    resultat = (1/9) * np.array([1 for i in range(2)])
    assert (resultat == u([1 for i in range(9)],p([1 for i in range(9)]))
            
def test_feq():
    