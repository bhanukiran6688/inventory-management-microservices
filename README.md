# Inventory Management Microservices System

## Overview

This project demonstrates a **microservices-based inventory management backend** built using **Python and FastAPI**.

The system manages product catalogs, tracks inventory levels, and generates alerts when stock levels fall below a defined threshold.

It is designed as a **learning project to illustrate core backend architecture concepts**, including:

* Microservice architecture
* Service-to-service communication
* Domain-driven service separation
* API gateway pattern
* REST-based service integration

The entire system runs **locally** and uses **SQLite** for persistence.

---

# Architecture

```
                +-------------+
                |   Client    |
                +-------------+
                       |
                       v
                +-------------+
                | API Gateway |
                +-------------+
                   |     |     |
                   v     v     v
           +---------+ +---------+ +---------+
           | Product | |Inventory| |  Alert  |
           | Service | | Service | | Service |
           +---------+ +---------+ +---------+
                   |
                   v
                SQLite
```

### Key Concepts

* **API Gateway** provides a single entry point for the client.
* Each service is responsible for a **specific domain**.
* Services communicate via **HTTP REST APIs**.
* Data is stored in a **shared SQLite database** for simplicity.

---

# Technology Stack

| Component          | Technology  |
|--------------------|-------------|
| Language           | Python 3.12 |
| API Framework      | FastAPI     |
| Server             | Uvicorn     |
| Data Validation    | Pydantic    |
| HTTP Communication | HTTPX       |
| Database           | SQLite      |

---

# Project Structure

```
inventory-management-microservices/

├── common/
│   └── config.py
│
├── product_service/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── inventory_service/
│   ├── database.py
│   ├── schemas.py
│   └── main.py
│
├── alert_service/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── gateway/
│   └── main.py
│
├── database/
│   └── inventory.db
│
├── requirements.txt
└── README.md
```

---

# Services

## Product Service

Responsible for managing the **product catalog**.

### Endpoints

| Method | Endpoint         | Description       |
|--------|------------------|-------------------|
| POST   | `/products`      | Create product    |
| GET    | `/products`      | List products     |
| GET    | `/products/{id}` | Get product by ID |

### Database Table

```
products
```

Fields:

```
id
name
price
created_at
```

---

# Inventory Service

Responsible for **tracking product stock levels**.

### Endpoints

| Method | Endpoint                  | Description     |
|--------|---------------------------|-----------------|
| POST   | `/inventory/add`          | Add stock       |
| POST   | `/inventory/remove`       | Remove stock    |
| GET    | `/inventory/{product_id}` | Get stock level |

### Database Table

```
inventory
```

Fields:

```
product_id
quantity
updated_at
```

---

# Alert Service

Generates alerts when inventory levels fall below a threshold.

Example rule:

```
stock < 5
```

### Endpoint

| Method | Endpoint  | Description              |
|--------|-----------|--------------------------|
| GET    | `/alerts` | Returns generated alerts |

### Database Table

```
alerts
```

Fields:

```
id
product_id
alert_message
timestamp
```

---

# API Gateway

The gateway acts as the **single entry point** for all client requests.
It forwards incoming requests to the appropriate backend service.
Client never talks directly to microservices.

### Gateway Routes

```
/products
/inventory
/alerts
```

---

# Quick Start

## 1. Clone Repository

```
git clone <repo-url>
cd inventory-management-microservices
```

---

## 2. Create Virtual Environment

Linux / Mac

```
python -m venv venv
source venv/bin/activate
```

Windows

```
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

# Running the Services

Start each service in a separate terminal.

## Product Service

```
uvicorn product_service.main:app --port 8001
```

## Inventory Service

```
uvicorn inventory_service.main:app --port 8002
```

## Alert Service

```
uvicorn alert_service.main:app --port 8003
```

## API Gateway

```
uvicorn gateway.main:app --port 8000
```

---

# API Documentation

FastAPI automatically provides Swagger documentation.

| Service           | URL                                                      |
|-------------------|----------------------------------------------------------|
| Product Service   | [http://localhost:8001/docs](http://localhost:8001/docs) |
| Inventory Service | [http://localhost:8002/docs](http://localhost:8002/docs) |
| Alert Service     | [http://localhost:8003/docs](http://localhost:8003/docs) |
| Gateway           | [http://localhost:8000/docs](http://localhost:8000/docs) |

---

# Example Workflow

## 1. Create Product

```
curl -X POST http://localhost:8000/products \
-H "Content-Type: application/json" \
-d '{"name":"Laptop","price":1200}'
```

---

## 2. Add Inventory

```
curl -X POST http://localhost:8000/inventory/add \
-H "Content-Type: application/json" \
-d '{"product_id":1,"quantity":10}'
```

---

## 3. Remove Inventory

```
curl -X POST http://localhost:8000/inventory/remove \
-H "Content-Type: application/json" \
-d '{"product_id":1,"quantity":7}'
```

---

## 4. Check Alerts

```
curl http://localhost:8000/alerts
```

---

# Features Used

This project demonstrates:

* Microservice decomposition
* REST API communication
* Service boundaries
* Backend architecture patterns
* API gateway design
* Domain-driven design principles

---

# License

MIT License

---