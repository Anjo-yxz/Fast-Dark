# 👁️ Fast Dark CRUD

<p align="center">
  
<img width="300" height="250" alt="image" src="https://github.com/user-attachments/assets/b7103564-b78f-4e28-bcf8-457b071f7edb" />

</p>


---

## 📌 Sobre o projeto

Essa API permite:

* Criar usuários
* Listar usuários
* Buscar usuário por ID
* Atualizar dados
* Deletar usuário

> ⚠️ Aviso: Este projeto é apenas para fins educacionais. Não utilize em produção sem melhorias de segurança.

---

## ⚙️ Requisitos

Antes de rodar o projeto, você precisa ter instalado:

* Python 3.10+
* pip
* FastAPI
* Uvicorn

Instale as dependências com:

```bash
pip install fastapi uvicorn
```

---

## ▶️ Como rodar o projeto

Execute o arquivo principal:

```bash
python main.py
```

Ou diretamente com uvicorn:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 🌐 Porta da aplicação

A API roda na porta:

```
http://localhost:8000
```

Você pode acessar:

* Home: `/`
* Documentação: `/doc`

---

## 📡 Testando com Ngrok

Se quiser testar sua API publicamente (ou compartilhar com alguém), use o **ngrok**:

### 1. Instale o ngrok

https://ngrok.com/download

### 2. Rode sua API na porta 8000

### 3. Execute o comando:

```bash
ngrok http 8000
```

Isso vai gerar um link público, algo como:

```
https://abc123.ngrok.io
```

Agora qualquer pessoa pode acessar sua API por esse link.

---

## 📚 Rotas disponíveis

### 🔹 GET `/`

Mensagem de boas-vindas

---

### 🔹 GET `/doc`

Lista de comandos disponíveis

---

### 🔹 GET `/user`

Lista todos os usuários

---

### 🔹 GET `/userim?iduser=ID`

Retorna um usuário específico

---

### 🔹 POST `/creat`

Cria um novo usuário

**Parâmetros:**

* name
* senha

---

### 🔹 PUT `/userPut`

Atualiza todos os dados do usuário

**Parâmetros:**

* iduser
* name
* senha

---

### 🔹 PATCH `/userName`

Atualiza apenas o nome

**Parâmetros:**

* iduser
* name

---

### 🔹 DELETE `/userDelete`

Remove um usuário

**Parâmetros:**

* iduser

---

## ⚠️ Pontos importantes

* Senhas estão sendo salvas sem criptografia (não seguro)
* Banco de dados é um arquivo JSON (limitado)
* Não há autenticação

---

## 💡 Melhorias futuras

* Implementar hash de senha (bcrypt)
* Usar banco de dados real (MongoDB, PostgreSQL)
* Adicionar autenticação com JWT
* Validação com Pydantic
.
