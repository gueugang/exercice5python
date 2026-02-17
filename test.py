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
    except (FileNotFoundError, json.JSONDecodeError):
        print("fichier inexistant")
        return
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
            print("utilisateur nom trouver")
            return
    with open("users.json", "w") as file:
        json.dump(users, file, indent = 4)
    
    print("utilisateur modifier avec succe")
update_user("gueugang",new_prenom="loiiiiiiiiiii", new_age=25, new_tel="657796402")
            
    