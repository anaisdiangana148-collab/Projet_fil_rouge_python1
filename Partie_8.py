def statistiques_classe():

    print("STATISTIQUES DE LA CLASSE")

    print("Nombre d'étudiants :", len(etudiants))

    admis = 0
    ajournes = 0

    for etudiant in etudiants:

        if "notes" in etudiant:

            moyenne = sum(etudiant["notes"].values()) / 3

            if moyenne >= 10:
                admis = admis + 1
            else:
                ajournes = ajournes + 1

    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)