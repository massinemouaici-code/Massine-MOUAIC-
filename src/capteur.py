import random


class CapteurTemperature:
    def lire(self):
        return round(random.uniform(15, 35), 2)


class CapteurFumee:
    def lire(self):
        return random.choice([0, 0, 0, 1])  


class CapteurMouvement:
    def lire(self):
        return random.choice([0, 1])  
