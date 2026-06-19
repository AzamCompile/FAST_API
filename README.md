# FastAPI CRUD API

A simple CRUD API built with **FastAPI**.

## Features

* Create Item
* Get All Items
* Get Item by ID
* Update Item
* Delete Item

## Technologies

* Python 3
* FastAPI
* Pydantic
* Uvicorn

## Installation

Clone the repository:

```bash
git clone https://github.com/AzamCompile/FAST_API.git
```

Go to the project directory:

```bash
cd your-repository
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Project

```bash
uvicorn main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

## Endpoints

| Method | Endpoint         | Description    |
| ------ | ---------------- | -------------- |
| GET    | /                | Home           |
| POST   | /items           | Create Item    |
| GET    | /items           | Get All Items  |
| GET    | /items/{item_id} | Get Item by ID |
| PUT    | /items/{item_id} | Update Item    |
| DELETE | /items/{item_id} | Delete Item    |

## Example Request

```json
{
    "name": "Apple"
}
```

## Example Response

```json
{
    "message": "Item created",
    "items": [
        "Apple"
    ]
}
```

## Author

Azamjon Sagdullayev
