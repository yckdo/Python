import sys
#Création de mon interface 
# print("Choisissez parmi les 5 options suivantes : ")
# print("1., Ajouter un élément à la liste de courses")
# print("2. Retirer un élément de la liste de courses")
# print("3. Afficher les éléments de la liste de courses")
# print("4. Vider la liste de courses")
# print("5. Quitter le programme")

# choix = input("Votre choix : ")

#en fonction du choix on va réaliser une action puis revenir a l'affichage du menu 
#grand boucle qui termine toujour par afficher le menu 

# while choix not in ["1","2","3","4","5"]:
#     print("Votre choix n'est pas bon")
#     choix = input("Votre choix : ")

# if choix == "1":
#     element = input("Entrez l'élément à ajouter : ")
#     Liste_de_course.append(element)
#     print(f"{element} a été ajouté à la liste de courses.")
# elif choix == "2":
#     element = input("Entrez l'élément à supprimer : ")
#     Liste_de_course.remove(element)
#     print(f"{element} a été supprimer à la liste de courses.")
# elif choix == "3":
#     print(Liste_de_course)
# elif choix == "4":
#     Liste_de_course.clear()
#     print("la liste de courses a été vidée")
# elif choix == "5":
#     sys.exit()

# On affiche le menu 
print("Choisissez parmi les 5 options suivantes : ")
print("1. Ajouter un élément à la liste de courses")
print("2. Retirer un élément de la liste de courses")
print("3. Afficher les éléments de la liste de courses")
print("4. Vider la liste de courses")
print("5. Quitter le programme")
# on recupère l'input
choix = input("Votre choix: ")
# 1 cas : Si l'input n'est pas 1 2 3 4 5 alors on redemande 
while choix not in ["1","2","3","4","5"]:
    print("Vous n'avez selectionnez aucun choix possible")
    choix = input("Votre choix: ")

Liste_de_course=[]
# 2 cas : sinon on active l'algorithme correspondant a l'input 
if choix == "1":
    element = input("Entrez l'élément à ajouter : ")
    Liste_de_course.append(element)
    print(f"{element} a été ajouté à la liste de courses.")
    print("--------------------------------------")
    print("Choisissez parmi les 5 options suivantes : ")
    print("1. Ajouter un élément à la liste de courses")
    print("2. Retirer un élément de la liste de courses")
    print("3. Afficher les éléments de la liste de courses")
    print("4. Vider la liste de courses")
    print("5. Quitter le programme")
    choix = input("Votre choix: ")
elif choix == "2":
    element = input("Entrez l'élément à supprimer : ")
    Liste_de_course.remove(element)
    print(f"{element} a été ajouté à la liste de courses.")
    print("--------------------------------------")
    print("Choisissez parmi les 5 options suivantes : ")
    print("1. Ajouter un élément à la liste de courses")
    print("2. Retirer un élément de la liste de courses")
    print("3. Afficher les éléments de la liste de courses")
    print("4. Vider la liste de courses")
    print("5. Quitter le programme")
    choix = input("Votre choix: ")

# 1 cas : Si l'input n'est pas 1 2 3 4 5 alors on redemande 


# Si 1 alors on ajoute puis on écrit la phrase puis on renvoit au menu 
# Si 2 alors on retire puis on écrit la phrase puis on renvoit au menu 
# Si 3 alors on affiche puis on écrit la phrase puis on renvoit au menu 
# Si 4 alors on vide la liste puis on écrit la phrase puis on renvoit au menu 

# Si 5 on arrete avec exit 








  

