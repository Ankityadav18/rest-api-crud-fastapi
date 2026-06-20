# REST API Explained with Real Examples

A practical demonstration of REST API concepts built with **FastAPI** (Python). This project covers the core CRUD operations (Create, Read, Delete) with proper HTTP status codes, request/response handling, and interactive API documentation.

## Table of Contents

- [What is an API?](#what-is-an-api)
- [REST API Concepts](#rest-api-concepts)
  - [GET](#get)
  - [POST](#post)
  - [PUT](#put)
  - [DELETE](#delete)
- [HTTP Status Codes](#http-status-codes)
- [Project Setup](#project-setup)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [API Documentation](#api-documentation)

---

## What is an API?

**API** stands for **Application Programming Interface**. It is a set of rules that allows one software application to communicate with another. Think of it as a waiter in a restaurant:

- **You (Client)** → Place an order (request)
- **Waiter (API)** → Takes your order to the kitchen
- **Kitchen (Server)** → Prepares the food (processes request)
- **Waiter (API)** → Brings your food back (response)

APIs power most modern applications — from weather apps fetching data, to payment gateways processing transactions.

---

## REST API Concepts

**REST** (Representational State Transfer) is an architectural style for designing networked applications. REST APIs use standard HTTP methods to perform operations on resources.

### GET

**Purpose:** Retrieve data from the server.

```
GET /users/1
```

- **Idempotent:** Yes (multiple identical requests return the same result)
- **Safe:** Yes (does not modify data)
- **Status Code (Success):** 200 OK
- **Example:** Fetching a user's profile

### POST

**Purpose:** Create a new resource on the server.

```
POST /users
Body: { "name": "John", "email": "john@example.com" }
```

- **Idempotent:** No (each request creates a new resource)
- **Safe:** No (modifies data)
- **Status Code (Success):** 201 Created
- **Example:** Registering a new user

### PUT

**Purpose:** Update an existing resource (replace entirely) or create if not exists.

```
PUT /users/1
Body: { "name": "John Updated", "email": "john_new@example.com" }
```

- **Idempotent:** Yes
- **Safe:** No (modifies data)
- **Status Code (Success):** 200 OK (or 201 if created)
- **Example:** Updating user profile information

> **Note:** This demo focuses on POST, GET, and DELETE. PUT follows a similar pattern to POST but targets a specific resource ID.

### DELETE

**Purpose:** Remove a resource from the server.

```
DELETE /users/1
```

- **Idempotent:** Yes (deleting the same resource multiple times returns the same result)
- **Safe:** No (modifies data)
- **Status Code (Success):** 204 No Content
- **Example:** Deleting a user account

---

## HTTP Status Codes

| Code | Name | Meaning |
|------|------|---------|
| **200** | OK | The request was successful |
| **201** | Created | A new resource was successfully created |
| **204** | No Content | Request succeeded but no content to return (used with DELETE) |
| **400** | Bad Request | The server could not understand the request |
| **404** | Not Found | The requested resource does not exist |
| **422** | Unprocessable Entity | Validation failed (e.g., missing required fields) |
| **500** | Internal Server Error | Something went wrong on the server |

---

## Project Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd RESTApi

# Install dependencies
pip install fastapi uvicorn pydantic

# Run the server
uvicorn app.main:app --reload
```

The server will start at **http://localhost:8000**.

---

## API Endpoints

| Method | Endpoint | Description | Status Codes |
|--------|----------|-------------|--------------|
| `GET` | `/` | API information and available endpoints | 200 |
| `POST` | `/users` | Create a new user | 201, 422 |
| `GET` | `/users/{user_id}` | Get a user by ID | 200, 404, 422 |
| `DELETE` | `/users/{user_id}` | Delete a user by ID | 204, 404, 422 |

### Request/Response Schemas

**User (Response Model)**

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30
}
```

**UserCreate (Request Model for POST)**

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | ✅ Yes | Full name (minimum 1 character) |
| `email` | string | ✅ Yes | Email address |
| `age` | integer | ❌ No | Age (0–150, optional) |

---

## Usage Examples

### Create a User (POST)

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice Johnson","email":"alice@example.com","age":25}'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "age": 25
}
```

### Get a User (GET)

```bash
curl http://localhost:8000/users/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "age": 25
}
```

### Delete a User (DELETE)

```bash
curl -X DELETE http://localhost:8000/users/1
```

**Response:** 204 No Content (empty body)

### Error Response Example

```bash
curl http://localhost:8000/users/999
```

**Response (404 Not Found):**
```json
{
  "detail": "User with ID 999 not found"
}
```

---

## API Documentation

FastAPI automatically generates interactive API documentation:

| Documentation | URL |
|---------------|-----|
| **Swagger UI** | http://localhost:8000/docs |
| **ReDoc** | http://localhost:8000/redoc |

These provide a web-based interface to explore and test all endpoints interactively.

---

## License

This project is for educational purposes. Feel free to use and modify it.