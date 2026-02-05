from model import User
from fastapi import FastAPI

# instance 
app = FastAPI()
# data
users = [
     User(id=1,name="sai",age=25,gender="male"),
     User(id=2,name="ravi",age=23,gender="male"),
]
# routes
@app.get("/")
async def homepage():
     return {"message":"welcome to fastapi"}
# display all the users
@app.get("/users")
async def user_info():
     return users
# create new user
@app.post("/users")
async def create_user(user:User):
     users.append(user)
     return {"message":f"new user created successfully {user}"}
# specific user http://127.0.0.1:8000/users/3
@app.get("/users/{id}")
async def user_info(id:int):
     for user in users:
          if user.id == id:
               return user
     return {"error":f"user not found id {id}"}
# update
@app.put("/users/{id}")
async def update_user(id:int,user:User):
     for i in range(len(users)): #5 -1 0-4
          if users[i].id == id:
               users[i] = user 
               return {"message":f"updated user successfully {user}"}
     return {"error":"failed to update"}
# delete a user
@app.delete("/users/{id}")
async def delete_user(id:int):
     for i in range(len(users)): #5 -1 0-4
          if users[i].id == id:
               delete_user = users.pop(i)
               return {"message":f"delete user successfully {delete_user}"}
     return {"error":"delete user"}
   