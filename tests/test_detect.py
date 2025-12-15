import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.detection import AnalyseurMaison


def test_detection_anomalies():
    analyseur = AnalyseurMaison()
    anomalies = analyseur.detecter(32, 1, 1)

    assert "Température élevée" in anomalies
    assert "Fumée détectée" in anomalies
    assert "Mouvement détecté" in anomalies
