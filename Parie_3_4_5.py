etudiant = {
    "matricule": "ETU001",
    "nom": "DIOP",
    "prenom": "Ali",
    "age": 20,
    "filiere": "GELO"
}
filieres = ("GELO", "SRT", "DevWeb")

print("Les filières :", filieres)
print("Nombre de filières :", len(filieres))

filiere = input("Entrez la filière : ")

if filiere in filieres:
    print("Filière valide")
else:
    print("Filière invalide")
etudiants = []

choix = 0

while choix != 8:

    print("\n===== GESTION DES ETUDIANTS =====")
    print("1. Ajouter un étudiant")
    print("2. Afficher tous les étudiants")
    print("3. Nombre total d'étudiants")
    print("4. Rechercher par matricule")
    print("5. Afficher par indice")
    print("6. Vérifier si un étudiant existe")
    print("7. Trier les étudiants par nom")
    print("8. Quitter")

    choix = int(input("Votre choix : "))

    if choix == 1:
        matricule = input("Matricule : ")
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        age = int(input("Age : "))
        filiere = input("Filière : ")

        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }

        etudiants.append(etudiant)
        print("Etudiant ajouté avec succès !")

    elif choix == 2:
        for etudiant in etudiants:
            print(etudiant)

    elif choix == 3:
        print("Nombre total :", len(etudiants))

    elif choix == 4:
        matricule = input("Entrez le matricule : ")
        trouve = False

        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                print(etudiant)
                trouve = True

        if trouve == False:
            print("Etudiant introuvable")

    elif choix == 5:
        indice = int(input("Entrez l'indice : "))

        if indice >= 0 and indice < len(etudiants):
            print(etudiants[indice])
        else:
            print("Indice invalide")

    elif choix == 6:
        matricule = input("Entrez le matricule : ")
        existe = False

        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                existe = True

        if existe == True:
            print("Cet étudiant existe.")
        else:
            print("Cet étudiant n'existe pas.")

    elif choix == 7:
        etudiants.sort(key=lambda etudiant: etudiant["nom"])
        print("Liste triée par nom.")

    elif choix == 8:
        print("Au revoir !")

    else:
        print("Choix invalide.")