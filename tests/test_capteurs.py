import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.capteur import (
    CapteurTemperature,
    CapteurFumee,
    CapteurMouvement,
)


def test_temperature_range():
    capteur = CapteurTemperature()
    valeur = capteur.lire()
    assert 15 <= valeur <= 35


def test_fumee_valeurs():
    capteur = CapteurFumee()
    valeur = capteur.lire()
    assert valeur in [0, 1]


def test_mouvement_valeurs():
    capteur = CapteurMouvement()
    valeur = capteur.lire()
    assert valeur in [0, 1]
