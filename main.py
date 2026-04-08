from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import uvicorn
import json
import uuid

app = FastAPI()


class UserService:
    def __init__(self, arquivo="userdatabase.json"):
        self.arquivo = arquivo
        self._load()

    def _load(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.dados = json.load(f)
        except:
            self.dados = []

    def _save(self):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(self.dados, f, ensure_ascii=False, indent=2)

    def get_all(self):
        return self.dados

    def get_user(self, iduser):
        for user in self.dados:
            if user["id"] == iduser:
                return user
        return None

    def create_user(self, name, senha):
        iduser = str(uuid.uuid4())
        user = {"id": iduser, "name": name, "senha": senha}
        self.dados.append(user)
        self._save()
        return user

    def update_user(self, iduser, name, senha):
        for user in self.dados:
            if user["id"] == iduser:
                user["name"] = name
                user["senha"] = senha
                self._save()
                return True
        return False

    def update_name(self, iduser, name):
        for user in self.dados:
            if user["id"] == iduser:
                user["name"] = name
                self._save()
                return True
        return False

    def delete_user(self, iduser):
        for user in self.dados:
            if user["id"] == iduser:
                self.dados.remove(user)
                self._save()
                return True
        return False

service = UserService()

@app.get("/")
def home():
    return "Bem Vindo Ao Fast Dark | /doc"


@app.get("/doc")
def doc():
    return """ 
        Comando Primario
        /user          | ver todos os user
        /userim        | ver sua informacao              | Request:iduser:str
        /creat         | Criar User
        /userPut       | Altera Tudo Do Seu User No Json | Request: iduser:str name:str senha:str
        /userName      | Altera o Nome                   | Request: iduser:str name:str
        /userDelete    | Deleta o User                   | Request: iduser:str"""


@app.get("/user")
def get_users():
    return service.get_all()


@app.get("/userim")
def userim(iduser: str):
    return service.get_user(iduser)


@app.post("/creat")
def create(name: str, senha: str):
    return service.create_user(name, senha)


@app.put("/userPut")
def user_put(iduser: str, name: str, senha: str):
    if service.update_user(iduser, name, senha):
        return "Sucesso"
    return "Erro"


@app.patch("/userName")
def user_name(iduser: str, name: str):
    if service.update_name(iduser, name):
        return "Sucesso"
    return "Erro"


@app.delete("/userDelete")
def delete_user(iduser: str):
    if service.delete_user(iduser):
        return "Sucesso"
    return "Erro"


@app.get("/adm")
def adm():
    return RedirectResponse("https://i.pinimg.com/originals/f1/cd/a3/f1cda3f4aa0731465cce7904ff126e48.png")


if __name__ == "__main__":
    uvicorn.run("main:app",host="0.0.0.0",port=8000,reload=True)