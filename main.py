# Gestion des étudiants

print("=== GESTION DES ETUDIANTS ===")

# Liste des filières
filieres = ("GELO", "SRT", "DevWeb")

# Liste des étudiants
etudiants = []

# Saisie des informations
matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prenom : ")
age = int(input("Age : "))
filiere = input("Filiere : ")

# Vérification
if age >= 16 and filiere in filieres:

    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }

    etudiants.append(etudiant)

    print("Etudiant ajoute avec succes !")

else:
    print("Erreur : age ou filiere invalide.")

# Affichage
print("\n=== LISTE DES ETUDIANTS ===")

for etudiant in etudiants:
    print(etudiant)
    print("\n===== GESTION DES ETUDIANTS =====")

choix = 0

while choix != 7:

    print("\n1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")

    choix = int(input("Votre choix : "))

    if choix == 1:
        print("Ajouter un étudiant")

    elif choix == 2:
        print("Afficher les étudiants")

    elif choix == 3:
        print("Rechercher un étudiant")

    elif choix == 4:
        print("Enregistrer les notes")

    elif choix == 5:
        print("Afficher le bulletin")

    elif choix == 6:
        print("Afficher les statistiques")

    elif choix == 7:
        print("Au revoir !")

    else:
        print("Choix invalide !")