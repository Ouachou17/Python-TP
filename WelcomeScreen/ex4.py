# # # releve = [ ("Ali", "Python", 16),
# # #            ("Brahim",   "Python", 12),
# # #            ("Ali", "Python", 14),
# # #            ("Sara", "Python", 18),
# # #            ("Brahim",   "Python",  9),
# # #            ("Ali", "SQL", 15 ),
# # #            ("Sara", "SQL",    15),
# # #            ("Brahim",   "SQL",    13),
# # #            ("Sara", "Algo",   17),
# # #            ("Brahim",   "Algo",   10),
# # #            ("Doha", "SQL",    14),
# # #            ("Doha", "Algo",   8)
# # # ]
# # #
# # # noms = set([elem[0] for elem in releve ])
# # # modules = set([elem[1] for elem in releve])
# # #
# # # # print(noms)
# # # # print(modules)
# # #
# # # note_dict = {}
# # # for rel in releve:
# # #     note_dict.setdefault(rel[0], []).append(rel[2])
# # #
# # # print(note_dict)
# # #
# # # global x=5
# # # def maththth():
# # #     x=7
# # #     print(x)
# # #
# # # maththth()
# # #
# #
# #
# #
# # import pandas as pd
# # from sklearn.model_selection import train_test_split
# # from sklearn.tree import DecisionTreeClassifier
# # from sklearn.metrics import accuracy_score
# #
# # X = pd.read_csv("X.csv").values
# # Y = pd.read_csv("Y.csv").values
# # X = np.loadtxt("X.csv",delimiter=",")
# # Y = np.loadtxt("Y.csv",delimiter=",")
# #
# # X = pd.get_dummies(X)
# #
# # X_train,X_test,y_train,y_test = train_test_split(X,Y,test_size = 0.2)
# #
# # model = DecisionTreeClassifier()
# # model.fit(X_train,y_train)
# #
# # y_pred = model.predict(X_test)
# #
# # accuracy = accuracy_score(y_test,y_pred)
# #
# # error_rate = 1 - accuracy
# #
# #
# #
# #
# #
# #
# # from sklearn import dataseets
# # from numpy import loadtxt
# # from sklearn.model_selection import train_test_split
# # from sklearn.tree import TreeDecisionClassifier
# # from sklearn.metrics import accuracy_score
# #
# # x = loadtxt('')
# # y = loadtxt('')
# #
# # X-train,x-test,y_train,y_test = train_test_split(x,y,test_size = 0.2)
# #
# # model = DecisionTreeClassifier()
# # model.fit(X_train,y_train)
# #
# # y_pred = model.predict(X_test)
# #
# # accuracy = accuracy_score(Y_test,Y_pred)
# #
# from abc import abstractmethod
#
#
# class CompteBancaire:
#     def __init__(self,numero,titulaire,solde):
#         self.numero = numero
#         self.titulaire = titulaire
#         self.solde = solde
#
#     def deposer(self,montant):
#         self.solde+=montant
#
#     def retirer(self,montant):
#         if self.solde > montant:
#             self.solde -= montant
#             return True
#         return False
#
#     def affihcerSolde(self):
#         print(self.solde)
#
# class CompteEpargne(CompteBancaire):
#     def  __init__(self,numero,titulaire,solde,taux_interet):
#         super().__init__(numero,titulaire,solde)
#         self.taux_interet = taux_interet
#
#     def calculer_interets(self):
#         self.solde += self.solde * self.taux_interet
#
#     def retirer(self,montant):
#         if montant > 5000:
#             return super().retirer(montant)
#         return False
#
# class CompteJeune(CompteBancaire):
#     def retirer(self,montant):
#         if self.solde > 0:
#             return super().retirer(montant)
#
#     def depser(self,montant):
#         self.solde += montant + montant * 5/100
#         return super().depser(montant)
#
# class Animal(ABC):
#     def __init__(self,nom,age,poids):
#         self.nom = nom
#         self.age = age
#         self.poids = poids
#
#     def vieillir(self):
#         self.age+=1
#
#     def se_presenter(self):
#         self.parler()
#         self.se_depacer()
#
#     @abstractmethod
#     def parler(self):
#         pass
#
#     @abstractmethod
#     def se_depacer(self):
#         pass
#
from abc import ABC, abstractmethod
#
# class Mammifere(ABC,Animal):
#     @abstractmethod
#     def allaiter(self):
#         pass
#
# class Chien(Mammifere):
#     pass
#
# class Oiseau(Animal):
#     pass
#
# class Poisson(Animal):
#     pass
#
from pickle import EMPTY_LIST

matchs = [
 ("Karim", "Football", 2, 3),
 ("Leila", "Football", 4, 3),
 ("Karim", "Basket", 15, 2),
 ("Youssef", "Football", 1, 3),
 ("Leila", "Tennis", 3, 1),
 ("Youssef", "Tennis", 2, 1),
 ("Karim", "Tennis", 4, 1),
]

#first question in exercice 1
def regrouper(matches):
    myDict = {}
    for match in matches:
        myDict[match[0]] = []
        for j in matches:
            if match[0] == j[0]:
                myDict[match[0]].append((j[2], j[3]))

    return myDict

# print(regrouper(matchs))




#Q2 exercice 1
def Seperate():
    joueurs_tennis = set()
    joueurs_basket = set()

    for joueur, discipline, points, coefficient in matchs:
        if discipline == "Tennis":
            joueurs_tennis.add(joueur)

        elif discipline == "Basket":
            joueurs_basket.add(joueur)

    joueurs_tennis_sans_basket = joueurs_tennis - joueurs_basket

    print(joueurs_tennis)
    print(joueurs_basket)
    print(joueurs_tennis_sans_basket)

# Seperate()


#ex1 Q3
def score_moyen(params):
    if len(params) == 0:
        return None
    product = 0
    sum = 0
    for i in params:
        product += i[0] * i[1]
        sum += i[1]

    return (product / sum).__round__(2)


# print(score_moyen([(15,2),(2,3.333333333)]))

#q4 my way ex1
myNewDict = regrouper(matchs)

for key,value in myNewDict.items():
    myNewDict[key] = score_moyen(value)

# print(myNewDict)

#q4 ex1
nouveau_dict = {
    joueur: score_moyen(couples) for joueur, couples in regrouper(matchs).items()
}

# print(nouveau_dict)

#q5 ex1
def majorer(points,bonus=1):
    somme = 0
    if bonus + points > 20:
        somme = 20
    else:
        somme = points + bonus

    return somme



# print(majorer(15))

#q6 ex1
def onlyFootball(matchs):
    foot = []
    for i in matchs:
        if i[1] == "Football":
            foot.append((i[0],majorer(i[2])))
    print(foot)

# onlyFootball(matchs)

#q7 ex1
def qualifies(scores,seuil = 8):
    newArray = [(name,value) for name, value in scores if value >= seuil]
    print(newArray)
    newArray = sorted(newArray, key=lambda x: x[1], reverse=True)
    return newArray

scores = [
    ("Karim", 12),
    ("Leila", 7),
    ("Youssef", 15),
    ("Sara", 8)
]

# print(qualifies(scores,8))

class Personne(ABC):
    def __init__(self,nom,age):
        self.nom = nom
        self.age = age

    @abstractmethod
    def fonction(self):
        pass

    def __str__(self) -> str:
        return f"{self.nom} + {self.age} + {self.fonction()}"

class Medecine(Personne):
    def __init__(self,matricule,**kwargs):
        super().__init__(**kwargs)
        self.matricule = matricule
        self.consultations= []

    def __eq__(self,medecine):
        return self.matricule == medecine.matricule

    def __lt__(self,medecine):
        result = self.duree_totale() - medecine.duree_totale()
        return result < 0

    def ajouter_consultation(self,duree):
        self.consultations.append(duree)

    def duree_totale(self):
        sum = 0
        for i in self.consultations:
            sum += i

        return sum

    def fonction(self):
        return self.matricule


class Patient(Personne):
    def __init__(self,pathologie,tension,**kwargs):
        super().__init__(**kwargs)
        self.pathologie = pathologie
        self.tension = tension

    @property
    def tension(self):
        return self._tension

    @tension.setter
    def tension(self,tension):
        if tension >= 0:
            self._tension = tension
        else:
            raise ValueError("Tension must be greater than 0")

    def fonction(self):
        return self.pathologie

class Interne(Medecine,Patient):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)

    def fonction(self):
        return "interne"

interne = Interne(nom="Sami", age=25, matricule=123,
                  pathologie="Diabète", tension=5)

print(interne.matricule)
print(interne.duree_totale())
print(interne.pathologie)
print(interne.tension)
interne.ajouter_consultation(1000)
print(interne.duree_totale())

class Service:
    def __init__(self):
        self.membres = []

    def ajouter_membre(self,membre):
        self.membres.append(membre)

    def __len__(self):
        return len(self.membres)

    def __contains__(self,membre):
        return membre in self.membres

    def __iter__(self):
        return iter(self.membres)

medecine1 = Medecine(nom="ahmed",age=22,matricule=15)
medecine1.ajouter_consultation(10)
medecine2 = Medecine(nom="ali",age=22,matricule=25)
medecine2.ajouter_consultation(20)
patient1 = Patient(nom="zohir",age=22,pathologie="Pathologie", tension=15)
interne1 = Interne(
    nom="Sami", age=25,
    matricule=123,
    pathologie="Diabète",
    tension=15
)
interne1.ajouter_consultation(30)
membres = Service()
membres.ajouter_membre(medecine1)
membres.ajouter_membre(patient1)
membres.ajouter_membre(medecine2)
membres.ajouter_membre(interne1)

for membre in membres:
    print("membre" , membre)

medecins = []
for membre in membres:
    if isinstance(membre, Medecine):
        medecins.append(membre)

print(len(medecins))

for medecin in medecins:
    print(medecin)

medecins_sorted = sorted(medecins,key=lambda m:m.duree_totale(),reverse=True)

for medecin in medecins_sorted:
    print(medecin)

