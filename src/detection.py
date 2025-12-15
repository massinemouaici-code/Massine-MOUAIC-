class AnalyseurMaison:
    def detecter(self, temp, fumee, mouvement):
        anomalies = []

        if temp > 30:
            anomalies.append("Température élevée")

        if fumee == 1:
            anomalies.append("Fumée détectée")

        if mouvement == 1:
            anomalies.append("Mouvement détecté")

        return anomalies
