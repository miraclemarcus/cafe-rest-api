
---

# Cafe REST API

A RESTful API built with **Python, Flask, and SQLAlchemy** to manage cafes. This project demonstrates CRUD operations, database integration, and API development best practices.

---

## **Table of Contents**

* [Features](#features)
* [Technologies](#technologies)
* [Setup & Installation](#setup--installation)
* [API Endpoints](#api-endpoints)
* [Testing](#testing)
* [License](#license)

---

## **Features**

* Full **CRUD operations**: create, read, update, delete cafes.
* Search cafes by location and get a random cafe.
* API key authentication for deleting cafes.
* Input validation and error handling for robust behavior.
* Documented and testable endpoints using **Postman**.

---

## **Technologies**

* Python 3
* Flask
* Flask-SQLAlchemy / SQLAlchemy ORM
* SQLite (database)
* Postman (API testing)

---

## **Setup & Installation**

1. Clone the repo:

```bash
git clone https://github.com/MiracleMarcus/cafe-rest-api.git
cd Cafe-API
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
python app.py
```

* The app runs locally at `http://127.0.0.1:5000/`.
* Use Postman to test endpoints.

---

## **API Endpoints**

| Method | Endpoint                                        | Description                         |
| ------ | ----------------------------------------------- | ----------------------------------- |
| GET    | `/`                                             | Home page (renders index.html)      |
| GET    | `/random`                                       | Get a random cafe                   |
| GET    | `/all`                                          | Get all cafes                       |
| GET    | `/search?loc=<location>`                        | Search cafes by location            |
| POST   | `/add`                                          | Add a new cafe (form data required) |
| PATCH  | `/update_price/<int:cafe_id>?new_price=<price>` | Update coffee price for a cafe      |
| DELETE | `/report-closed/<int:cafe_id>?api_key=<key>`    | Delete cafe (requires API key)      |

---

## **Testing**

* Endpoints tested locally using Postman.
* Supports input validation and error handling.
* Example Postman documentation: [Postman Doc](https://documenter.getpostman.com/view/51435259/2sBXVfkXuS)

---

## **License**

This project is open-source and free to use.

---# cafe-rest-api
RESTful API built with Flask and SQLAlchemy to manage cafes. Implements full CRUD functionality, search by location, API key–protected deletion, and SQLite database integration. Includes input validation, error handling, and Postman-tested endpoints.
