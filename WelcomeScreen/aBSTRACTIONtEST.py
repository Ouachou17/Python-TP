from abc import ABC, abstractmethod

from docutils.transforms.peps import non_masked_addresses


class Employe(ABC):
    def __init__(self,nom,salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def Afficher(self):
        return "self.salaire_base = self.salaire_base + 1"

    @abstractmethod
    def calculer(self):
        pass

class Manager(Employe):
    def calculer(self):
        return self.salaire_base + 1


# e = Employe("B",5)
