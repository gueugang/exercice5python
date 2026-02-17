import json

class User :
    def __init__(self, nom, prenom, age, tel):
        self.name = nom
        self.prenom =prenom
        self.age = age
        self.tel = tel
def saver_user(user):
    try:
        with open("users.json", "r")as file :
            users = json.load(file)
            print(users)
    except (FileNotFoundError, json.JSONDecodeError):
        users = []
        
    users.append({
        "name": user.name,
        "prenom": user.prenom,
        "age": user.age,
        "tel": user.tel
    })
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)

# user1 = User("ngoune", "loic", 10, "6778218")
# saver_user(user1)

def find_user(name):
    try:
        with open("users.json", "r") as file:
            users = json.load(file)
            
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    userf = []
    for user in users :
        if user["name"] == name:
            userf.append(user)
    if userf:
        
        print(userf)
        return userf
    return None
#user = find_user("ngoun")
# print(user)
# if user:
#     print(user.name, user.prenom)
# else:
#     print("utilisateur non existent")


def delete_user(name, prenom):
    try:
        with open ("users.json", "r")as file:
            users = json.load(file)
    except FileNotFoundError:
        print("fichier non existant")
        return None
# suppression 
    users = [ user for user in users if (user["name"] != name and user["prenom"] 
                                         != prenom)]
    
    with open("users.json", "w") as file:
        json.dump(users, file, indent = 4)
    
    print("utilisateur suprimer ")
    
# delete_user("ngoun")


def update_user(name , new_name=None, new_prenom=None, new_age=None, new_tel=None):
    try:
        with open ("users.json") as file:
            users = json.load(file)
            #print(users)
    except (FileNotFoundError, json.JSONDecodeError):
        print("fichier inexistant")
        return
    #print(users)
    for user in users :
        if user["name"] == name:
            if new_name:
                user["name"] = new_name
            if new_prenom:
                user["prenom"] = new_prenom
            if new_age :
                user["age"] = new_age
            if new_tel:
                user["tel"] = new_tel
            break
    else:
            print(f"utilisateur {name} nom trouver")
            return
    with open("users.json", "w") as file:
        json.dump(users, file, indent = 4)
    
    print("utilisateur modifier avec succe")
#update_user("gueugang",new_prenom="loic", new_age=25, new_tel="657796402")
            
def creer_user(nom, prenom, age, tel):
    user =User(nom, prenom, age, tel)
    saver_user(user)   
    
def affiche_menu ():
    print("*****************************************************")
    print("\n                      MENU     \n")
    print("*****************************************************")
    print("\n 1. Creer un utilisateur")
    print("\n 2. Mettre a jour un uilisateur")
    print("\n 3. rechercher un utilisateur")
    print("\n 4. Supprimer un utilisateur")

def demande_info(index):
    print("*********************************************************")
    if(index == 1):
        try:
            tab = []
            name = input("Nom : ")
            tab.append(name)
            prenom = input("Prenom : ")
            tab.append(prenom)
            age = int(input("Age : "))
            tab.append(age)
            tel = input("Tel")
            tab.append(tel)
            return tab
        except ValueError:
            print("L'age ne passe pas ")
            #tab = demande_info(index)
        return tab
    if(index == 2):
        try:
            tab = []
            name = input("Nom : ")
            tab.append(str(name))
            New_name = input("New_NOM")
            tab.append(New_name)
            New_prenom = input("New_Prenom : ")
            tab.append(New_prenom)
            New_age = int(input("New_Age : "))
            tab.append(New_age)
            New_tel = input("New_Tel")
            tab.append(New_tel)
            print(tab)
            return tab
        except ValueError:
            print("L'age ne passe pas ")
            #tab = demande_info(index)
        return tab
    if (index == 4):
        name = input("Nom : ")
        prenom = input("Prenom : ")
        return name,prenom
    if (index == 3):
        name = input("Nom : ")  
        return name 
    return None