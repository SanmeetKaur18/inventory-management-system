# Inventory Management System

## Project Overview

The Inventory Management System is a Python backend application developed to manage product records using REST APIs.

It allows users to add, view, update, and delete products stored in a PostgreSQL database.

## Tech Stack

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **Database:** PostgreSQL
- **Database Driver:** Psycopg 3
- **Data Validation:** Pydantic
- **API Testing:** Swagger UI
- **Code Editor:** Visual Studio Code

## Features

- Add new products.
- View all products.
- Update existing product details.
- Delete products.
- Validate product data using Pydantic.
- Handle errors using HTTP status codes.
- Connect Python application with PostgreSQL.
- Store database credentials using environment variables.

## API Endpoints

| Method | Endpoint                 | Description       |
| ------ | ------------------------ | ----------------- |
| POST   | `/products`              | Add a product     |
| GET    | `/products`              | View all products |
| PUT    | `/products/{product_id}` | Update a product  |
| DELETE | `/products/{product_id}` | Delete a product  |

## Project Structure

```text
Inventory-order-management/
│
├── venv/
├── main.py
├── database.py
├── .env
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/SanmeetKaur18/inventory-management-system.git
```

2. Navigate to the project directory:

```bash
cd inventory-management-system
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install the required packages:

```bash
pip install fastapi uvicorn "psycopg[binary]" python-dotenv
```

5. Create a `.env` file in the project root and configure your PostgreSQL credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=inventory_db
DB_USER=postgres
DB_PASSWORD=your_password
```

6. Make sure PostgreSQL is running and the `inventory_db` database and `products` table are created.

7. Start the application:

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the application, open:

`http://127.0.0.1:8000/docs`

Use Swagger UI to test the API endpoints.

## Error Handling and Validation

- Pydantic validates product input.
- Invalid product data returns HTTP 422.
- Missing products return HTTP 404.
- Database operation errors return HTTP 500.

## Future Improvements

- Add product search and filtering.
- Add pagination.
- Implement user authentication and authorization.
- Improve database transaction handling.
