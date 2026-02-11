import random
# déclaration de variable dont je pense avoir besoin 
Joueur1="vous"
Joueur2="Ennemi"
pv_j1=50
pv_j2=50 
potion=random.randint(15,20)
choix=""

# début du script 
nb_potion=3
while not (pv_j1 <= 0 or pv_j2 <= 0):
    choix=input("Souhaitez-vous attaquer (1) ou utiliser une potion (2) ? ")
    if choix not in ["1","2"]:
        choix=input("Souhaitez-vous attaquer (1) ou utiliser une potion (2) ? ")
        
    elif choix == "1":
        attaque_j1 = random.randint(5,10)
        attaque_j2 = random.randint(5,15)
        pv_j2=pv_j2-attaque_j1
        pv_j1=pv_j1-attaque_j2
        pv_j1 = max(0, pv_j1)
        pv_j2 = max(0, pv_j2)

        print(f"Vous avez infligez {attaque_j1} points de dégats à l'ennemi⚔️")
        print(f"L'ennemi vous a infligé {attaque_j2} points de dégats⚔️")
        print(f"il vous reste {pv_j1} points de vie❤️")    
        print(f"il reste {pv_j2} points de vie à l'ennemi.❤️")   

    elif choix == "2":
        # 1 on verifie les popos 
        # 2a popo on decremente 
        # 2b pas de popo 
        if not (nb_potion == 0): 
            attaque_j2 = random.randint(5,15)
            nb_potion=nb_potion-1
            potion=random.randint(15,50)
            pv_j1=pv_j1-attaque_j2+potion

            pv_j1 = max(0, pv_j1)
            pv_j2 = max(0, pv_j2)

            print(f"Vous avez récupérez {potion} points de vie, {nb_potion} restantes 🧪")
            print(f"L'ennemi vous a infligé {attaque_j2} points de dégats⚔️")
            print(f"il vous reste {pv_j1} points de vie❤️")    
            print(f"il reste {pv_j2} points de vie à l'ennemi.❤️") 
            print("----------------------------------------------------------------------------------")

            attaque_j2 = random.randint(5,15)
            pv_j1=pv_j1-attaque_j2
            pv_j1 = max(0, pv_j1)
            pv_j2 = max(0, pv_j2)

            print("Vous passez votre tour...") 
            print(f"L'ennemi vous a infligé {attaque_j2} points de dégats⚔️")
            print(f"il vous reste {pv_j1} points de vie❤️")    
            print(f"il reste {pv_j2} points de vie à l'ennemi.❤️")  
        else:
            print("Vous n'avez pas de potion")
print("----------------------------------------------------------------------------------")
if pv_j2 <= 0:
    print("Vous avez gagnez")
else: 
    print("L'ennemi a gagné")

