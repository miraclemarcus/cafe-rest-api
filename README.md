# Cafe REST API

A RESTful API built with **Python, Flask and SQLAlchemy** for managing a database of cafes. It supports full CRUD operations, location search and API-key-protected write operations, and has been hardened following a security review of the original version.

---

## Table of Contents

* [Features](#features)
* [Security](#security)
* [Technologies](#technologies)
* [Setup & Installation](#setup--installation)
* [API Endpoints](#api-endpoints)
* [Testing](#testing)
* [License](#license)

---

## Features

* Full **CRUD operations**: create, read, update and delete cafes.
* Search cafes by location and get a random cafe.
* API key authentication for updating prices and deleting cafes.
* Input validation with clear error messages and correct HTTP status codes.
* Duplicate detection when adding cafes.

---

## Security

The original version of this API was reviewed and the following issues were fixed:

| Issue in original version | Fix |
| ------------------------- | --- |
| API key hard-coded in the source code | Key is loaded from the `API_KEY` environment variable; the app refuses to start without it |
| API key sent in the URL query string (visible in logs and browser history) | Key is sent in the `X-API-Key` request header |
| Plain string comparison of keys | Constant-time comparison with `hmac.compare_digest` to prevent timing attacks |
| Price updates required no authentication | `PATCH` now requires a valid API key, the same as `DELETE` |
| No input validation on `/add` | Required fields, URL format checks and safe boolean parsing |
| Flask debug mode enabled | Debug mode disabled |
| SQLite database committed to the repository | Database excluded through `.gitignore` |

---

## Technologies

* Python 3
* Flask
* Flask-SQLAlchemy / SQLAlchemy ORM
* SQLite

---

## Setup & Installation

1. Clone the repo:

```bash
git clone https://github.com/miraclemarcus/cafe-rest-api.git
cd cafe-rest-api
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate      # Mac/Linux
.venv\Scripts\activate         # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set your API key (generate a random one first):

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"

export API_KEY="your-generated-key"     # Mac/Linux
set API_KEY=your-generated-key          # Windows (Command Prompt)
$env:API_KEY="your-generated-key"       # Windows (PowerShell)
```

5. Run the app:

```bash
python main.py
```

The app runs locally at `http://127.0.0.1:5000/`. The SQLite database is created automatically on first run.

---

## API Endpoints

| Method | Endpoint                                        | Auth          | Description                          |
| ------ | ----------------------------------------------- | ------------- | ------------------------------------ |
| GET    | `/`                                             | –             | Home page (renders index.html)       |
| GET    | `/random`                                       | –             | Get a random cafe                    |
| GET    | `/all`                                          | –             | Get all cafes                        |
| GET    | `/search?loc=<location>`                        | –             | Search cafes by location             |
| POST   | `/add`                                          | –             | Add a new cafe (form data)           |
| PATCH  | `/update_price/<int:cafe_id>?new_price=<price>` | `X-API-Key`   | Update coffee price for a cafe       |
| DELETE | `/report-closed/<int:cafe_id>`                  | `X-API-Key`   | Delete a cafe                        |

**Required fields for `/add`:** `name`, `map_url`, `img_url`, `loc`, `seats`
**Optional fields:** `has_wifi`, `has_sockets`, `has_toilet`, `can_take_calls` (`true`/`false`), `coffee_price`

**Response codes:** `200` OK, `201` Created, `400` Bad request, `403` Invalid or missing API key, `404` Not found, `409` Duplicate cafe

---

## Testing

Endpoints were tested locally with curl. Example requests:

```bash
# Add a cafe
curl -X POST http://127.0.0.1:5000/add \
  -d "name=Test Cafe" -d "map_url=https://maps.example.com" \
  -d "img_url=https://img.example.com/a.jpg" -d "loc=Testville" -d "seats=10-20"

# Rejected: wrong API key (403)
curl -X DELETE http://127.0.0.1:5000/report-closed/1 -H "X-API-Key: wrong"

# Accepted: valid API key
curl -X DELETE http://127.0.0.1:5000/report-closed/1 -H "X-API-Key: $API_KEY"
```

Tested cases: missing fields (400), invalid URLs (400), duplicate names (409), wrong or missing API key on `PATCH` and `DELETE` (403), valid key (success), and correct parsing of `false` values for boolean fields.

---

## License

This project is open-source and free to use.
