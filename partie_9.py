etudiants = []

def ajouter_etudiant():
    nom = input("Nom : ")
    etudiants.append(nom)
    print("Étudiant ajouté")


def afficher_etudiants():
    for nom in etudiants:
        print(nom)


def rechercher_etudiant():
    nom = input("Nom : ")

    if nom in etudiants:
        print("Étudiant trouvé")
    else:
        print("Étudiant introuvable")


def saisir_notes():
    n1 = float(input("Note Python : "))
    n2 = float(input("Note Maths : "))
    n3 = float(input("Note Anglais : "))


def calculer_moyenne():
    moyenne = (15 + 12 + 16) / 3
    print("Moyenne :", moyenne)


def generer_bulletin():
    print("Bulletin de notes")
    afficher_etudiants()


def statistiques_classe():
    print("Nombre d'étudiants :", len(etudiants))


def afficher_menu():
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Saisir les notes")
    print("5. Afficher le bulletin")
    print("6. Statistiques")
    print("7. Quitter")


# Fonction lambda
moyenne = lambda a, b, c: (a + b + c) / 3

print(moyenne(15, 12, 16))