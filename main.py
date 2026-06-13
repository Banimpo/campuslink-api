from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


users = [
    {
        "id": 1,
        "name": "Awa",
        "age": 21,
        "email": "awa@campuslink.com"
    },
    {
        "id": 2,
        "name": "Moussa",
        "age": 23,
        "email": "moussa@campuslink.com"
    },
    {
        "id": 3,
        "name": "Fatou",
        "age": 20,
        "email": "fatou@campuslink.com"
    },
    {
        "id": 4,
        "name": "Ibrahim",
        "age": 24,
        "email": "ibrahim@campuslink.com"
    }
]



@app.get("/users")
def get_all_users():
    return users




@app.get("/users/{user_id}")
def get_one_users(user_id : int):
    for i in range(0,len(users)) :
       if users[i]["id"]== user_id :      
        return users[i]
    return {"user introuvable"}




class User(BaseModel) :
    id : int
    name : str
    age : int
    email : str


@app.post("/users")
def add_user(user : User) :
   for u in users :
       if u["email"]== user.email :      
        return {"error": "Email déjà utilisé"}
   users.append(user.model_dump())
   return {"message": "Ajouté avec succès"}



@app.delete("/users/{user_id}")
def delete_one_user(user_id : int):
    for u in users :
       if u["id"]== user_id :  
        users.remove(u)    
        return { "message": "Utilisateur supprimé"}
    return {"user introuvable"}




