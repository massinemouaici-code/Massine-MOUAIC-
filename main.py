import time
from src.capteur import CapteurTemperature, CapteurFumee, CapteurMouvement
from src.detection import AnalyseurMaison
from src.enregistrement import EnregistreurDB

temp_capteur = CapteurTemperature()
fumee_capteur = CapteurFumee()
mvt_capteur = CapteurMouvement()

analyseur = AnalyseurMaison()

db = EnregistreurDB()


while True:
    temp = temp_capteur.lire()
    fumee = fumee_capteur.lire()
    mouvement = mvt_capteur.lire()

    anomalies = analyseur.detecter(temp, fumee, mouvement)

    data = {
        "temperature": temp,
        "fumee": fumee,
        "mouvement": mouvement,
        "anomalies": anomalies,
        "timestamp": time.time()
    }

    db.inserer_mesure(data)
    print(data)

    time.sleep(2)
