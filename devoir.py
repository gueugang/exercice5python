import utils.fonction as fonction
class User :
    def __init__(self, nom, prenom, age, tel):
        self.name = nom
        self.prenom =prenom
        self.age = age
        self.tel = tel
   
    def updateName(self,nom):
        self.name = nom
    def updatePrenom(self, prenom):
        self.prenom = prenom
    def updateage(self, age):
        self.age = age
    def updatetel (self, tel):
        self.tel = tel
    

    
        
#creer_user("ngoune","junior" ,  12, "65789")
# -------debut programme--------------------

def main ():
    try:
        fonction.affiche_menu()
        index = int(input("Reponse : "))
    except ValueError:
        print("choix non disponible ")
        main()
    while index != 0:
        match index:
            case 1:
                tab = fonction.demande_info(1)
                
                fonction.creer_user(tab[0], tab[1], tab[2], tab[3])
            case 2:
                tab = fonction.demande_info(2)
                user = fonction.update_user(tab[0],new_prenom=tab[2], new_age=tab[3], new_tel=tab[4])
                print(user)
            case 3:
                nom = fonction.demande_info(3)
                fonction.find_user(nom)
            case 4:
                nom, prenom =fonction.demande_info(4)
                fonction.delete_user(nom, prenom)
            case _:
                main()
        main()
main()