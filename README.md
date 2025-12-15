# Blog API (Authors & Posts)

## 📌 Project Overview

This project is a RESTful **Blog API** built using **FastAPI** and **SQLAlchemy**. It manages **Authors** and **Posts** with a **one-to-many relationship**, where one author can have multiple posts.

The API supports full **CRUD operations**, proper **data validation**, **cascade delete**, and optimized queries to avoid the **N+1 problem**.

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI
* **ORM:** SQLAlchemy
* **Database:** SQLite (can be easily switched to PostgreSQL)
* **Validation:** Pydantic
* **API Docs:** Swagger UI

---

## 📂 Project Structure

```
blog_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── blog.db
└── routers/
    ├── authors.py
    └── posts.py
```

---

## 🔗 Database Design

### Author Table

* id (Primary Key)
* name
* email (unique)

### Post Table

* id (Primary Key)
* title
* content
* author_id (Foreign Key → authors.id)

➡️ **One-to-Many Relationship**: One Author → Many Posts
➡️ **Cascade Delete**: Deleting an author deletes all related posts automatically.

---

## 🚀 How to Run the Project

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 2️⃣ Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic email-validator
```

### 4️⃣ Run the Server

```bash
uvicorn main:app --reload
```

### 5️⃣ Open Browser

* API Root: [http://127.0.0.1:8000](http://127.0.0.1:8000)
* Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📘 API Endpoints

### 👤 Authors

* **POST** `/authors` – Create a new author
* **GET** `/authors` – Get all authors
* **GET** `/authors/{id}` – Get author by ID
* **PUT** `/authors/{id}` – Update author
* **DELETE** `/authors/{id}` – Delete author (cascade delete posts)
* **GET** `/authors/{id}/posts` – Get all posts of an author

### 📝 Posts

* **POST** `/posts` – Create a new post
* **GET** `/posts` – Get all posts
* **GET** `/posts?author_id={id}` – Filter posts by author
* **GET** `/posts/{id}` – Get post with author details
* **PUT** `/posts/{id}` – Update post
* **DELETE** `/posts/{id}` – Delete post

---

## ⚠️ Error Handling

* Returns **404** if author or post is not found
* Returns **400** if creating a post with invalid author_id
* Prevents duplicate author emails

---

## ✅ Key Features

* RESTful API design
* One-to-many relationship using ORM
* Cascade delete support
* Input validation using Pydantic
* Avoids N+1 query problem using eager loading
* Auto-generated Swagger documentation

---

## 🎓 Learning Outcomes

* FastAPI project structure
* SQLAlchemy relationships
* REST API best practices
* Database integrity and validation
* Backend development workflow

---

## 👨‍💻 Author

Project developed as part of a backend development task.

---

## 📌 Status

✅ Completed and fully functional
